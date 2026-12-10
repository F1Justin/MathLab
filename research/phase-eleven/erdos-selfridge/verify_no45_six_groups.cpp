#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
using I64 = std::int64_t;
using U64 = std::uint64_t;
using U128 = unsigned __int128;
constexpr I64 scale = 1'000'000;
constexpr I64 reserve = 261'000;
constexpr int groups = 5;

struct Weight {
    I64 numerator;
    I64 denominator;
};

constexpr std::array<Weight, 5> prime{
    {{3, 14}, {10, 77}, {4, 39}, {4, 51}, {18, 247}}};
constexpr std::array<Weight, 4> composite{
    {{3, 98}, {15, 539}, {2, 91}, {2, 119}}};
constexpr std::array<Weight, 4> deep{
    {{1, 14}, {10, 231}, {4, 117}, {4, 153}}};

using Cells = std::array<std::array<I64, 1 << groups>, 1 << groups>;
using Ordinary = std::array<int, 4>;
using Marked = std::array<int, 8>;

struct Fraction {
    I64 numerator;
    I64 denominator;
};

bool less(Fraction left, Fraction right) {
    return left.numerator * right.denominator
         < right.numerator * left.denominator;
}

struct Interval {
    Fraction lower{1, 3};
    Fraction upper{10, 27};

    bool require_at_least_reserve(I64 short_mass, I64 long_mass) {
        const I64 slope = short_mass - long_mass;
        if (slope == 0) {
            return long_mass >= reserve;
        }
        if (slope > 0) {
            const Fraction edge{reserve - long_mass, slope};
            if (less(lower, edge)) {
                lower = edge;
            }
        } else {
            const Fraction edge{long_mass - reserve, -slope};
            if (less(edge, upper)) {
                upper = edge;
            }
        }
        return !less(upper, lower);
    }
};

U128 power(U128 base, int exponent) {
    U128 out = 1;
    for (int i = 0; i < exponent; ++i) {
        out *= base;
    }
    return out;
}

struct Weights {
    I64 denominator = 1;
    std::array<I64, groups> numerator{};
};

Weights scaled_weights(const std::array<Weight, groups>& source) {
    Weights out;
    for (const auto& w : source) {
        out.denominator = std::lcm(out.denominator, w.denominator);
    }
    if (out.denominator > 2'000'000) {
        throw std::runtime_error("common denominator exceeds arithmetic budget");
    }
    for (int i = 0; i < groups; ++i) {
        out.numerator[i] = source[i].numerator
                          * (out.denominator / source[i].denominator);
    }
    return out;
}

Cells cell_bounds(const Weights& w, int prime_count) {
    Cells cells{};
    const U128 product_scale = power(w.denominator, prime_count);
    const U128 additive_scale = product_scale / w.denominator;
    for (int ordinary = 0; ordinary < 1 << groups; ++ordinary) {
        for (int marked = 0; marked < 1 << groups; ++marked) {
            U128 complement = 1;
            I64 additive = 0;
            for (int i = 0; i < groups; ++i) {
                const int multiplicity = ((ordinary >> i) & 1) + ((marked >> i) & 1);
                const I64 value = multiplicity * w.numerator[i];
                if (i < prime_count) {
                    if (value > w.denominator) {
                        throw std::runtime_error("invalid complement probability");
                    }
                    complement *= w.denominator - value;
                } else {
                    additive += value;
                }
            }
            const U128 numerator = product_scale - complement
                                 + additive_scale * additive;
            if (numerator > 2 * product_scale) {
                throw std::runtime_error("cell numerator exceeds arithmetic budget");
            }
            cells[ordinary][marked] = static_cast<I64>(
                (numerator * scale + product_scale - 1) / product_scale);
        }
    }
    return cells;
}

std::vector<Ordinary> ordinary_positions(int roots) {
    std::vector<Ordinary> result;
    for (int code = 0; code < static_cast<int>(power(roots, groups - 1)); ++code) {
        Ordinary masks{};
        int remaining = code;
        masks[0] = 1;  // The 35 label avoids the 5 and 15 digits.
        for (int i = 1; i < groups; ++i) {
            masks[remaining % roots] |= 1 << i;
            remaining /= roots;
        }
        result.push_back(masks);
    }
    return result;
}

