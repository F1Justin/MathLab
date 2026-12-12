// Certify five-point extensions with a nontrivial added component.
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
constexpr int N = 5426, Singles = 2744, Pairs = 18432;
constexpr int Windows = 8, Entries = 1 << 16, Lanes = 18;
using Mask = array<Word, Lanes>;
using PointSet = bitset<N>;
using Group = array<int, 5>;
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
    string mode;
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
    uint64_t sizes[6]{}, exact[6]{}, first[6]{};
    uint64_t pairPairs = 0, hardFour = 0, hardFive = 0;
    vector<int> frontier;
    PointSet marked;
    chrono::steady_clock::time_point start;

    void status(const string &s) const {
        cerr << s << " missing " << missing << " elapsed_seconds "
             << chrono::duration<double>(chrono::steady_clock::now()-start).count() << endl;
    }

    void read(istream &in) {
        int n, count;
        assert(in >> n >> models >> count);
        assert(n == N && count == Pairs && models >= Windows * 16 && models <= 64 * Lanes);
        words = (models+63) / 64;
        for (int m = 0; m < models; ++m) world[m / 64] |= Word(1) << (m % 64);
        vector<vector<Id>> raw(models);
        vector<Palette> original(N);
        for (int i = 0; i < N; ++i) {
            Mask supported{};
            for (auto &mask : original[i]) {
                string line;
                assert(in >> line && int(line.size()) == models);
                for (int m = 0; m < models; ++m) {
                    assert(line[m] == '0' || line[m] == '1');
                    if (line[m] == '1') mask[m/64] |= Word(1) << (m%64);
                }
                for (int w = 0; w < words; ++w) supported[w] |= mask[w];
            }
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
            edges.emplace_back(i, j);
            closed[i].set(j); closed[j].set(i);
            near[i].push_back(j); near[j].push_back(i);
        }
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
        for (int i = 0; i < Singles; ++i) {
            Mask supported{};
            for (auto &mask : palette[i])
                for (int w = 0; w < words; ++w) supported[w] |= mask[w];
            singleton.supports.push_back(supported);
        }
    }

    // Return all model bits admitting a proper assignment on the chosen
    // prefix. Once a bit has succeeded it need not search other labels.
    template<bool Any>
    Word extend(int k, int d, int w, Word remaining, Group &label) const {
        assert(0 <= d && d < k && k <= 5 && 0 <= w && w < words);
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
        for (Word w : exact_mask(5)) assert(w == 0);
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

    // Components 2+1+1+1 or 3+1+1. Eligible positions for the one-point
    // components have at least five old contacts and avoid all chosen sites.
    void tails(int depth, const Mask &r, PointSet eligible, int kind) {
        int m = pivot(r);
        int p = Index::best(r);
        Id required = Index::window(r, p);
        auto &masks = singleton.supports;
        for (int i : blockers[m]) {
            if (!eligible[i]) continue;
            eligible.reset(i);
            chosen[depth] = i;
            if (depth == 2) {
                Mask next{};
                for (int w = 0; w < words; ++w) next[w] = r[w] & masks[i][w];
                tails(3, next, eligible & ~closed[i], kind);
            } else {
                ++first[kind];
                Id left = required & Index::window(masks[i], p);
                singleton.candidates(p, left, [&](int j) {
                    if (!eligible[j] || closed[i][j]) return;
                    ++exact[kind];
                    if (disjoint(r, masks[i], masks[j])) {
                        chosen[4] = j;
                        found(kind);
                    }
                });
            }
        }
    }

    void edges_with_tails() {
        for (auto [i, j] : edges) {
            chosen[0] = i; chosen[1] = j;
            pairSite.supports.push_back(exact_mask(2));
        }
        pairSite.build();
        status("pair index");
        for (int e = 0; e < Pairs; ++e) {
            auto [i, j] = edges[e];
            chosen[0] = i; chosen[1] = j;
            tails(2, pairSite.supports[e], ~(closed[i] | closed[j]), 0);
        }
        status("2+1+1+1");
        for (int e = 0; e < Pairs; ++e) {
            auto [i, j] = edges[e];
            PointSet blocked = closed[i] | closed[j];
            chosen[0] = i; chosen[1] = j;
            const auto &a = pairSite.supports[e];
            int p = Index::best(a);
            Id required = Index::window(a, p);
            for (int f = e+1; f < Pairs; ++f) {
                int k = edges[f].first, l = edges[f].second;
                if (blocked[k] || blocked[l]) continue;
                ++pairPairs;
                const auto &b = pairSite.supports[f];
                Id left = required & Index::window(b, p);
                singleton.candidates(p, left, [&](int x) {
                    if (blocked[x] || closed[k][x] || closed[l][x]) return;
                    ++exact[1];
                    if (disjoint(a, b, singleton.supports[x])) {
                        chosen[2] = k; chosen[3] = l; chosen[4] = x;
                        found(1);
                    }
                });
            }
        }
        status("2+2+1");
    }

    void triple() {
        Mask r = exact_mask(3);
        PointSet blocked = closed[chosen[0]] | closed[chosen[1]] | closed[chosen[2]];
        tails(3, r, ~blocked, 2);
        int p = Index::best(r);
        pairSite.candidates(p, Index::window(r, p), [&](int e) {
            auto [a, b] = edges[e];
            if (blocked[a] || blocked[b]) return;
            ++exact[3];
            if (disjoint(r, pairSite.supports[e])) {
                chosen[3] = a; chosen[4] = b;
                found(3);
            }
        });
    }

    void four() {
        Group label{};
        Word first_word = extend<false>(4, 0, 0, world[0], label);
        for (int p = 0; p < 4; ++p)
            if (singleton.empty(p, Id(first_word >> (16*p)))) return;
        ++hardFour;
        Mask r = exact_mask(4, 1);
        r[0] = first_word;
        PointSet blocked;
        for (int d = 0; d < 4; ++d) blocked |= closed[chosen[d]];
        int p = Index::best(r);
        singleton.candidates(p, Index::window(r, p), [&](int x) {
            if (blocked[x]) return;
            ++exact[4];
            if (disjoint(r, singleton.supports[x])) {
                chosen[4] = x;
                found(4);
            }
        });
    }

    // Greedily label the first four sites in the first 64 models. This is
    // used only as a sufficient condition, with exhaustive fallback.
    struct Early {
        array<array<Word, 5>, 4> used{};
        Word good;
    };

    Early prepare_early() const {
        Early a{};
        a.good = world[0];
        for (int i = 0; i < 4; ++i) {
            Word unassigned = a.good;
            for (int c = 0; c < 5; ++c) {
                Word possible = unassigned & palette[chosen[i]][c][0];
                for (int j = 0; j < i; ++j)
                    if (closed[chosen[i]][chosen[j]]) possible &= ~a.used[j][c];
                a.used[i][c] = possible;
                unassigned &= ~possible;
            }
            a.good &= ~unassigned;
        }
        return a;
    }

    void five(const Early &a) {
        int x = chosen[4];
        for (int c = 0; c < 5; ++c) {
            Word possible = a.good & palette[x][c][0];
            for (int j = 0; j < 4; ++j)
                if (closed[x][chosen[j]]) possible &= ~a.used[j][c];
            if (possible) return;
        }
        ++hardFive;
        Group label{};
        for (int w = 0; w < words; ++w) {
            if (extend<true>(5, 0, w, world[w], label)) return;
        }
        found(5);
    }

    // Root is the smallest vertex. A new connected set must take a first
    // vertex in the current frontier. Its siblings remain marked until the
    // parent list is exhausted, precluding reintroduction of skipped sites.
    void grow(int k, size_t begin) {
        ++sizes[k];
        if (mode != "connected") {
            if (k == 3) triple();
            if (k == 4) four();
        }
        if (k == 4 && mode == "split") return;
        assert(1 <= k && k <= 4);
        int last = chosen[k-1];
        size_t old_end = frontier.size();
        for (int x : near[last]) if (x > chosen[0] && !marked[x]) {
            frontier.push_back(x);
            marked.set(x);
        }
        size_t end = frontier.size();
        if (k == 4) {
            if (begin < end) {
                Early attempts = prepare_early();
                for (size_t pos = begin; pos < end; ++pos) {
                    chosen[4] = frontier[pos];
                    ++sizes[5];
                    five(attempts);
                }
            }
        } else {
            for (size_t pos = begin; pos < end; ++pos) {
                chosen[k] = frontier[pos];
                grow(k+1, pos+1);
            }
        }
        for (size_t pos = old_end; pos < end; ++pos) marked.reset(frontier[pos]);
        frontier.resize(old_end);
    }

    void scan() {
        if (mode != "connected") {
            singleton.build();
            edges_with_tails();
        }
        for (int i = 0; i < N; ++i) {
            chosen[0] = i;
            grow(1, 0);
            assert(frontier.empty() && marked.none());
            if (i == 199 || i % 1000 == 999) status("through root " + to_string(i));
        }
        assert(sizes[2] == Pairs);
        uint64_t wedges = 0, triangles = 0;
        for (int i = 0; i < N; ++i) {
            wedges += near[i].size() * (near[i].size()-1) / 2;
            for (int u : near[i]) for (int v : near[i])
                if (i < u && u < v && closed[u][v]) ++triangles;
        }
        assert(sizes[3] == wedges - 2*triangles);
        sort(examples.begin(), examples.end());
        assert(adjacent_find(examples.begin(), examples.end()) == examples.end());
        status("complete");
    }

    void report() const {
        cout << "{\"mode\":\"" << mode << "\",\"sites\":" << N << ",\"models\":" << models
             << ",\"edges\":" << Pairs << ",\"connected_sizes\":[";
        for (int d = 1; d <= 5; ++d) cout << (d == 1 ? "" : ",") << sizes[d];
        cout << "],\"pair_pairs\":" << pairPairs << ",\"four_after_fast_path\":" << hardFour
             << ",\"five_after_fast_path\":" << hardFive << ",\"missing_count\":" << missing
             << ",\"component_tests\":{";
        string names[] = {"2111","221","311","32","41","5"};
        for (int k = 0; k < 6; ++k) {
            if (k) cout << ',';
            cout << '"' << names[k] << "\":{\"branch_last\":" << first[k]
                 << ",\"candidate_checks\":" << exact[k] << ",\"missing\":" << misses[k] << '}';
        }
        cout << "},\"first_missing\":[";
        bool first_item = true;
        for (const auto &g : examples) {
            if (!first_item) cout << ',';
            first_item = false;
            cout << '[' << g[0] << ',' << g[1] << ',' << g[2] << ',' << g[3] << ',' << g[4] << ']';
        }
        cout << "]}" << endl;
    }
};

static Scan run;
int main(int argc, char **argv) {
    assert(argc == 3);
    ifstream input(argv[1]);
    assert(input);
    run.mode = argv[2];
    assert(run.mode == "split" || run.mode == "connected" || run.mode == "both");
    run.start = chrono::steady_clock::now();
    run.read(input);
    run.scan();
    run.report();
}
