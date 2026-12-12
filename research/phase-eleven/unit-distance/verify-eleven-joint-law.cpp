// Integer check for all 2744 single-point extensions and the unextended seed.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

#ifdef NDEBUG
#error This verifier requires assertions.
#endif

namespace {
constexpr int n = 1693, m = 10182, num3 = 454, observations = 691, bank_size = 984;
constexpr int places = 2744;
using Word = std::array<int, n>;
using Integer = std::int64_t;
using Wide = __int128_t;
using Pair = std::pair<int,int>;

std::vector<int> neighbours[n];
std::vector<Pair> incident[n];
Pair observed[observations];
Word original[bank_size];
std::vector<Word> models;
std::vector<int> equal_rows[observations];
std::vector<int> contact[places+1];

void read_data() {
    auto vertex = [] {
        int v = -1;
        std::cin >> v;
        assert(std::cin && 0 <= v && v < n);
        return v;
    };
    for (int e = 0; e < m; ++e) {
        int u = vertex(), v = vertex();
        neighbours[u].push_back(v);
        neighbours[v].push_back(u);
    }
    for (int e = 0; e < observations; ++e) {
        int u = vertex(), v = vertex();
        observed[e] = {u, v};
        int sign = e < num3 ? 1 : -1;
        incident[u].emplace_back(v, sign);
        incident[v].emplace_back(u, sign);
    }
    for (auto &w : original) {
        std::string row;
        std::cin >> row;
        assert(row.size() == n);
        for (int i = 0; i < n; ++i) {
            w[i] = row[i]-'0';
            assert(0 <= w[i] && w[i] < 5);
        }
    }
    for (int i = 1; i <= places; ++i) {
        int size = 0;
        std::cin >> size;
        assert(5 <= size && size <= n);
        while (size--) contact[i].push_back(vertex());
    }
    std::string extra;
    assert(!(std::cin >> extra));
}

void improve(Word &w, bool reverse) {
    auto position = [reverse](int i) { return reverse ? n-1-i : i; };
    for (int step = 0; step < 3; ++step) {
        int changes = 0;
        for (int i = 0; i < n; ++i) {
            int v = position(i);
            if (incident[v].empty()) continue;
            int mask = 31, gain[5] = {};
            for (int u : neighbours[v]) mask &= ~(1 << w[u]);
            for (auto [p, sign] : incident[v]) gain[w[p]] += sign;
            int best = w[v];
            for (int c = 0; c < 5; ++c)
                if ((mask >> c & 1) && gain[c] > gain[best]) best = c;
            if (best != w[v]) {
                w[v] = best;
                ++changes;
            }
        }
        for (int i = 0; i < 5; ++i) for (int j = i+1; j < 5; ++j) {
            int a = reverse ? 4-i : i, b = reverse ? 4-j : j;
            Word label{};
            for (int x = 0; x < n; ++x) {
                int v = position(x);
                if (label[v] || (w[v] != a && w[v] != b)) continue;
                label[v] = x+1;
                std::vector<int> component{v};
                for (std::size_t q = 0; q < component.size(); ++q) {
                    for (int u : neighbours[component[q]]) {
                        if (!label[u] && (w[u] == a || w[u] == b)) {
                            label[u] = x+1;
                            component.push_back(u);
                        }
                    }
                }
                int delta = 0;
                for (int u : component)
                    for (auto [p, sign] : incident[u])
                        if (label[p] != x+1)
                            delta += sign*((w[p] == a+b-w[u]) - (w[p] == w[u]));
                if (delta > 0) {
                    for (int u : component) w[u] = a+b-w[u];
                    ++changes;
                }
            }
        }
        if (!changes) break;
    }
}

void extend_bank(bool reverse) {
    for (Word w : original) {
        improve(w, reverse);
        for (int i = 0; i < n; ++i) {
            assert(0 <= w[i] && w[i] < 5);
            for (int j : neighbours[i]) assert(w[i] != w[j]);
        }
        int index = static_cast<int>(models.size());
        models.push_back(w);
        for (int j = 0; j < observations; ++j) {
            auto [a, b] = observed[j];
            if (w[a] == w[b]) equal_rows[j].push_back(index);
        }
    }
}

bool available(const Word &w, int place) {
    int mask = 31;
    for (int v : contact[place]) mask &= ~(1 << w[v]);
    return mask != 0;
}

// Acceptance does not rely on the row adjustment or its cached counts.
void verify(const std::vector<Integer> &weights, int place) {
    assert(weights.size() == models.size());
    Wide total = 0;
    Wide sums[observations] = {};
    for (std::size_t i = 0; i < weights.size(); ++i) {
        assert(weights[i] >= 0);
        if (!weights[i]) continue;
        const auto &w = models[i];
        assert(available(w, place));
        total += weights[i];
        for (int j = 0; j < observations; ++j) {
            auto [a,b] = observed[j];
            if (w[a] == w[b]) sums[j] += weights[i];
        }
    }
    assert(total > 0);
    for (int j = 0; j < num3; ++j) assert(10*sums[j] >= 3*total);
    for (int j = num3; j < observations; ++j) assert(100*sums[j] <= 23*total);
}

int balance(int place, int limit) {
    std::vector<Integer> w(models.size());
    Integer total = 0;
    for (std::size_t i = 0; i < models.size(); ++i)
        if (available(models[i], place)) total += (w[i] = 1000000);
    if (total == 0) return -1;
    for (int iter = 0; iter < limit; ++iter) {
        int changes = 0;
        for (int j = 0; j < observations; ++j) {
            Integer hit = 0;
            for (int i : equal_rows[j]) hit += w[i];
            bool lower = j < num3;
            if (lower ? 10*hit >= 3*total : 100*hit <= 23*total) continue;
            int aim = lower ? 151 : 114;
            Integer num = aim*(total-hit), den = (500-aim)*hit;
            if (num == 0 || den == 0) return -1;
            for (int i : equal_rows[j]) if (w[i] > 0) {
                Wide next = Wide(w[i])*num/den;
                assert(next >= 0 && next <= 1000000000000LL);
                total += Integer(next)-w[i];
                w[i] = Integer(next);
            }
            if (total > 1000000000000LL || total < 10000000) {
                if (total <= 0) return -1;
                Integer sum = 0;
                for (auto &x : w) {
                    x = Integer(Wide(x)*10000000000LL/total);
                    sum += x;
                }
                if (sum == 0) return -1;
                total = sum;
            }
            ++changes;
        }
        if (!changes) {
            verify(w, place);
            return iter;
        }
    }
    return -1;
}
} // namespace

int main() {
    read_data();
    std::vector<int> todo;
    for (int i = 0; i <= places; ++i) todo.push_back(i);
    for (int stage = 0; stage < 2; ++stage) {
        extend_bank(stage != 0);
        std::vector<int> remaining;
        int maximum = 0;
        for (int place : todo) {
            int steps = balance(place, stage ? 75 : 20);
            if (steps < 0) remaining.push_back(place);
            else maximum = std::max(maximum, steps);
        }
        std::cout << "models " << models.size() << " verified " << todo.size()-remaining.size()
                  << " remaining " << remaining.size() << " max sweeps " << maximum << '\n';
        todo.swap(remaining);
        if (todo.empty()) break;
    }
    assert(todo.empty());
}
