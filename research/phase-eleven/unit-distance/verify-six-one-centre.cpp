// One new point with at most one old contact. Reuse the same instance format
// as verify-six-two-centres.cpp. Each search is over a covering superset.
#include <algorithm>
#include <chrono>
#include <utility>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

#ifdef NDEBUG
#error "Certificate checks require assertions"
#endif

using namespace std;
using Z = int64_t;
using Word = uint64_t;
constexpr Z P = 2147483647;
constexpr Z Unit = 343*343;
constexpr int Old = 1693, Sites = 38059, Models = 984;
constexpr int Words = (Models+63)/64;
using Palette = array<array<Word,5>, Words>;
struct Point { Z v, w; };
Z mod(Z x) {
    Z r = x % P;
    return r < 0 ? r+P : r;
}
bool length(Point a, Point b, Z squared = Unit) {
    return mod((a.v-b.v)*(a.w-b.w)) == squared;
}
Point old[Old], site[Sites];
Palette forbidden[Old], allowed[Sites];
int degree_old[Sites];
vector<int> heavy;
Word valid[Words];
Z sqrt_a, sqrt_b, inv6;
unordered_set<Word> known;
Word key(Point p) { return (Word(p.v)<<32)|Word(p.w); }

void read(istream &in) {
    Z prime;
    int old_n, n, m;
    assert(in >> prime >> sqrt_a >> sqrt_b >> inv6 >> old_n >> n >> m);
    assert(prime == P && old_n == Old && n == Sites && m == Models);
    assert(mod(sqrt_a*sqrt_a) == P-3 && mod(sqrt_a+sqrt_b)==0 && mod(6*inv6)==1);
    for (int j=0;j<Models;++j) valid[j/64] |= Word(1)<<(j%64);
    for (int i=0;i<Old;++i) {
        string row;
        assert(in>>old[i].v>>old[i].w>>row && int(row.size()) == Models);
        assert(old[i].v>=0 && old[i].v<P && old[i].w>=0 && old[i].w<P);
        for (int j=0;j<Models;++j) {
            int c=row[j]-'0';
            assert(0<=c && c<5);
            forbidden[i][j/64][c] |= Word(1)<<(j%64);
        }
    }
    for (int i=0;i<Sites;++i) {
        int count;
        assert(in>>site[i].v>>site[i].w>>count && count>=2 && count<=Old);
        assert(site[i].v>=0 && site[i].v<P && site[i].w>=0 && site[i].w<P);
        degree_old[i]=count;
        if (count>=3) heavy.push_back(i);
        for (int w=0;w<Words;++w) allowed[i][w].fill(valid[w]);
        while (count--) {
            int x;
            assert(in>>x && x>=0 && x<Old);
            for (int w=0;w<Words;++w) for (int c=0;c<5;++c) allowed[i][w][c]&=~forbidden[x][w][c];
        }
    }
    string extra;
    assert(!(in>>extra));
    assert(heavy.size()==11846);
}


using Group = array<int,5>;
using Mask = array<Word, Words>;
using Choice = pair<Word,int>;
vector<int> dense, isolated, neighbours[Sites];
Mask nonempty[Sites];
vector<int> blocked[65536];
Z old_links=0, site_links=0, triangle_centres=0;
Z anchors0=0, anchors1=0, max_star=0, five[2]={}, four=0, linked=0, singles=0;
Z last_query=0, gaps=0;
vector<array<Z,9>> examples;
auto epoch = chrono::steady_clock::now();

void progress(const string &stage) {
    cerr << stage << " max_star " << max_star << " five " << five[0] << ' ' << five[1]
         << " four " << four << " linked " << linked << " isolate_queries " << last_query
         << " gaps " << gaps << " seconds " << chrono::duration<double>(chrono::steady_clock::now()-epoch).count()
         << endl;
}

struct Star {
    Point centre;
    int anchor;  // -1 for no old contact.
    Group group{}, labels{}, previous{};

    void record(int leaves) const {
        ++gaps;
        if (examples.size()<150)
            examples.push_back({centre.v,centre.w,anchor,leaves,group[0],group[1],group[2],group[3],group[4]});
    }

