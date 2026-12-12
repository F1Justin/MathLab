// Seven new points with two or three low-contact centres.
// The search takes the format used by verify-six-two-centres.py and tests a covering superset.
#include <algorithm>
#include <unordered_map>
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



using Group=array<int,7>;
using Counts=array<Z,5>;
unordered_map<Word,int> code;
vector<int> kids[Sites], isolated;
Z old_old=0, old_links=0, site_links=0, gaps=0;
Counts starts{}, free_centres{}, anchored{}, candidates{}, checked{};
vector<array<Z,11>> examples;
const Z inv2=(P+1)/2;

Point midpoint(Point a,Point b) {
    return {mod((a.v+b.v)*inv2),mod((a.w+b.w)*inv2)};
}

Point triangle(Point a,Point b) {
    return {mod(mod(a.v+b.v+sqrt_a*(b.v-a.v))*inv2),
            mod(mod(a.w+b.w+sqrt_b*(b.w-a.w))*inv2)};
}

Point common(Point a,Point b) {
    return {mod(mod(3*(a.v+b.v)+sqrt_a*(b.v-a.v))*inv6),
            mod(mod(3*(a.w+b.w)+sqrt_b*(b.w-a.w))*inv6)};
}

void prepare() {
    for(int i=0;i<Old;++i) {
        assert(known.insert(key(old[i])).second);
        for(int j=0;j<i;++j) old_old+=length(old[i],old[j]);
    }
    assert(old_old==10182);
    for(int i=0;i<Sites;++i) {
        assert(known.insert(key(site[i])).second);
        code.emplace(key(site[i]),i);
        for(Point q:old) old_links+=length(site[i],q);
        if(degree_old[i]>=5) isolated.push_back(i);
        for(int j=0;j<i;++j) if(length(site[i],site[j])) {
            ++site_links;
            kids[i].push_back(j); kids[j].push_back(i);
        }
    }
    assert(isolated.size()==2744);
}

// The labels of the known positions are tried first. Every chosen low
// centre is checked against *all* its modular old neighbours at once.
struct Test {
    int mode, low, count;
    array<Point,3> centres;
    array<Palette,3> possible{};
    array<int,3> old_degree{};
    Group group{}, contact{}, prior{}, labels{};

    Test(int kind,int n,Point a,Point b,Point c={})
        :mode(kind), low(n), count(7-n), centres{a,b,c} {}

    bool initialise() {
        ++starts[mode];
        for(int i=0;i<low;++i) if(known.count(key(centres[i]))) return false;
        ++free_centres[mode];
        int anchors=0;
        for(int i=0;i<low;++i) {
            for(int j=0;j<i;++j) assert(length(centres[i],centres[j]));
            for(int w=0;w<Words;++w) possible[i][w].fill(valid[w]);
            for(int k=0;k<Old;++k) if(length(old[k],centres[i])) {
                ++old_degree[i];
                for(int w=0;w<Words;++w) for(int c=0;c<5;++c)
                    possible[i][w][c]&=~forbidden[k][w][c];
            }
            anchors+=old_degree[i]>0;
        }
        if(anchors<(mode==3 ? 2 : mode==2 ? 3 : mode==1 ? 1 : 2)) return false;
        ++anchored[mode];
        return true;
    }

    bool extend(int d,int w,Word mask) {
        assert(0<=d && d<7);
        unsigned choices=31;
        for(unsigned t=prior[d];t;t&=t-1) choices&=~(1u<<labels[__builtin_ctz(t)]);
        const auto &row=d<count ? allowed[group[d]][w] : possible[d-count][w];
        for(;choices;choices&=choices-1) {
            int c=__builtin_ctz(choices);
            Word next=mask&row[c];
            if(!next) continue;
            labels[d]=c;
            if(d==6 || extend(d+1,w,next)) return true;
        }
        return false;
    }

