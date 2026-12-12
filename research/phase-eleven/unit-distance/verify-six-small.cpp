// Exact covering by failed components of size one to three.
// Multiplicities in the first bank are allowed by the averaging argument.
#include <algorithm>
#include <array>
#include <cassert>
#include <bitset>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#ifdef NDEBUG
#error "Keep all certificate checks active"
#endif

using namespace std;
using Word=uint64_t;
constexpr int Old=1693, Models=985, Sites=11832, Four=5426, Singles=2744, Edges=56677;
int Events;
constexpr int Words=16;
using Mask=array<Word,Words>;
using Group=array<int,6>;
using Palette=array<Mask,5>;
using Bits=bitset<Sites>;
struct Component {
    int a,b,size,c;
};

int pop(const Mask &x,int words) {
    int count=0;
    for (int w=0;w<words;++w) count+=__builtin_popcountll(x[w]);
    return count;
}

struct Bank {
    int models=0,words=0;
    Mask world{};
    vector<Mask> good;
    vector<int> rank;
    vector<int> score;
    array<vector<int>,4> ranked;
    array<vector<array<Word,4>>,4> sample;
    array<vector<int>,4> misses;


    void prepare(const vector<string>& rows,const vector<vector<int>>& old,const vector<Component>& components) {
        good.resize(Events);rank.resize(Events);score.resize(Events);
        models=rows.size();
        words=(models+63)/64;
        assert(0<models && words<=Words);
        vector<Palette> forbidden(Old),palette(Sites);
        for (int j=0;j<models;++j) {
            assert(rows[j].size()==Old);
            Word bit=Word(1)<<(j%64);
            world[j/64]|=bit;
            for (int t=0;t<Old;++t) {
                int c=rows[j][t]-'0';
                assert(0<=c && c<5);
                forbidden[t][c][j/64]|=bit;
            }
        }
        for (int i=0;i<Sites;++i) {
            palette[i].fill(world);
            for (int t : old[i]) for (int c=0;c<5;++c)
                for (int w=0;w<words;++w) palette[i][c][w]&=~forbidden[t][c][w];
        }
        for (int j=0;j<Events;++j) {
            auto [a,b,size,t]=components[j];
            auto &r=good[j];
            r.fill(0);
            for (int c=0;c<5;++c) {
                if (size==1) {
                    for (int w=0;w<words;++w) r[w]|=palette[a][c][w];
                } else if (size==2) {
                    for (int d=0;d<5;++d) if (c!=d)
                        for (int w=0;w<words;++w) r[w]|=palette[a][c][w]&palette[b][d][w];
                } else {
                    // A negative last index encodes an edge between the two leaves.
                    int z=t<0?-t-1:t;
                    for (int d=0;d<5;++d) if (c!=d)
                        for (int e=0;e<5;++e) if (c!=e && (t>=0 || d!=e))
                            for (int w=0;w<words;++w)
                                r[w]|=palette[a][c][w]&palette[b][d][w]&palette[z][e][w];
                }
            }
            score[j]=(models-pop(r,words))*6/size;
        }
        iota(rank.begin(),rank.end(),0);
        stable_sort(rank.begin(),rank.end(),[&](int a,int b) {return score[a]>score[b];});
        for (int j:rank) {
            int size=components[j].size;
            ranked[size].push_back(j);
            sample[size].push_back({good[j][0],good[j][1],good[j][2],good[j][3]});
            misses[size].push_back(score[j]*size/6);
        }
        int active=0;
        while (active<Events && score[rank[active]]>=models) ++active;
        cerr<<"models "<<models<<" peak_score "<<score[rank[0]]<<" root choices "<<active<<endl;
    }
};

// At the final step a component must block all surviving original models.
// Restrict to a 12-bit window first. Each entry stores the supersets of
// the requested pattern of blocked positions in that window.
struct EndIndex {
    static constexpr int width=12, windows=5, range=1<<width;
    array<vector<vector<int>>,4> data;
    void build(const Bank &b) {
        assert(b.models==Models);
        for(int pick=1;pick<=3;++pick) {
            auto &d=data[pick];
            d.resize(windows*range);
            for(int j:b.ranked[pick]) {
                Word bad=~b.good[j][0];
                for(int t=0;t<windows;++t) {
                    int v=(bad>>(width*t))&(range-1);
                    for(int u=v;u;u=(u-1)&v) d[t*range+u].push_back(j);
                }
            }
        }
    }
    const vector<int>& options(const Bank &b,int pick,Word required) const {
        const auto *best=&b.ranked[pick];
        for(int t=0;t<windows;++t) {
            int u=(required>>(width*t))&(range-1);
            if (!u) continue;
            const auto &v=data[pick][t*range+u];
            if(v.size()<best->size()) {
                best=&v;
                if(v.empty()) break;
            }
        }
        return *best;
    }
};

