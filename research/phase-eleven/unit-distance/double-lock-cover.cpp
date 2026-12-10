// Exhaust all two-isolated-site obstructions for all old terminal inequalities.

#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <vector>

constexpr int MAX_WORDS = 24;
using Bits = std::array<std::uint64_t, MAX_WORDS>;

int bit_count(std::uint64_t word) {
    return __builtin_popcountll(word);
}

int population(const Bits& bits, int words) {
    int count = 0;
    for (int k = 0; k < words; ++k) count += bit_count(bits[k]);
    return count;
}

int first_bit(const Bits& bits, int words) {
    for (int k = 0; k < words; ++k) {
        if (bits[k] != 0) return 64*k + __builtin_ctzll(bits[k]);
    }
    return -1;
}

void set_bit(Bits& row, int i) {
    row[i/64] |= std::uint64_t{1} << (i % 64);
}

bool has_bit(const Bits& row, int i) {
    return (row[i/64] >> (i % 64)) & 1;
}

bool covers(const Bits& cover, const Bits& needed, int words) {
    for (int k = 0; k < words; ++k) {
        if (needed[k] & ~cover[k]) return false;
    }
    return true;
}

struct Site {
    Bits blocked{};
    std::vector<std::uint64_t> forbidden;
};

struct Projection {
    int word;
    int shift;
    int width;
    std::vector<unsigned char> covering;

    int mask(const Bits& a) const {
        return (a[word] >> shift) & ((1 << width)-1);
    }