    void solve() {
        ++candidates[mode];
        prior.fill(0);
        Group d{};
        for(int t=0;t<low;++t) {
            d[count+t]=low-1+(old_degree[t]>0);
            prior[count+t]=((1<<t)-1)<<count;
        }
        for(int i=0;i<count;++i) {
            d[i]=degree_old[group[i]]+__builtin_popcount(contact[i]);
            for(int t=0;t<low;++t) if(contact[i]&(1<<t)) {
                assert(length(site[group[i]],centres[t]));
                prior[count+t]|=1<<i;
                ++d[count+t];
            }
            for(int j=0;j<i;++j) {
                if(group[j]==group[i]) return;
                if(length(site[group[i]],site[group[j]])) {
                    ++d[i];++d[j];
                    prior[i]|=1<<j;
                }
            }
        }
        for(int k:d) if(k<5) return;
        ++checked[mode];
        for(int w=0;w<Words;++w) if(extend(0,w,valid[w])) return;
        ++gaps;
        if(examples.size()<100) examples.push_back({mode,centres[0].v,centres[0].w,
            centres[1].v,centres[1].w,group[0],group[1],group[2],group[3],group[4],low});
    }

    // Last point has no low neighbour. It is isolated, or is selected
    // by the first of its neighbours among the other high positions.
    void neutral() {
        int k=count-1;
        int deficit=0;
        for(int i=0;i<k;++i) {
            int d=degree_old[group[i]]+__builtin_popcount(contact[i]);
            for(int j=0;j<k;++j) if(i!=j && length(site[group[i]],site[group[j]])) ++d;
            if(d<4) return;
            if(d==4) deficit|=1<<i;
        }
        contact[k]=0;
        if(!deficit) for(int x:isolated) {
            bool ok=true;
            for(int j=0;j<k;++j)
                if(group[j]==x || length(site[x],site[group[j]])) {ok=false;break;}
            if(ok) {group[k]=x;solve();}
        }
        for(int i=0;i<k;++i) {
            if(deficit && i!=__builtin_ctz(deficit)) continue;
            for(int x:kids[group[i]]) {
                if(!deficit) {
                    bool skip=false;
                    for(int j=0;j<i;++j) if(length(site[group[j]],site[x])) {skip=true;break;}
                    if(skip) continue;
                }
                group[k]=x;
                solve();
            }
        }
    }

    vector<int> around(int t,int a,int b,int c=-1) const {
        vector<int> result;
        for(int x=0;x<Sites;++x) if(x!=a && x!=b && x!=c && length(centres[t],site[x]))
            result.push_back(x);
        return result;
    }
};

// Three low centres form the medial triangle of a triangle of side two.
// Two outer corners suffice. The third can be absent (mode 2) or present (3).
void three(int a,int b,Point r) {
    Point o=midpoint(site[a],site[b]);
    Point u=midpoint(site[a],r),v=midpoint(site[b],r);
    Test two(2,3,o,u,v);
    if(two.initialise()) {
        auto left=two.around(1,a,b), right=two.around(2,a,b);
        two.contact={3,5,2,4};
        for(int x:left) for(int y:right) if(x!=y) {
            two.group={a,b,x,y};
            two.solve();
        }
    }
    auto it=code.find(key(r));
    if(it==code.end() || it->second<=b) return;
    int c=it->second;
    Test all(3,3,o,u,v);
    if(!all.initialise()) return;
    all.contact={3,5,6,0};
    all.group={a,b,c};
    if(all.old_degree[0] && all.old_degree[1] && all.old_degree[2]) all.neutral();
    for(int t=0;t<3;++t) {
        all.contact[3]=1<<t;
        for(int x:all.around(t,a,b,c)) {all.group[3]=x;all.solve();}
    }
}

// Two low centres, two common high neighbours. The three other high
// positions are split as 1+1+neutral, 2+1, or 1+2.
void diamond(int a,int b) {
    Point u=common(site[a],site[b]),v=common(site[b],site[a]);
    Test t(1,2,u,v);
    if(!t.initialise()) return;
    auto left=t.around(0,a,b),right=t.around(1,a,b);
    t.contact={3,3,1,2};
    for(int x:left) for(int y:right) if(x!=y) {
        t.group={a,b,x,y};
        if(t.old_degree[0] && t.old_degree[1]) t.neutral();
        if(t.old_degree[1]) {
            t.contact[4]=1;
            for(int z:left) if(z>x && z!=y) {t.group[4]=z;t.solve();}
        }
        if(t.old_degree[0]) {
            t.contact[4]=2;
            for(int z:right) if(z>y && z!=x) {t.group[4]=z;t.solve();}
        }
    }
}


// Common unit neighbours of one high point and one old point modulo P.
Z mul(Z a,Z b) {
    assert(a>=0 && a<P && b>=0 && b<P);
    Z x=a*b;
    Z y=(x&P)+(x>>31);
    return y>=P?y-P:y;
}