struct Search {
    EndIndex index;
    Bank weighted,base;
    vector<Component> components;
    array<Bits,Sites> closed{};
    array<int,6> path{};
    vector<int> disabled;
    vector<int> restore;
    Group group{};
    array<uint64_t,7> visits{},switches{},scanned{};
    array<uint64_t,7> by_count{};
    vector<Group> gaps;
    chrono::steady_clock::time_point start;

    void read(istream &in) {
        int n,m,p,w;
        assert(in>>n>>m>>p>>w && n==Sites && m==Models && p==Edges && 0<w && w<=64*Words);
        vector<string> first(w),second(m);
        for (auto &s:first) assert(in>>s);
        for (auto &s:second) assert(in>>s);
        vector<vector<int>> old(n);
        for (int i=0;i<n;++i) {
            int d;
            assert(in>>d && d>=3 && d<=Old && (d>=4)==(i<Four) && (d>=5)==(i<Singles));
            old[i].resize(d);
            for (int &x : old[i]) assert(in>>x && x>=0 && x<Old);
            closed[i].set(i);
            if (i<Singles) components.push_back({i,-1,1,0});
        }
        vector<vector<int>> near(n);
        for (int j=0;j<p;++j) {
            int a,b;
            assert(in>>a>>b && 0<=a && a<b && b<n && !closed[a][b]);
            closed[a].set(b);closed[b].set(a);
            near[a].push_back(b);
            near[b].push_back(a);
            if (b<Four) components.push_back({a,b,2,0});
        }
        assert(components.size()==Singles+18432);
        for (int a=0;a<n;++a) {
            auto &row=near[a];
            sort(row.begin(),row.end());
            for (size_t i=0;i<row.size();++i) for (size_t j=i+1;j<row.size();++j) {
                int b=row[i],t=row[j];
                bool triangle=closed[b][t];
                if (triangle ? a>b : t>=Four) continue;
                components.push_back({a,b,3,triangle?-t-1:t});
            }
        }
        Events=int(components.size());
        disabled.assign(Events,0);
        cerr<<"components "<<Events<<endl;
        string extra;
        assert(!(in>>extra));
        assert(first.size()==224);
        weighted.prepare(first,old,components);
        // Distribute the first 60 original colourings among the windows.
        vector<string> ordered;
        static_assert(gcd(233,Models)==1);
        for(int i=0;i<Models;++i) ordered.push_back(second[i*233%Models]);
        second.swap(ordered);
        base.prepare(second,old,components);
        index.build(base);
    }

    void save(int depth) {
        Group answer=group;
        sort(answer.begin(),answer.end());
        assert(adjacent_find(answer.begin(),answer.end())==answer.end());
        for (auto b : {&weighted,&base}) for (int w=0;w<b->words;++w) {
            Word r=b->world[w];
            for (int j=0;j<depth;++j) r&=b->good[path[j]][w];
            assert(!r);
        }
        gaps.push_back(answer);
        ++by_count[depth];
    }

    bool permitted(int j,int used) const {
        if (disabled[j]) return false;
        auto [a,b,size,raw]=components[j];
        int t=raw<0?-raw-1:raw;
        for(int i=0;i<used;++i) {
            const auto &f=closed[group[i]];
            if(f[a] || (size>=2 && f[b]) || (size==3 && f[t])) return false;
        }
        return true;
    }

    void append(int j,int used,int depth) {
        auto [a,b,size,raw]=components[j];
        group[used]=a;
        if(size>=2) group[used+1]=b;
        if(size==3) group[used+2]=raw<0?-raw-1:raw;
        path[depth]=j;
    }

