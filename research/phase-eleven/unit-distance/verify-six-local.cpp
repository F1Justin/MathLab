// Certify six local additions, including a site with exactly two old neighbours.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

#ifdef NDEBUG
#error "Build with assertions enabled"
#endif

using namespace std;
using Word = uint64_t;
using Id = uint16_t;
constexpr int N = 31677, Four = 5426, Three = 11832, Old = 1693, Singles = 2744, Pairs = 18432;
constexpr int Windows = 8, Entries = 1 << 16, Lanes = 16;
using Mask = array<Word, Lanes>;
using PointSet = bitset<N>;
using Group = array<int, 6>;
using Palette = array<Mask, 5>;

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

struct Scan {
    array<int,N> old{};
    array<Mask,N> nonempty{};
    int models, words;
    Mask world{};
    array<Palette, N> palette{};
    array<PointSet, N> closed{};
    array<vector<int>, N> near;
    vector<pair<int, int>> edges;
    vector<vector<Id>> blockers;
    vector<int> sparse;
    Index singleton, pairSite;
    Group chosen{};
    vector<Group> examples;
    uint64_t missing = 0, misses[6]{};
    uint64_t roots=0, triples=0, closed_core=0, pair_tests=0, two_singles=0;
    uint64_t touched_five=0, isolated_tests=0, connected[2]{}, hard_connected=0;
    chrono::steady_clock::time_point start;

    void status(const string &s) const {
        cerr << s << " triples " << triples << " full4 " << closed_core << " full5 " << touched_five << " full6 " << connected[0]+connected[1] << " missing " << missing << " elapsed_seconds "
             << chrono::duration<double>(chrono::steady_clock::now()-start).count() << endl;
    }

    void read(istream &in) {
        int n, count;
        assert(in >> n >> models >> count);
        assert(n == N && count == 203460 && models == 985);
        words = (models+63) / 64;
        for (int m = 0; m < models; ++m) world[m / 64] |= Word(1) << (m % 64);
        vector<vector<Id>> raw(models);
        vector<Palette> original(N), forbidden(Old);
        for (int m=0;m<models;++m) {
            string row;
            assert(in >> row && int(row.size())==Old);
            for (int j=0;j<Old;++j) {
                int c=row[j]-'0';
                assert(0<=c && c<5);
                forbidden[j][c][m/64] |= Word(1) << (m%64);
            }
        }
        for (int i=0;i<N;++i) {
            assert(in>>old[i] && 2<=old[i] && old[i]<=Old);
            assert((i<Singles)==(old[i]>=5) && (i<Four)==(old[i]>=4) && (i<Three)==(old[i]>=3));
            original[i].fill(world);
            for (int j=0;j<old[i];++j) {
                int x;
                assert(in>>x && x>=0 && x<Old);
                for (int c=0;c<5;++c) for (int w=0;w<words;++w) original[i][c][w]&=~forbidden[x][c][w];
            }
            Mask supported{};
            for (auto &mask : original[i]) for (int w=0;w<words;++w) supported[w]|=mask[w];
            if (i < Singles) {
                for (int m = 0; m < models; ++m) {
                    if (!(supported[m/64] & (Word(1) << (m%64)))) raw[m].push_back(i);
                }
            }
            closed[i].set(i);
        }
        for (int k = 0; k < count; ++k) {
            int i, j;
            assert(in >> i >> j && 0 <= i && i < j && j < N && !closed[i][j]);
            if (j<Four) edges.emplace_back(i, j);
            closed[i].set(j); closed[j].set(i);
            near[i].push_back(j); near[j].push_back(i);
        }
        assert(edges.size()==Pairs);
        for (auto &row:near) sort(row.begin(),row.end());
        string extra;
        assert(!(in >> extra));

        // Spread high blocking frequencies across windows. The order has no
        // bearing on the exact set of models used in the final test.
        vector<bool> used(models, false);
        vector<int> perm;
        for (int p = 0; p < Windows; ++p) {
            array<int, Singles> hits{};
            for (int t = 0; t < 16; ++t) {
                uint64_t best = UINT64_MAX;
                int choice = -1;
                for (int m = 0; m < models; ++m) if (!used[m]) {
                    uint64_t cost = 0;
                    for (int i : raw[m]) cost += Word(1) << (2 * hits[i]);
                    if (cost < best) { best = cost; choice = m; }
                }
                assert(choice >= 0);
                perm.push_back(choice);
                for (int i : raw[choice]) ++hits[i];
                used[choice] = true;
            }
        }
        for (int m = 0; m < models; ++m) if (!used[m]) perm.push_back(m);
        assert(int(perm.size()) == models);
        for (int m = 0; m < models; ++m) {
            int source = perm[m];
            for (int i = 0; i < N; ++i) for (int c = 0; c < 5; ++c) {
                if (original[i][c][source/64] & (Word(1) << (source%64)))
                    palette[i][c][m/64] |= Word(1) << (m%64);
            }
            blockers.push_back(raw[source]);
            sparse.push_back(m);
        }
        stable_sort(sparse.begin(), sparse.end(), [&](int a, int b) {
            return blockers[a].size() < blockers[b].size();
        });
        for (int i = 0; i < N; ++i) {
            Mask supported{};
            for (auto &mask : palette[i])
                for (int w = 0; w < words; ++w) supported[w] |= mask[w];
            nonempty[i]=supported;
            if (i<Singles) singleton.supports.push_back(supported);
        }
    }

