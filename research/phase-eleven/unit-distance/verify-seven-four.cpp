// Seven additions, one low-contact hub with four high neighbours. Reuse the same instance format
// as verify-six-two-centres.cpp. Each search is over a covering superset.
#include <algorithm>
#include <chrono>
#include <numeric>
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


using Group = array<int,6>;
using Mask = array<Word, Words>;
using Choice = pair<Word,int>;
using Id=uint16_t;
constexpr int Windows=4, Entries=1<<16;
struct Index {
    struct Window {
        array<unsigned, Entries + 1> offset{};
        vector<Id> data;
    };
    array<Window, Windows> table;
    vector<Mask> supports;

    static Id window(const Mask &m, int p) { return Id(m[p / 4] >> (16 * (p % 4))); }

    void build() {
        assert(supports.size() < Entries);
        for (int p = 0; p < Windows; ++p) {
            Window &w = table[p];
            for (int pass = 0; pass < 2; ++pass) {
                auto cursor = w.offset;
                for (Id i = 0; i < supports.size(); ++i) {
                    unsigned missing = Id(~window(supports[i], p));
                    for (unsigned u = missing; ; u = (u-1) & missing) {
                        if (!pass) ++w.offset[u+1];
                        else w.data[cursor[u]++] = i;
                        if (u == 0) break;
                    }
                }
                if (!pass) {
                    partial_sum(w.offset.begin(), w.offset.end(), w.offset.begin());
                    w.data.resize(w.offset.back());
                } else {
                    for (int i = 0; i < Entries; ++i) assert(cursor[i] == w.offset[i+1]);
                }
            }
        }
    }

    static int best(const Mask &m) {
        int top = -1, pick = 0;
        for (int p = 0; p < Windows; ++p) {
            int score = __builtin_popcount(window(m, p));
            if (score > top) { top = score; pick = p; }
        }
        return pick;
    }

    template<typename Action>
    void candidates(int p, Id required, const Action &act) const {
        const Window &w = table[p];
        for (unsigned t = w.offset[required]; t < w.offset[required+1]; ++t) act(w.data[t]);
    }

    bool empty(int p, Id required) const {
        auto &w = table[p];
        return w.offset[required] == w.offset[required+1];
    }
};


vector<int> neighbours[Sites],isolated,blockers[Models];
vector<pair<int,int>> pairs;
Mask nonempty[Sites];
Index single,edge;
Z old_links=0,site_links=0,centres=0,stars=0,whole=0,gaps=0;
Z connected[2]={},iso_tests=0,pair_tests=0,single_tests=0,with_fifth=0;
vector<array<Z,10>> examples;
auto epoch=chrono::steady_clock::now();

void progress(int anchors) {
    cerr<<"anchor "<<anchors<<" centres "<<centres<<" stars "<<stars
        <<" whole "<<whole<<" connected "<<connected[0]<<' '<<connected[1]
        <<" isolate "<<iso_tests<<" pairs "<<pair_tests<<" singles "<<single_tests
        <<" gaps "<<gaps<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-epoch).count()<<endl;
}

void prepare() {
    for(int i=0;i<Old;++i) {
        assert(known.insert(key(old[i])).second);
        for(Point q:site) old_links+=length(old[i],q);
    }
    for(int i=0;i<Sites;++i) {
        assert(known.insert(key(site[i])).second);
        for(int w=0;w<Words;++w) for(int c=0;c<5;++c) nonempty[i][w]|=allowed[i][w][c];
        if(degree_old[i]>=5) {
            isolated.push_back(i);
            single.supports.push_back(nonempty[i]);
            for(int j=0;j<Models;++j) if(!((nonempty[i][j/64]>>(j%64))&1)) blockers[j].push_back(i);
        }
        for(int j=0;j<i;++j) if(length(site[i],site[j])) {
            ++site_links;
            neighbours[i].push_back(j);neighbours[j].push_back(i);
            if(degree_old[i]<4 || degree_old[j]<4) continue;
            pairs.emplace_back(j,i);
            Mask both{};
            for(int w=0;w<Words;++w) for(int a=0;a<5;++a) for(int b=0;b<5;++b)
                if(a!=b) both[w]|=allowed[j][w][a]&allowed[i][w][b];
            edge.supports.push_back(both);
        }
    }
    assert(isolated.size()==2744 && pairs.size()==18432);
    single.build();edge.build();
}
struct Star {
    Point centre;
    int anchor;  // -1 for no old contact.
    Group group{}, labels{}, previous{};

    void record(int leaves) const {
        ++gaps;
        if (examples.size()<10000)
            examples.push_back({centre.v,centre.w,anchor,leaves,group[0],group[1],group[2],group[3],group[4],group[5]});
    }

    // For a fixed centre label c, return base colourings admitting a proper
    // assignment of the listed sites, including all the edges between them.
    template<bool Early>
    Word assign(int count,int leaves,int d,int w,Word mask,int c) {
        assert(0<=d && d<count && count<=6);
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
        for (int w=0;w<Words;++w) if (support<true>(6,leaves,w)) return;
        record(leaves);
    }

    bool apart(int n,int x) const {
        for(int i=0;i<n;++i) if(group[i]==x || length(site[x],site[group[i]])) return false;
        return true;
    }

