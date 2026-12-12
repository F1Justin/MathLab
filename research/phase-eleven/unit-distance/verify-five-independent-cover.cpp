// Exhaust independent obstructions with a transposed last-site table.
// Site labels already lie in nonincreasing order of old contact degree.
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
#error "Certificate checks require active assertions"
#endif

using namespace std;
using Word = uint64_t;
constexpr int N = 2744;
constexpr int MaxModels = 1152;
constexpr int Lanes = MaxModels / 64;
constexpr int Parts = 8;
constexpr int TableSize = 1 << 16;
using Mask = array<Word, Lanes>;
using Sites = bitset<N>;
using Id = uint16_t;

struct Table {
    array<unsigned, TableSize + 1> offset{};
    vector<Id> data;
    array<Id, N> support{};
};

struct Search {
    int models, words;
    Mask full{};
    array<Mask, N> available{};
    array<Sites, N> excluded{};
    vector<vector<Id>> blockers;
    array<Table, Parts> table;
    array<int, 5> selected{};
    array<uint64_t, 6> visits{};
    uint64_t screened = 0, survivors = 0, gaps = 0;
    vector<array<int, 5>> examples;
    chrono::steady_clock::time_point start;

    void read(istream &in) {
        int count, edges;
        assert(in >> count >> models >> edges);
        assert(count == N && models >= 16 * Parts && models <= MaxModels && edges == 6888);
        words = (models + 63) / 64;
        vector<vector<Id>> raw(models);
        for (int i = 0; i < N; ++i) {
            string row;
            assert(in >> row && int(row.size()) == models);
            for (int m = 0; m < models; ++m) {
                assert(row[m] == '0' || row[m] == '1');
                if (row[m] == '0') raw[m].push_back(i);
            }
            excluded[i].set(i);
        }
        stable_sort(raw.begin(), raw.end(), [](const auto &a, const auto &b) {
            return a.size() < b.size();
        });
        blockers.swap(raw);
        for (int m = 0; m < models; ++m) full[m/64] |= Word(1) << (m%64);
        available.fill(full);
        for (int m = 0; m < models; ++m) {
            for (int i : blockers[m]) available[i][m/64] &= ~(Word(1) << (m%64));
        }
        for (int e = 0; e < edges; ++e) {
            int i, j;
            assert(in >> i >> j && 0 <= i && i < j && j < N && !excluded[i][j]);
            excluded[i].set(j);
            excluded[j].set(i);
        }
        string trailing;
        assert(!(in >> trailing));
    }

    void prepare() {
        // For each sixteen-model window, tabulate every subset a site blocks.
        for (int p = 0; p < Parts; ++p) {
            Table &t = table[p];
            for (int i = 0; i < N; ++i) {
                t.support[i] = Id(available[i][p / 4] >> (16 * (p % 4)));
            }
            for (int pass = 0; pass < 2; ++pass) {
                auto cursor = t.offset;
                for (int i = 0; i < N; ++i) {
                    unsigned block = Id(~t.support[i]);
                    for (unsigned s = block; ; s = (s - 1) & block) {
                        if (!pass) ++t.offset[s + 1];
                        else t.data[cursor[s]++] = Id(i);
                        if (!s) break;
                    }
                }
                if (!pass) {
                    partial_sum(t.offset.begin(), t.offset.end(), t.offset.begin());
                    t.data.resize(t.offset.back());
                } else {
                    for (int s = 0; s < TableSize; ++s) assert(cursor[s] == t.offset[s + 1]);
                }
            }
        }
    }

    bool no_witness(const Mask &r, int i, int j) const {
        for (int w = 0; w < words; ++w)
            if (r[w] & available[i][w] & available[j][w]) return false;
        return true;
    }

    void found() {
        auto example = selected;
        sort(example.begin(), example.end());
        Mask r = full;
        for (int i : example) {
            for (int w = 0; w < words; ++w) r[w] &= available[i][w];
            for (int j : example) if (i != j) assert(!excluded[i][j]);
        }
        assert(adjacent_find(example.begin(), example.end()) == example.end());
        for (Word w : r) assert(!w);
        ++gaps;
        if (examples.size() < 500) examples.push_back(example);
    }

    void last_two(const Mask &r, Sites eligible, int pivot) {
        int part = 0, best = -1;
        Id window = 0;
        for (int p = 0; p < Parts; ++p) {
            Id bits = Id(r[p / 4] >> (16 * (p % 4)));
            int score = __builtin_popcount(bits);
            if (score > best) {
                part = p;
                window = bits;
                best = score;
            }
        }
        const Table &t = table[part];
        for (int i : blockers[pivot]) {
            if (!eligible[i]) continue;
            eligible.reset(i);
            ++visits[4];
            int require = window & t.support[i];
            auto end = t.offset[require+1];
            for (auto pos = t.offset[require]; pos < end; ++pos) {
                ++screened;
                int j = t.data[pos];
                if (!eligible[j] || excluded[i][j]) continue;
                ++survivors;
                if (no_witness(r, i, j)) {
                    selected[3] = i;
                    selected[4] = j;
                    found();
                }
            }
        }
    }

    void visit(int depth, const Mask &r, Sites eligible) {
        ++visits[depth];
        int lane = 0;
        while (lane < words && !r[lane]) ++lane;
        assert(lane < words);  // A smaller obstruction would need separate handling.
        int pivot = 64 * lane + __builtin_ctzll(r[lane]);
        if (depth == 3) {
            last_two(r, eligible, pivot);
            return;
        }
        for (int i : blockers[pivot]) {
            if (!eligible[i]) continue;
            selected[depth] = i;
            eligible.reset(i);
            Mask next{};
            for (int w = 0; w < words; ++w) next[w] = r[w] & available[i][w];
            visit(depth + 1, next, eligible & ~excluded[i]);
            if (depth == 0 && visits[1] % 40 == 0)
                cerr << "branches " << visits[1] << " of " << blockers[pivot].size()
                     << " missing " << gaps << " elapsed_seconds "
                     << chrono::duration<double>(chrono::steady_clock::now()-start).count() << endl;
        }
    }

    void run() {
        start = chrono::steady_clock::now();
        prepare();
        visit(0, full, Sites().set());
        sort(examples.begin(), examples.end());
        assert(adjacent_find(examples.begin(), examples.end()) == examples.end());
        cout << "{\"sites\":" << N << ",\"models\":" << models << ",\"edges\":6888,\"depth_counts\":[";
        for (int d = 0; d < 5; ++d) cout << (d ? "," : "") << visits[d];
        cout << "],\"last_table_hits\":" << screened << ",\"last_exact_tests\":" << survivors
             << ",\"missing_count\":" << gaps << ",\"first_missing\":[";
        bool first = true;
        for (const auto &g : examples) {
            if (!first) cout << ',';
            first = false;
            cout << '[' << g[0] << ',' << g[1] << ',' << g[2] << ',' << g[3] << ',' << g[4] << ']';
        }
        cout << "]}" << endl;
    }
};

static Search searcher;
int main(int argc, char **argv) {
    assert(argc == 2);
    ifstream input(argv[1]);
    assert(input);
    searcher.read(input);
    searcher.run();
}