    // Return all model bits admitting a proper assignment on the chosen
    // prefix. Once a bit has succeeded it need not search other labels.
    template<bool Any>
    Word extend(int k, int d, int w, Word remaining, Group &label) const {
        assert(0 <= d && d < k && k <= 6 && 0 <= w && w < words);
        int v = chosen.at(d);
        unsigned colours = 31;
        for (int a = 0; a < d; ++a) if (closed[v][chosen[a]]) colours &= ~(1u << label[a]);
        Word found = 0;
        while (colours && remaining) {
            int c = __builtin_ctz(colours);
            colours &= colours-1;
            Word test = remaining & palette[v][c][w];
            if (!test) continue;
            label.at(d) = c;
            Word success = d+1 == k ? test : extend<Any>(k, d+1, w, test, label);
            if (Any && success) return success;
            found |= success;
            remaining &= ~success;
        }
        return found;
    }

    Mask exact_mask(int k, int first_word = 0) const {
        Group label{};
        Mask out{};
        for (int w = first_word; w < words; ++w) out[w] = extend<false>(k, 0, w, world[w], label);
        return out;
    }

    void found(int kind) {
        Group g = chosen;
        sort(g.begin(), g.end());
        assert(adjacent_find(g.begin(), g.end()) == g.end());
        for (Word w : exact_mask(6)) assert(w == 0);
        ++missing;
        ++misses[kind];
        if (examples.size() < 500) examples.push_back(g);
    }

    static bool disjoint(const Mask &a, const Mask &b) {
        for (int w = 0; w < Lanes; ++w) if (a[w] & b[w]) return false;
        return true;
    }

    static bool disjoint(const Mask &a, const Mask &b, const Mask &c) {
        for (int w = 0; w < Lanes; ++w) if (a[w] & b[w] & c[w]) return false;
        return true;
    }

    int pivot(const Mask &r) const {
        for (int m : sparse) if (r[m/64] & (Word(1) << (m%64))) return m;
        assert(false && "No bank witness before the last position");
        return -1;
    }


