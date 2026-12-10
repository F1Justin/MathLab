#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using I64 = std::int64_t;
constexpr I64 SCALE = 1'000'000;
constexpr int GROUPS = 6;
constexpr int MASKS = 1 << GROUPS;
using Cells = std::array<std::array<I64, MASKS>, MASKS>;

struct Fraction { I64 numerator, denominator; };

bool less(Fraction left, Fraction right) {
    return left.numerator * right.denominator < right.numerator * left.denominator;
}

struct Interval {
    Fraction lower, upper;

    bool require(I64 short_mass, I64 long_mass, I64 reserve) {
        const I64 slope = short_mass - long_mass;
        if (slope == 0) return long_mass >= reserve;
        if (slope > 0) {
            const Fraction edge{reserve - long_mass, slope};
            if (less(lower, edge)) lower = edge;
        } else {
            const Fraction edge{long_mass - reserve, -slope};
            if (less(edge, upper)) upper = edge;
        }
        return !less(upper, lower);
    }
};

constexpr std::array<Fraction, 6> prime{
    {{3, 14}, {10, 77}, {4, 39}, {4, 51}, {18, 247}, {11, 184}}};
struct Geometry {
    bool split;
    I64 reserve;
    Interval p;
    int long_cells;
};

constexpr Geometry BOTH{false, 261'175, {{1, 3}, {10, 27}}, 4};
constexpr Geometry SPLIT{true, 290'832, {{11, 27}, {4, 9}}, 3};

std::array<Fraction, GROUPS> shape_weights(bool has_deep) {
    auto result = prime;
    if (has_deep) result.back() = {1, 14};
    return result;
}

I64 scale_up(Fraction x, I64 multiplicity = 1) {
    return (SCALE * multiplicity * x.numerator + x.denominator - 1) / x.denominator;
}

Cells make_cells(const std::array<Fraction, GROUPS>& weights, int prime_count) {
    Cells result{};
    for (int ordinary = 0; ordinary < MASKS; ++ordinary) {
        for (int marked = 0; marked < MASKS; ++marked) {
            I64 complement = SCALE;
            I64 additive = 0;
            for (int i = 0; i < GROUPS; ++i) {
                const auto [a, d] = weights[i];
                const I64 multiplicity = ((ordinary >> i) & 1) + ((marked >> i) & 1);
                if (i < prime_count) {
                    complement = complement * (d - multiplicity * a) / d;
                } else {
                    additive += scale_up(weights[i], multiplicity);
                }
            }
            result[ordinary][marked] = SCALE - complement + additive;
        }
    }
    return result;
}

struct Marker { int bit; I64 upper; };

class Scan {
    Geometry geometry_;
    std::array<Fraction, GROUPS> weights_;
    Cells cells_;
    int promoted_group_;
    int promoted_cell_ = -1;
    I64 promoted_weight_ = 0;
    std::vector<Marker> markers_;
    std::vector<I64> remaining_;
    std::array<int, 4> ordinary_{};
    std::array<int, 8> marked_{};
    I64 ordinary_count_ = 0;
    I64 examined_ = 0;

    bool averages(Interval& p, const std::array<I64, 4>& s,
                  const std::array<I64, 4>& l, I64 remaining) const {
        const I64 sum_s = s[0] + s[1] + s[2];
        const I64 sum_l = l[0] + l[1] + l[2];
        const I64 r = geometry_.reserve;
        if (!geometry_.split) {
            return p.require(sum_s + s[3], sum_l + l[3] + remaining, 4 * r);
        }

        // For the split case, choose extra probabilities 16/33 and 5/12.
        // The largest loss from an unplaced marker is then respectively
        // p * 16/33 and (1-p)/3 across the whole interval in p.
        return p.require(17 * sum_s + 48 * (s[3] + remaining),
                         33 * sum_l, 99 * r)
            && p.require(7 * sum_s + 15 * s[3],
                         12 * (sum_l + remaining), 36 * r);
    }

    void assign_markers(std::size_t depth, Interval p) {
        ++examined_;
        const I64 remaining = remaining_[depth];
        std::array<I64, 4> s{}, l{};
        for (int digit = 0; digit < 4; ++digit) {
            s[digit] = cells_[ordinary_[digit]][marked_[digit]];
            l[digit] = cells_[ordinary_[digit]][marked_[4 + digit]];
            if (promoted_cell_ == digit) s[digit] += promoted_weight_;
            if (promoted_cell_ == 4 + digit) l[digit] += promoted_weight_;
        }

        if (!averages(p, s, l, remaining)) return;
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < geometry_.long_cells; ++j) {
                if (i != j && !p.require(s[i], l[j] + remaining, geometry_.reserve)) return;
            }
        }

        if (depth == markers_.size()) {
            std::cout << "ordinary";
            for (auto mask : ordinary_) std::cout << ' ' << mask;
            std::cout << "\nmarked";
            for (auto mask : marked_) std::cout << ' ' << mask;
            std::cout << "\npromoted " << promoted_cell_
                      << ", interval " << p.lower.numerator << '/' << p.lower.denominator
                      << " to " << p.upper.numerator << '/' << p.upper.denominator << std::endl;
            throw std::runtime_error("a root profile remained feasible");
        }

        const int bit = markers_[depth].bit;
        for (int cell = 0; cell < 8; ++cell) {
            if (cell >= 4 && cell - 4 >= geometry_.long_cells) continue;
            if (bit) marked_[cell] |= bit;
            else promoted_cell_ = cell;
            assign_markers(depth + 1, p);
            if (bit) marked_[cell] ^= bit;
            else promoted_cell_ = -1;
        }
    }

    void assign_ordinary(int group, int used_symmetric) {
        if (group == GROUPS) {
            ++ordinary_count_;
            assign_markers(0, geometry_.p);
            return;
        }
        if (group == promoted_group_) {
            assign_ordinary(group + 1, used_symmetric);
            return;
        }
        const int bit = 1 << group;
        for (int digit = 0; digit < 4; ++digit) {
            if (digit > used_symmetric && digit < geometry_.long_cells) continue;
            const bool new_symmetric = (digit == used_symmetric &&
                                        digit < geometry_.long_cells);
            ordinary_[digit] |= bit;
            assign_ordinary(group + 1, used_symmetric + new_symmetric);
            ordinary_[digit] ^= bit;
        }
    }

public:
    Scan(Geometry geometry, bool has_deep)
        : geometry_(geometry), weights_(shape_weights(has_deep)),
          cells_(make_cells(weights_, has_deep ? GROUPS - 1 : GROUPS)),
          promoted_group_(has_deep ? GROUPS - 1 : -1) {
        for (int i = 0; i < GROUPS; ++i) markers_.push_back({1 << i, scale_up(weights_[i])});
        if (promoted_group_ >= 0) {
            promoted_weight_ = scale_up(weights_[promoted_group_]);
            markers_.push_back({0, promoted_weight_});
        }
        std::sort(markers_.begin(), markers_.end(),
                  [](const Marker& a, const Marker& b) { return a.upper > b.upper; });
        remaining_.resize(markers_.size() + 1);
        for (std::size_t i = markers_.size(); i > 0; --i) {
            remaining_[i - 1] = remaining_[i] + markers_[i - 1].upper;
        }
    }

    void verify() {
        assign_ordinary(0, 0);
        std::cout << ordinary_count_ << " ordinary placements, " << examined_
                  << " marker search nodes, no feasible profile\n";
    }
};

void run(Geometry geometry, bool has_deep) {
    std::cout << (geometry.split ? "split branches, " : "four unrestricted digits, ")
              << (has_deep ? "five primes and one deeper group: " : "six primes: ")
              << std::flush;
    Scan(geometry, has_deep).verify();
}
} // namespace

int main() {
    for (auto geometry : {SPLIT, BOTH}) {
        run(geometry, false);
        run(geometry, true);
    }
}