    // For a fixed centre label c, return base colourings admitting a proper
    // assignment of the listed sites, including all the edges between them.
    template<bool Early>
    Word assign(int count,int leaves,int d,int w,Word mask,int c) {
        assert(0<=d && d<count && count<=5);
        int v=group.at(d);
        unsigned colours = d < leaves ? 31u ^ (1u<<c) : 31u;
        for (unsigned b=previous.at(d);b;b&=b-1) colours&=~(1u<<labels[__builtin_ctz(b)]);
        Word success=0;
        while (colours && mask) {
            int t=__builtin_ctz(colours);
            colours&=colours-1;
            Word eligible=allowed[v][w][t]&mask;
            if (!eligible) continue;
            labels.at(d)=t;
            Word yes=d+1==count?eligible:assign<Early>(count,leaves,d+1,w,eligible,c);
            if (Early && yes) return yes;
            success|=yes;
            mask&=~yes;
        }
        return success;
    }

    template<bool Early>
    Word support(int count,int leaves,int w) {
        Word remaining=valid[w];
        for (int i=0;i<count;++i) remaining&=nonempty[group[i]][w];
        Word found=0;
        for (int c=0;c<5 && remaining;++c) {
            Word usable=anchor<0?remaining:remaining&~forbidden[anchor][w][c];
            if (!usable) continue;
            Word yes=assign<Early>(count,leaves,0,w,usable,c);
            if (Early && yes) return yes;
            found|=yes;
            remaining&=~yes;
        }
        return found;
    }

    void check(int leaves) {
        for (int w=0;w<Words;++w) if (support<true>(5,leaves,w)) return;
        record(leaves);
    }

    // If a fifth site is isolated in the new graph, query the reverse table
    // in the first 16 base colourings, then test the full intersection.
    void check_isolated() {
        ++singles;
        Mask support_all{};
        support_all[0]=support<false>(4,4,0);
        int used=1;
        for (int y : blocked[support_all[0]&65535]) {
            if (nonempty[y][0]&support_all[0]) continue;
            bool incident=false;
            for (int i=0;i<4;++i)
                if (y==group[i] || length(site[y],site[group[i]])) {incident=true;break;}
            if (incident) continue;
            ++last_query;
            int w=1;
            for (;w<Words;++w) {
                if (w==used) support_all[used++]=support<false>(4,4,w);
                if (nonempty[y][w]&support_all[w]) break;
            }
            if (w==Words) {
                group[4]=y;
                record(4);
            }
        }
    }

    void solve(int leaves,bool require_edge) {
        Group need{};
        bool has_edge=false;
        for (int i=0;i<leaves;++i) {
            need[i]=4-degree_old[group[i]];
            previous[i]=0;
            for (int j=0;j<i;++j) if (length(site[group[i]],site[group[j]])) {
                --need[i];--need[j];
                previous[i]|=1<<j;
                has_edge=true;
            }
        }
        if (has_edge!=require_edge) return;
        if (leaves==5) {
            for (int d : need) if (d>0) return;
            ++five[anchor>=0];
            check(5);
            return;
        }
        assert(leaves==4 && anchor>=0);
        int must=0;
        for (int i=0;i<4;++i) {
            if (need[i]>1) return;
            if (need[i]==1) must|=1<<i;
        }
        if (__builtin_popcount(must)>2) return;
        ++four;
        if (!must) check_isolated();
        // The fifth point y, not adjacent to the centre, can meet at most
        // two leaves. If it is not isolated choose one of its incident edges.
        for (int i=0;i<4;++i) {
            if (must && i!=__builtin_ctz(must)) continue;
            for (int y : neighbours[group[i]]) {
                if (degree_old[y]<3) continue;
                int edges=0;
                for (int j=0;j<4;++j) {
                    if (group[j]==y) { edges=-1;break; }
                    if (length(site[y],site[group[j]])) edges|=1<<j;
                }
                if (edges<0 || (edges&must)!=must || (!must && (edges&((1<<i)-1)))) continue;
                int num=__builtin_popcount(edges);
                if (num>2 || degree_old[y]+num<5) continue;
                group[4]=y;
                previous[4]=edges;
                ++linked;
                check(4);
            }
        }
    }