Z inverse(Z a) {
    assert(0<a && a<P);
    Z y=a;
    for(int i=29;i>=0;--i) {
        y=mul(y,y);
        if(i!=1) y=mul(y,a);
    }
    assert(mul(y,a)==1);
    return y;
}

void add_centres(Point a,Point b,vector<Word>& out) {
    Z dx=mod(b.v-a.v),dy=mod(b.w-a.w);
    assert(dx || dy);
    if(!dx || !dy) return;
    Z discriminant=mod(mul(dx,dx)-mul(mul(4*Unit,dx),inverse(dy)));
    Z s=discriminant;
    for(int i=0;i<29;++i) s=mul(s,s);
    if(mul(s,s)!=discriminant) return;
    auto add=[&](Z t) {
        Point u{mod(a.v+t),mod(a.w+mul(Unit,inverse(t)))};
        assert(length(u,a) && length(u,b));
        if(!known.count(key(u))) out.push_back(key(u));
    };
    add(mul(mod(dx+s),inv2));
    if(s) add(mul(mod(dx-s),inv2));
}

// One common high point, two private points per side and an old anchor
// at each centre. The two orientations swap the centres, so one suffices.
void one_common() {
    vector<Word> keys;
    for(int a=0;a<Sites;++a) {
        keys.clear();
        for(Point p:old) add_centres(site[a],p,keys);
        sort(keys.begin(),keys.end());
        keys.erase(unique(keys.begin(),keys.end()),keys.end());
        for(Word entry:keys) {
            Point u{Z(entry>>32),Z(entry&UINT64_C(0xffffffff))};
            Point v=triangle(site[a],u);
            if(!binary_search(keys.begin(),keys.end(),key(v))) continue;
            Test t(0,2,u,v);
            assert(t.initialise());
            auto left=t.around(0,a,-1),right=t.around(1,a,-1);
            t.contact={3,1,1,2,2};
            for(int x:left) for(int y:left) if(x<y)
                for(int z:right) for(int w:right) if(z<w && z!=x && z!=y && w!=x && w!=y) {
                    t.group={a,x,y,z,w};
                    t.solve();
                }
        }
        if(a%3000==2999) cerr<<"high "<<a+1<<" anchors "<<anchored[0]
            <<" candidates "<<candidates[0]<<" checked "<<checked[0]<<" gaps "<<gaps<<endl;
    }
}

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    read(in);
    prepare();
    vector<Z> first,second;
    for(auto p:old) {first.push_back(p.v);second.push_back(p.w);}
    for(auto p:site) {first.push_back(p.v);second.push_back(p.w);}
    for(auto v:{&first,&second}) {
        sort(v->begin(),v->end());
        for(size_t j=2;j<v->size();++j) assert((*v)[j]!=(*v)[j-2]);
    }
    for(int a=0;a<Sites;++a) for(int b=a+1;b<Sites;++b) {
        if(length(site[a],site[b],4*Unit)) {
            three(a,b,triangle(site[a],site[b]));
            three(a,b,triangle(site[b],site[a]));
        }
        if(length(site[a],site[b],3*Unit)) diamond(a,b);
    }
    cerr<<"two common "<<checked[1]<<" two tips "<<checked[2]
        <<" three tips "<<checked[3]<<" gaps "<<gaps<<endl;
    one_common();
    cout<<"{\"positions\":"<<Sites<<",\"models\":"<<Models<<",\"old_old\":"<<old_old
        <<",\"old_links\":"<<old_links<<",\"site_links\":"<<site_links
        <<",\"gaps\":"<<gaps;
    auto report=[](const string& name,const Counts &v) {
        cout<<",\""<<name<<"\":[";
        for(int i=0;i<4;++i) cout<<(i?",":"")<<v[i];
        cout<<']';
    };
    report("starts",starts);report("free",free_centres);report("anchored",anchored);
    report("candidates",candidates);report("checked",checked);
    cout<<",\"examples\":[";
    for(size_t i=0;i<examples.size();++i) {
        if(i) cout<<',';
        cout<<'[';
        for(size_t j=0;j<examples[i].size();++j) cout<<(j?",":"")<<examples[i][j];
        cout<<']';
    }
    cout<<"]}"<<endl;
}