    // Both remaining points are disjoint from the four-point star and have
    // no edge into it. They are isolated points or form a separate edge.
    void detached_pair() {
        ++closed_core;
        Mask r=exact_mask(4);
        PointSet blocked=closed[chosen[0]]|closed[chosen[1]]|closed[chosen[2]]|closed[chosen[3]];
        int p=Index::best(r);
        Id required=Index::window(r,p);
        pairSite.candidates(p,required,[&](int e) {
            auto [x,y]=edges[e];
            if (blocked[x] || blocked[y]) return;
            ++pair_tests;
            if (disjoint(r,pairSite.supports[e])) {
                chosen[4]=x;chosen[5]=y;
                found(0);
            }
        });
        int m=pivot(r);
        for (int x : blockers[m]) {
            if (blocked[x]) continue;
            blocked.set(x);
            const Mask &a=nonempty[x];
            singleton.candidates(p,Id(required & Index::window(a,p)),[&](int y) {
                if (blocked[y] || closed[x][y]) return;
                ++two_singles;
                if (disjoint(r,a,nonempty[y])) {
                    chosen[4]=x;chosen[5]=y;
                    found(1);
                }
            });
        }
    }

    // Valid partial label choices in the first 64 models. A failure only
    // triggers a more complete test. No model is ruled out by a greedy trial.
    struct Greedy {
        array<array<Word,5>,5> used{};
        Word after4=0, after5=0;
    };
    Word one_more(Greedy &a,int i,Word mask) const {
        assert(0<=i && i<=4);
        int x=chosen[i];
        Word available=mask;
        for (int c=0;c<5;++c) {
            Word trial=available&palette[x][c][0];
            for (int j=0;j<i;++j) if (closed[x][chosen[j]]) trial&=~a.used[j][c];
            a.used[i][c]=trial;
            available&=~trial;
        }
        return mask&~available;
    }

    void isolated_last(const Greedy &g) {
        ++touched_five;
        for (int p=0;p<4;++p) if (singleton.empty(p,Id(g.after5>>(16*p)))) return;
        Group label{};
        Word first=extend<false>(5,0,0,world[0],label);
        for (int p=0;p<4;++p) if (singleton.empty(p,Id(first>>(16*p)))) return;
        Mask r=exact_mask(5,1);
        r[0]=first;
        int p=Index::best(r);
        singleton.candidates(p,Index::window(r,p),[&](int z) {
            for (int i=0;i<5;++i) if (closed[z][chosen[i]]) return;
            ++isolated_tests;
            if (disjoint(r,nonempty[z])) {
                chosen[5]=z;
                found(2);
            }
        });
    }

    void complete(const Greedy &g,int z,int kind) {
        ++connected[kind];
        for (int c=0;c<5;++c) {
            Word chosen_here=g.after5&palette[z][c][0];
            if (!chosen_here) continue;
            for (int j=0;j<5;++j) if (closed[z][chosen[j]]) chosen_here&=~g.used[j][c];
            if (chosen_here) return;
        }
        ++hard_connected;
        chosen[5]=z;
        Group label{};
        for (int w=0;w<words;++w) if (extend<true>(6,0,w,world[w],label)) return;
        found(3+kind);
    }

    struct Option {
        int x,bits;
        bool needs_edge;
    };
    vector<Option> options;