    void choose(const vector<int>& candidates,int leaves,int start,int d,bool require_edge) {
        assert(0<=d && d<leaves && leaves<=5);
        for (int i=start;i<=int(candidates.size())-(leaves-d);++i) {
            group.at(d)=candidates[i];
            if (d+1==leaves) solve(leaves,require_edge);
            else choose(candidates,leaves,i+1,d+1,require_edge);
        }
    }

    void visit(const vector<int>& candidates,bool require_edge) {
        max_star=max(max_star,Z(candidates.size()));
        if (candidates.size()>=5) choose(candidates,5,0,0,require_edge);
        if (anchor>=0 && candidates.size()>=4) choose(candidates,4,0,0,require_edge);
    }
};

void prepare() {
    vector<Z> first,second;
    auto add=[&](Point x) {
        assert(known.insert(key(x)).second);
        first.push_back(x.v);second.push_back(x.w);
    };
    for (Point x : old) add(x);
    for (Point x : site) add(x);
    for (auto p : {&first,&second}) {
        sort(p->begin(),p->end());
        for (size_t i=2;i<p->size();++i) assert((*p)[i]!=(*p)[i-2]);
    }
    for (Point p : old) for (Point q : site) old_links+=length(p,q);
    for (int i=0;i<Sites;++i) {
        if (degree_old[i]>=4) dense.push_back(i);
        if (degree_old[i]>=5) isolated.push_back(i);
        for (int w=0;w<Words;++w) for (Word v : allowed[i][w]) nonempty[i][w]|=v;
    }
    assert(dense.size()==5426 && isolated.size()==2744);
    for (int i : isolated) {
        unsigned absent=(~nonempty[i][0])&65535;
        for (unsigned m=absent;;m=(m-1)&absent) {
            blocked[m].push_back(i);
            if (!m) break;
        }
    }
}


Point decode(Word k) {return {Z(k>>32),Z(k&UINT64_C(0xffffffff))};}
Point triangle(Point a,Point b) {
    auto coord=[](Z x,Z y,Z root) {
        return mod(mod(x+y+root*(y-x))*((P+1)/2));
    };
    return {coord(a.v,b.v,sqrt_a),coord(a.w,b.w,sqrt_b)};
}

void adjacent_leaves() {
    vector<Choice> endpoints;
    for (int a=0;a<Sites;++a) for (int b=a+1;b<Sites;++b) if (length(site[a],site[b])) {
        ++site_links;
        neighbours[a].push_back(b);
        neighbours[b].push_back(a);
        for (Point h : {triangle(site[a],site[b]),triangle(site[b],site[a])}) {
            assert(length(h,site[a]) && length(h,site[b]));
            if (known.count(key(h))) continue;
            endpoints.emplace_back(key(h),a);
            endpoints.emplace_back(key(h),b);
        }
    }
    sort(endpoints.begin(),endpoints.end());
    endpoints.erase(unique(endpoints.begin(),endpoints.end()),endpoints.end());
    vector<int> candidates, anchors;
    for (size_t i=0,j=0;i<endpoints.size();i=j) {
        Point h=decode(endpoints[i].first);
        ++triangle_centres;
        candidates.clear();anchors.clear();
        for (;j<endpoints.size() && endpoints[j].first==endpoints[i].first;++j) {
            int x=endpoints[j].second;
            if (degree_old[x]<4) candidates.push_back(x);
        }
        for (int x : dense) if (length(h,site[x])) candidates.push_back(x);
        Star{h,-1}.visit(candidates,true);
        for (int q=0;q<Old;++q) if (length(h,old[q])) anchors.push_back(q);
        if (anchors.empty()) continue;
        // A fifth non-neighbour can add a unit edge to an isolated leaf
        // of old degree three. Add any such candidates for this case.
        for (int x : heavy) if (degree_old[x]==3 && length(h,site[x])) candidates.push_back(x);
        sort(candidates.begin(),candidates.end());
        candidates.erase(unique(candidates.begin(),candidates.end()),candidates.end());
        for (int q : anchors) Star{h,q}.visit(candidates,true);
    }
    progress("adjacent leaves");
}