    Projection(int offset, int width, const std::vector<Site>& sites)
        : word(offset/64), shift(offset%64), width(width), covering(1 << width) {
        assert(shift+width <= 64);
        std::set<int> patterns;
        for (const Site& site : sites) patterns.insert(mask(site.blocked));
        for (auto a = patterns.begin(); a != patterns.end(); ++a) {
            for (auto b = a; b != patterns.end(); ++b) covering[*a | *b] = 1;
        }
        for (int half = 1; half < (1 << width); half *= 2) {
            for (int start = 0; start < (1 << width); start += 2*half) {
                for (int k = start; k < start+half; ++k) {
                    covering[k] |= covering[k+half];
                }
            }
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 4) {
        std::cerr << "Usage: double-lock-cover GEOMETRY REPORT CANDIDATE_LIMIT\n";
        return 2;
    }
    std::ifstream input(argv[1]);
    const int limit = std::stoi(argv[3]);
    assert(input && limit >= 0);
    auto started = std::chrono::steady_clock::now();
    int vertices, count, sites_count;
    input >> vertices >> count >> sites_count;
    assert(vertices > 0 && count > 0 && sites_count > 1 && count <= 64*MAX_WORDS);
    int words = (count+63)/64;
    int site_words = (sites_count+63)/64;
    std::vector<std::string> colours(count);
    for (auto& row : colours) {
        input >> row;
        assert(static_cast<int>(row.size()) == vertices);
        assert(row.find_first_not_of("01234") == std::string::npos);
    }
    auto sites = std::vector<Site>(sites_count);
    std::vector<int> blocker_count(count, 0);
    for (int x = 0; x < sites_count; ++x) {
        int degree;
        input >> degree;
        assert(degree > 0);
        std::vector<int> contacts(degree);
        for (int& i : contacts) {
            input >> i;
            assert(0 <= i && i < vertices);
        }
        for (int k = 0; k < count; ++k) {
            unsigned used = 0;
            for (int i : contacts) used |= 1u << (colours[k][i]-'0');
            if (used == 31) {
                set_bit(sites[x].blocked, k);
                ++blocker_count[k];
            }
        }
        int forbidden_count;
        input >> forbidden_count;
        sites[x].forbidden.assign(site_words, 0);
        for (int j = 0; j < forbidden_count; ++j) {
            int y;
            input >> y;
            assert(0 <= y && y < sites_count);
            sites[x].forbidden[y/64] |= std::uint64_t{1} << (y % 64);
        }
        assert((sites[x].forbidden[x/64] >> (x % 64)) & 1);
    }
    assert(input);
    std::string extra;
    assert(!(input >> extra));

    std::vector<int> order(count);
    std::iota(order.begin(), order.end(), 0);
    std::stable_sort(order.begin(), order.end(), [&](int a, int b) {
        return blocker_count[a] < blocker_count[b];
    });
    std::vector<std::vector<int>> columns(count);
    std::vector<std::array<Bits, 4>> terminal_masks(vertices);
    Bits full{};
    for (int k = 0; k < count; ++k) {
        set_bit(full, k);
        auto& row = colours[order[k]];
        for (int i = 0; i < vertices; ++i) {
            int c = row[i]-'0';
            if (c < 4) set_bit(terminal_masks[i][c], k);
        }
    }
    int largest_blocked = 0;
    for (int i = 0; i < sites_count; ++i) {
        Bits blocked{};
        for (int k = 0; k < count; ++k) {
            if (has_bit(sites[i].blocked, order[k])) {
                set_bit(blocked, k);
                columns[k].push_back(i);
            }
        }
        largest_blocked = std::max(largest_blocked, population(blocked, words));
        sites[i].blocked = blocked;
    }
    int pair_ceiling = largest_blocked;
    for (int i = 0; i < sites_count; ++i) {
        for (int j = i+1; j < sites_count; ++j) {
            int bits = 0;
            for (int k = 0; k < words; ++k) {
                bits += bit_count(sites[i].blocked[k] | sites[j].blocked[k]);
            }
            pair_ceiling = std::max(pair_ceiling, bits);
        }
    }
    std::vector<Projection> projections;
    for (int offset : {0, 20, 40, 64, 84, 104, 128}) {
        if (offset+20 <= count) projections.emplace_back(offset, 20, sites);
    }
    std::vector<int> all_sites(sites_count);
    std::iota(all_sites.begin(), all_sites.end(), 0);
    std::cout << vertices << " old vertices, " << count << " verified colour rows, "
              << sites_count << " sites, exclusion ceiling " << pair_ceiling
              << ", " << projections.size() << " projection tables.\n" << std::flush;

    long long size_passed = 0;
    long long exact_probes = 0;
    long long gaps = 0;
    std::set<std::array<long long, 7>> kept;
    for (int u = 0; u < vertices; ++u) {
        const auto& a = terminal_masks[u];
        for (int v = u+1; v < vertices; ++v) {
            const auto& b = terminal_masks[v];
            Bits required{};
            int size = 0;
            for (int k = 0; k < words; ++k) {
                for (int c = 0; c < 4; ++c) required[k] |= a[c][k] ^ b[c][k];
                size += bit_count(required[k]);
            }
            if (size > pair_ceiling) continue;
            assert(size > 0);
            ++size_passed;
            if (std::any_of(projections.begin(), projections.end(), [&](const Projection& p) {
                return !p.covering[p.mask(required)];
            })) continue;
            ++exact_probes;
            int anchor = first_bit(required, words);
            assert(anchor >= 0 && has_bit(full, anchor));
            for (int x : columns[anchor]) {
                Bits remaining{};
                for (int k = 0; k < words; ++k) remaining[k] = required[k] & ~sites[x].blocked[k];
                if (population(remaining, words) > largest_blocked) continue;
                int second = first_bit(remaining, words);
                const auto& eligible = second < 0 ? all_sites : columns[second];
                for (int y : eligible) {
                    if (y <= x && has_bit(sites[y].blocked, anchor)) continue;
                    if (!covers(sites[y].blocked, remaining, words)) continue;
                    if ((sites[x].forbidden[y/64] >> (y % 64)) & 1) continue;
                    ++gaps;
                    if (limit == 0) continue;
                    int impossible = 0;
                    for (int k = 0; k < words; ++k) {
                        impossible += bit_count(sites[x].blocked[k] | sites[y].blocked[k]);
                    }
                    assert(impossible < count);
                    std::array<long long, 7> item{size, count-impossible, -gaps,
                                                  u, v, std::min(x,y), std::max(x,y)};
                    kept.insert(item);
                    if (static_cast<int>(kept.size()) > limit) kept.erase(kept.begin());
                }
            }
        }
    }
    std::ofstream result(argv[2]);
    assert(result);
    result << vertices << ' ' << count << ' ' << sites_count << ' '
           << size_passed << ' ' << exact_probes << ' ' << gaps << '\n';
    for (auto it = kept.rbegin(); it != kept.rend(); ++it) {
        result << (*it)[3] << ' ' << (*it)[4] << ' ' << (*it)[5] << ' ' << (*it)[6] << '\n';
    }
    auto seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
    std::cout << "Survived size " << size_passed << ", exact probes " << exact_probes
              << ", geometric gaps " << gaps << ", elapsed " << seconds << " s.\n";
}