std::vector<Marked> marked_positions(int roots) {
    std::vector<Marked> result;
    const int choices = 2 * roots;
    for (int code = 0; code < static_cast<int>(power(choices, groups - 1)); ++code) {
        Marked masks{};
        int remaining = code;
        for (int i = 1; i < groups; ++i) {
            const int location = remaining % choices;
            masks[4 * (location / roots) + location % roots] |= 1 << i;
            remaining /= choices;
        }
        // The 105 label is in a live ternary branch and avoids the 15 digit.
        for (int branch = 0; branch < 2; ++branch) {
            for (int digit = 0; digit < 3; ++digit) {
                Marked completed = masks;
                completed[4 * branch + digit] |= 1;
                result.push_back(completed);
            }
        }
    }
    return result;
}

struct Scan {
    U64 examined = 0;
    U64 survives_standard = 0;
    bool feasible = false;
};

Scan scan(const Cells& cells, int roots) {
    const auto ordinary = ordinary_positions(roots);
    const auto marked = marked_positions(roots);
    Scan out;
    for (const auto& b : ordinary) {
        for (const auto& c : marked) {
            ++out.examined;
            std::array<I64, 4> s{}, l{};
            for (int digit = 0; digit < roots; ++digit) {
                s[digit] = cells[b[digit]][c[digit]];
                l[digit] = cells[b[digit]][c[4 + digit]];
            }

            Interval standard;
            bool feasible = true;
            for (int short_digit = 0; short_digit < 3 && feasible; ++short_digit) {
                for (int long_digit = 0; long_digit < 3 && feasible; ++long_digit) {
                    if (short_digit != long_digit) {
                        feasible = standard.require_at_least_reserve(
                            s[short_digit], l[long_digit]);
                    }
                }
            }
            if (!feasible) {
                continue;
            }
            ++out.survives_standard;
            if (roots == 3) {
                out.feasible = true;
                return out;
            }

            // Treat the case where the 15 digit is compatible with either
            // the short branch or the long branch. If compatible with both,
            // the allowable matchings include either of these two sets.
            Interval short_compatible = standard;
            Interval long_compatible = standard;
            bool short_possible = true;
            bool long_possible = true;
            for (int digit = 0; digit < 3; ++digit) {
                if (short_possible) {
                    short_possible = short_compatible.require_at_least_reserve(
                        s[3], l[digit]);
                }
                if (long_possible) {
                    long_possible = long_compatible.require_at_least_reserve(
                        s[digit], l[3]);
                }
            }
            if (short_possible || long_possible) {
                out.feasible = true;
                return out;
            }
        }
    }
    return out;
}

std::array<Weight, groups> select_weights(int p, int c, int d) {
    std::array<Weight, groups> out{};
    int index = 0;
    for (int i = 0; i < p; ++i) out[index++] = prime[i];
    for (int i = 0; i < c; ++i) out[index++] = composite[i];
    for (int i = 0; i < d; ++i) out[index++] = deep[i];
    return out;
}

}  // namespace

int main() {
    for (int p = 1; p <= groups; ++p) {
        for (int c = 0; c <= groups - p; ++c) {
            const int d = groups - p - c;
            const Weights weights = scaled_weights(select_weights(p, c, d));
            const I64 total = std::accumulate(
                weights.numerator.begin(), weights.numerator.end(), I64{0});
            if (5'000 * total < 9 * 261 * weights.denominator) {
                continue;
            }
            const Cells cells = cell_bounds(weights, p);
            const Scan standard = scan(cells, 3);
            std::cout << "P=" << p << ", C=" << c << ", D=" << d << ": ";
            if (!standard.feasible) {
                std::cout << "standard roots exclude all " << standard.examined
                          << " position profiles\n";
                continue;
            }

            const Scan extended = scan(cells, 4);
            if (extended.feasible) {
                throw std::runtime_error("an extended-root profile remained feasible");
            }
            std::cout << "conditional 15 slot excludes all " << extended.examined
                      << " position profiles, " << extended.survives_standard
                      << " needed the extra slot\n";
        }
    }
}