    // A unique root r of old degree 2, and its three lowest-numbered
    // neighbours in the six-point set. Every other r-neighbour must follow.
    void star() {
        ++triples;
        int need1=0, need2=0;
        for (int i=1;i<4;++i) {
            int x=chosen[i];
            int deficit=4-old[x];
            for (int j=1;j<4;++j) if (i!=j && closed[x][chosen[j]]) --deficit;
            if (deficit>0) need1|=1<<i;
            if (deficit==2) need2|=1<<i;
        }
        // Two different sites needing both further positions already have
        // the root as a common neighbour. Three common neighbours are impossible.
        if (need2 && (need2&(need2-1))) return;
        if (!need1) detached_pair();
        options.clear();
        const int root=chosen[0];
        for (int i=0;i<4;++i) {
            if (need2 && !(need2&(1<<i))) continue;
            for (int x : near[chosen[i]]) {
                if (x>=Three && x<root) continue;
                if (x==root || x==chosen[1] || x==chosen[2] || x==chosen[3]) continue;
                int bits=0;
                for (int j=0;j<4;++j) if (closed[x][chosen[j]]) bits|=1<<j;
                if ((bits&1) && x<=chosen[3]) continue;
                if (!need2 && (bits&((1<<i)-1))) continue;
                int degree=old[x]+__builtin_popcount(bits);
                if (degree>=4) options.push_back({x,bits,degree==4});
            }
        }
        if (options.empty()) return;
        Greedy g;
        g.after4=world[0];
        for (int j=0;j<4;++j) g.after4=one_more(g,j,g.after4);
        for (size_t i=0;i<options.size();++i) {
            auto [x,bits,needs_edge]=options[i];
            chosen[4]=x;
            int missing=need1 & ~bits;
            bool prepared=false;
            if (!need2 && !missing) {
                // Exactly one further point, x, meets the star. A distant
                // last point either touches x alone or is fully isolated.
                g.after5=one_more(g,4,g.after4);
                prepared=true;
                if (!needs_edge) isolated_last(g);
                for (int z : near[x]) {
                    if (z>=Four) break;
                    if (closed[z][root] || closed[z][chosen[1]] || closed[z][chosen[2]]
                            || closed[z][chosen[3]]) continue;
                    complete(g,z,0);
                }
            }
            for (size_t j=i+1;j<options.size();++j) {
                auto [z,more,other_needs_edge]=options[j];
                if (missing & ~more) continue;
                if ((needs_edge || other_needs_edge) && !closed[x][z]) continue;
                if (!prepared) {
                    g.after5=one_more(g,4,g.after4);
                    prepared=true;
                }
                complete(g,z,1);
            }
        }
    }

    void run() {
        start=chrono::steady_clock::now();
        singleton.build();
        for (auto [a,b] : edges) {
            chosen[0]=a;
            chosen[1]=b;
            pairSite.supports.push_back(exact_mask(2));
        }
        pairSite.build();
        status("ready");
        vector<int> leaves;
        for (int r=Three;r<N;++r) {
            chosen[0]=r;
            leaves.clear();
            for (int x : near[r]) if (x<Three || x>r) leaves.push_back(x);
            ++roots;
            for (int i=0;i<int(leaves.size());++i) {
                chosen[1]=leaves[i];
                for (int j=i+1;j<int(leaves.size());++j) {
                    chosen[2]=leaves[j];
                    for (int k=j+1;k<int(leaves.size());++k) {
                        chosen[3]=leaves[k];
                        star();
                    }
                }
            }
            if (roots%500==0) status("roots "+to_string(roots));
        }
        status("complete");
        cout<<"{\"sites\":"<<N<<",\"models\":"<<models<<",\"roots\":"<<roots
            <<",\"stars\":"<<triples<<",\"four_full\":"<<closed_core
            <<",\"edge_tests\":"<<pair_tests<<",\"isolate_pairs\":"<<two_singles
            <<",\"five_full\":"<<touched_five<<",\"isolate_tests\":"<<isolated_tests
            <<",\"one_linked\":"<<connected[0]<<",\"two_linked\":"<<connected[1]
            <<",\"connected_fallback\":"<<hard_connected
            <<",\"missing_count\":"<<missing<<",\"missing_by_case\":[";
        for (int i=0;i<5;++i) cout<<(i?",":"")<<misses[i];
        cout<<"],\"first_missing\":[";
        for (size_t i=0;i<examples.size();++i) {
            if (i) cout<<',';
            cout<<'[';
            for (int j=0;j<6;++j) cout<<(j?",":"")<<examples[i][j];
            cout<<']';
        }
        cout<<"]}"<<endl;
    }
};

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    static Scan solver;
    solver.read(in);
    solver.run();
}