// A common unit centre of q and b has first-coordinate difference t
// satisfying t^2-dx*t+Unit*dx/dy=0. Compute both possible roots.
Z mul(Z a,Z b) {
    assert(a>=0 && a<P && b>=0 && b<P);
    Z x=a*b;
    Z y=(x&P)+(x>>31);
    return y>=P?y-P:y;
}
Z inverse(Z a) {
    assert(0<a && a<P);
    Z y=a;
    for (int i=29;i>=0;--i) {
        y=mul(y,y);
        if (i!=1) y=mul(y,a);
    }
    assert(mul(y,a)==1);
    return y;
}

void independent_group(Point q,int own,int anchor,const vector<int>& pool,vector<Choice>& roots) {
    roots.clear();
    for (int x : pool) {
        if (x<=own) continue;
        Point b=site[x];
        Z dx=mod(b.v-q.v),dy=mod(b.w-q.w);
        assert(dx || dy);
        if (!dx || !dy) continue;
        Z discriminant=mod(mul(dx,dx)-mul(mul(4*Unit,dx),inverse(dy)));
        Z s=discriminant;
        for (int i=0;i<29;++i) s=mul(s,s);
        if (mul(s,s)!=discriminant) continue;
        roots.emplace_back(mul(mod(dx+s),(P+1)/2),x);
        if (s) roots.emplace_back(mul(mod(dx-s),(P+1)/2),x);
    }
    sort(roots.begin(),roots.end());
    vector<int> candidates;
    for (size_t i=0,j=0;i<roots.size();i=j) {
        for (++j;j<roots.size() && roots[i].first==roots[j].first;++j) {}
        if (j-i<4) continue;
        Z t=Z(roots[i].first);
        Point h{mod(q.v+t),mod(q.w+mul(Unit,inverse(t)))};
        assert(length(h,q));
        if (known.count(key(h))) continue;
        candidates.clear();
        if (own>=0) candidates.push_back(own);
        for (size_t k=i;k<j;++k) {
            assert(length(h,site[roots[k].second]));
            candidates.push_back(roots[k].second);
        }
        if (anchor<0) ++anchors0;
        else ++anchors1;
        Star{h,anchor}.visit(candidates,false);
    }
}

void independent_leaves() {
    vector<Choice> roots;
    for (int i : dense) independent_group(site[i],i,-1,dense,roots);
    progress("independent leaves, no old anchor");
    for (int q=0;q<Old;++q) {
        independent_group(old[q],-1,q,heavy,roots);
        if (q%400==399) progress("independent leaves, old anchor "+to_string(q));
    }
    progress("complete");
}

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    read(in);
    prepare();
    adjacent_leaves();
    independent_leaves();
    cout << "{\"positions\":" << Sites << ",\"models\":" << Models << ",\"heavy\":" << heavy.size()
         << ",\"old_links\":" << old_links << ",\"site_links\":" << site_links
         << ",\"triangle_centres\":" << triangle_centres << ",\"max_star\":" << max_star
         << ",\"independent_anchor_0\":" << anchors0 << ",\"independent_anchor_1\":" << anchors1
         << ",\"five_leaves_old_0\":" << five[0] << ",\"five_leaves_old_1\":" << five[1]
         << ",\"four_leaves\":" << four << ",\"fifth_linked\":" << linked
         << ",\"isolate_branches\":" << singles << ",\"last_query\":" << last_query
         << ",\"gaps\":" << gaps << ",\"examples\":[";
    for (size_t i=0;i<examples.size();++i) {
        if (i) cout << ',';
        cout << '[';
        for (size_t j=0;j<examples[i].size();++j) {
            if (j) cout << ',';
            cout << examples[i][j];
        }
        cout << ']';
    }
    cout << "]}" << endl;
}