    void detached() {
        ++whole;
        Mask m{};
        for(int w=0;w<Words;++w) m[w]=support<false>(4,4,w);
        int p=Index::best(m);
        Id q=Index::window(m,p);
        edge.candidates(p,q,[&](int e) {
            auto [x,y]=pairs[e];
            for(int w=0;w<Words;++w) if(m[w]&edge.supports[e][w]) return;
            if(!apart(4,x) || !apart(4,y)) return;
            ++pair_tests;
            group[4]=x;group[5]=y;
            record(4);
        });
        int model=-1;
        for(int w=0;w<Words;++w) if(m[w]) {model=64*w+__builtin_ctzll(m[w]);break;}
        assert(model>=0 && model<Models);
        for(int x:blockers[model]) {
            const Mask &a=nonempty[x];
            single.candidates(p,q&Index::window(a,p),[&](int id) {
                int y=isolated[id];
                ++single_tests;
                for(int w=0;w<Words;++w) if(m[w]&a[w]&nonempty[y][w]) return;
                if(y==x || (y<x && !((nonempty[y][model/64]>>(model%64))&1))) return;
                if(!apart(4,x) || !apart(4,y) || length(site[x],site[y])) return;
                group[4]=x;group[5]=y;
                record(4);
            });
        }
    }

    void last_single() {
        ++with_fifth;
        Mask m{};
        m[0]=support<false>(5,4,0);
        int p=Index::best(m),used=1;
        Id q=Index::window(m,p);
        single.candidates(p,q,[&](int id) {
            int z=isolated[id];
            ++iso_tests;
            for(int w=0;w<Words;++w) {
                if(w==used) m[used++]=support<false>(5,4,w);
                if(m[w]&nonempty[z][w]) return;
            }
            if(!apart(5,z)) return;
            group[5]=z;
            record(4);
        });
    }

    struct Extra {int point, hits; bool need;};
    void solve() {
        Group counts{};
        int need1=0,need2=0;
        for(int i=0;i<4;++i) {
            previous[i]=0;
            counts[i]+=degree_old[group[i]];
            for(int j=0;j<i;++j) if(length(site[group[i]],site[group[j]])) {
                ++counts[i];++counts[j];previous[i]|=1<<j;
            }
        }
        for(int i=0;i<4;++i) {
            if(counts[i]<4) need1|=1<<i;
            if(counts[i]==2) need2|=1<<i;
        }
        if((need2&(need2-1)) || __builtin_popcount(need1)+__builtin_popcount(need2)>4) return;
        ++stars;
        if(!need1) detached();
        static vector<Extra> extras;
        extras.clear();
        for(int i=0;i<4;++i) {
            if(need2 && !(need2&(1<<i))) continue;
            for(int x:neighbours[group[i]]) {
                int hits=0;
                for(int j=0;j<4;++j) {
                    if(group[j]==x) {hits=-1;break;}
                    if(length(site[x],site[group[j]])) hits|=1<<j;
                }
                if(hits<0 || (!need2 && (hits&((1<<i)-1)))) continue;
                int k=__builtin_popcount(hits);
                if(k>2 || degree_old[x]+k<4) continue;
                extras.push_back({x,hits,degree_old[x]+k==4});
            }
        }
        for(size_t i=0;i<extras.size();++i) {
            auto [x,hits,need]=extras[i];
            group[4]=x;previous[4]=hits;
            int missing=need1&~hits;
            if(!need2 && !missing) {
                if(!need) last_single();
                for(int y:neighbours[x]) if(degree_old[y]>=4 && apart(4,y)) {
                    group[5]=y;previous[5]=16;
                    ++connected[0];check(4);
                }
            }
            for(size_t j=i+1;j<extras.size();++j) {
                auto [y,more,require]=extras[j];
                if(missing&~more) continue;
                bool linked=length(site[x],site[y]);
                if((need || require) && !linked) continue;
                group[5]=y;previous[5]=more|(linked?16:0);
                ++connected[1];check(4);
            }
        }
    }

    void choose(const vector<int>& points,int start,int d) {
        assert(d>=0 && d<4);
        for(int i=start;i<=int(points.size())-4+d;++i) {
            group.at(d)=points[i];
            if(d==3) solve();
            else choose(points,i+1,d+1);
        }
    }
};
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

void by_anchor(Point q,int anchor,vector<Choice>& roots) {
    roots.clear();
    for (int x=0;x<Sites;++x) {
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
        for (size_t k=i;k<j;++k) {
            assert(length(h,site[roots[k].second]));
            candidates.push_back(roots[k].second);
        }
        ++centres;
        Star{h,anchor}.choose(candidates,0,0);
    }
}

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    read(in);
    prepare();
    vector<Choice> roots;
    for(int i=0;i<Old;++i) {
        by_anchor(old[i],i,roots);
        if(i==0 || i==9 || i%100==99) progress(i+1);
    }
    progress(Old);
    cout<<"{\"positions\":"<<Sites<<",\"models\":"<<Models
        <<",\"old_links\":"<<old_links<<",\"site_links\":"<<site_links
        <<",\"centres\":"<<centres<<",\"stars\":"<<stars<<",\"whole\":"<<whole
        <<",\"both\":"<<connected[1]<<",\"one\":"<<connected[0]
        <<",\"with_fifth\":"<<with_fifth<<",\"isolate_tests\":"<<iso_tests
        <<",\"pair_failures\":"<<pair_tests<<",\"two_singles\":"<<single_tests
        <<",\"gaps\":"<<gaps<<",\"examples\":[";
    for(size_t i=0;i<examples.size();++i) {
        if(i) cout<<',';
        cout<<'[';
        for(size_t j=0;j<examples[i].size();++j) cout<<(j?",":"")<<examples[i][j];
        cout<<']';
    }
    cout<<"]}"<<endl;
}