    void last(int used,int depth,const Mask& r,bool original) {
        int left=6-used;
        Word required=base.world[0];
        for(int d=0;d<depth;++d) required&=base.good[path[d]][0];
        const auto &options=index.options(base,left,required);
        scanned[used]+=options.size();
        for(int j:options) {
            if(base.good[j][0]&required) continue;
            if(!original) {
                const auto &z=weighted.good[j];
                if((r[0]&z[0])|(r[1]&z[1])|(r[2]&z[2])|(r[3]&z[3])) continue;
            }
            bool clear=true;
            for(int w=1;w<base.words;++w) {
                Word u=base.good[j][w];
                for(int i=0;i<depth;++i) u&=base.good[path[i]][w];
                if(u) { clear=false;break; }
            }
            if(clear && permitted(j,used)) {
                append(j,used,depth);
                save(depth+1);
            }
        }
    }

    void visit(int used,int depth,const Mask &r,int total,bool original) {
        ++visits[used];
        int left=6-used;
        assert(left>0 && depth<6);
        if (!total && !original) {
            ++switches[used];
            Mask other=base.world;
            for(int i=0;i<depth;++i) for(int w=0;w<base.words;++w)
                other[w]&=base.good[path[i]][w];
            int n=pop(other,base.words);
            assert(n>0);
            visit(used,depth,other,n,true);
            return;
        }
        assert(total);
        if(left<=3) last(used,depth,r,original);
        if(left==1) return;
        const Bank &b=original?base:weighted;
        const size_t prior=restore.size();
        Mask next{};
        for(int pick=min(left-1,3);pick>=1;--pick) {
            int threshold=(pick*total+left-1)/left;
            const auto &ranking=b.ranked[pick];
            const auto &quick=b.sample[pick];
            const auto &miss=b.misses[pick];
            const auto end=lower_bound(miss.begin(),miss.end(),threshold-1,greater<int>())-miss.begin();
            scanned[used]+=end;
            for(ptrdiff_t k=0;k<end;++k) {
                int keep=0;
                if(!original) {
                    const auto &u=quick[k];
                    keep=__builtin_popcountll(r[0]&u[0])+__builtin_popcountll(r[1]&u[1])+
                         __builtin_popcountll(r[2]&u[2])+__builtin_popcountll(r[3]&u[3]);
                    if(total-keep<threshold) continue;
                    for(int w=0;w<4;++w) next[w]=r[w]&u[w];
                } else {
                    const auto &v=b.good[ranking[k]];
                    for(int w=0;w<b.words;++w) {
                        next[w]=r[w]&v[w];
                        keep+=__builtin_popcountll(next[w]);
                    }
                    if(total-keep<threshold) continue;
                }
                int j=ranking[k];
                if(!permitted(j,used)) continue;
                disabled[j]=1;
                restore.push_back(j);
                append(j,used,depth);
                visit(used+pick,depth+1,next,keep,original);
                if(used==0 && (restore.size()%(pick==1?5:500)==0 || restore.size()<=5 || (pick==1 && restore.size()<=5667))) {
                    cerr<<"roots "<<restore.size()<<" gaps "<<gaps.size()<<" visits";
                    for(auto count:visits) cerr<<' '<<count;
                    cerr<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
                }
            }
        }
        while (restore.size()>prior) {
            disabled[restore.back()]=0;
            restore.pop_back();
        }
    }
    void run() {
        start=chrono::steady_clock::now();
        visit(0,0,weighted.world,weighted.models,false);
        sort(gaps.begin(),gaps.end());
        assert(adjacent_find(gaps.begin(),gaps.end())==gaps.end());
        cout<<"{\"models\":"<<Models<<",\"weighted\":"<<weighted.models<<",\"sites\":"<<Sites
            <<",\"missing_count\":"<<gaps.size();
        auto report=[](const string &name,const auto &items) {
            cout<<",\""<<name<<"\":[";
            for (size_t i=0;i<items.size();++i) cout<<(i?",":"")<<items[i];
            cout<<']';
        };
        cout<<",\"components\":"<<Events;
        report("missing_by_components",by_count);
        report("visits",visits);
        report("switches",switches);
        report("scans",scanned);
        cout<<",\"first_missing\":[";
        for (size_t i=0;i<gaps.size();++i) {
            if (i) cout<<',';
            cout<<'[';
            for (int j=0;j<6;++j) cout<<(j?",":"")<<gaps[i][j];
            cout<<']';
        }
        cout<<"]}"<<endl;
    }
};

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    static Search search;
    search.read(in);
    search.run();
}

