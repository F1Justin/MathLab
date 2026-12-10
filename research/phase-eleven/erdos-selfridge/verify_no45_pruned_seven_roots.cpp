#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using I64 = std::int64_t;
using I128 = __int128;
constexpr I64 SCALE = 100'000'000;
constexpr int GROUPS = 7;
constexpr int MASKS = 1 << GROUPS;
constexpr int PROFILES = 6 * 6 * 6 * 6 * 6 * 6 * 6;

struct Q { I64 num, den; };

struct Geometry {
    Q low, high;
    I64 reserve;
};

bool less(Q left, Q right) {
    return static_cast<I128>(left.num) * right.den < static_cast<I128>(right.num) * left.den;
}

struct Line { I64 start, end; };

struct Interval {
    Q lower{0, 1}, upper{1, 1};

    bool require(Line line, I64 reserve) {
        const I64 change = line.end - line.start;
        if (change == 0) return line.start >= reserve;
        if (change > 0) {
            const Q edge{reserve - line.start, change};
            if (less(lower, edge)) lower = edge;
        } else {
            const Q edge{line.start - reserve, -change};
            if (less(edge, upper)) upper = edge;
        }
        return !less(upper, lower);
    }
};

I64 mixture(I64 short_mass, I64 long_mass, Q short_probability) {
    const auto [p, q] = short_probability;
    return (p * short_mass + (q-p) * long_mass + q-1) / q;
}

// Counts (short,long) are ordered 00,10,01,20,11,02.
constexpr int index_for_counts[3][3] = {{0, 2, 5}, {1, 4, -1}, {3, -1, -1}};
constexpr int short_count[6] = {0, 1, 0, 2, 1, 0};
constexpr int long_count[6] = {0, 0, 1, 0, 1, 2};

struct Shape {
    int prime, comp, deep;
    std::array<I64, GROUPS> weight{};
    std::array<std::array<Line, 6>, GROUPS> stage{};

    explicit Shape(std::istream& in) {
        in >> prime >> comp >> deep;
        if (!in || prime < 0 || comp < 0 || deep < 0 || prime+comp+deep != GROUPS) {
            throw std::runtime_error("invalid group counts");
        }
        for (auto& w : weight) in >> w;
        for (int i = 0; i < prime; ++i) for (auto& v : stage[i]) in >> v.start;
        for (int i = 0; i < prime; ++i) for (auto& v : stage[i]) in >> v.end;
        if (!in) throw std::runtime_error("truncated stage table");
    }
};

enum class Deep { absent, ordinary_single, marked_double };
struct Mark { int mask; I64 weight; };
using Cells = std::array<std::array<I64, MASKS>, MASKS>;

class Scan {
    const Geometry geometry_;
    const Shape& shape_;
    Deep mode_;
    int selected_;
    std::vector<Mark> marks_;
    std::vector<I64> remaining_;
    std::array<int, 4> ordinary_{};
    std::array<int, 7> marked_{};
    int double_cell_ = -1;
    Cells raw_{};
    std::vector<Line> absorbed_;
    I64 ordinary_count_ = 0;
    I64 visits_ = 0;

    Line mix(I64 short_mass, I64 long_mass) const {
        return {mixture(short_mass, long_mass, geometry_.low),
                mixture(short_mass, long_mass, geometry_.high)};
    }

    // Twice the short-cell saving, in SCALE units. The pruning rule can
    // forbid one additional child because the pure modulus 9 removed a child.
    I64 short_saving_numerator() const {
        if (double_cell_ < 0 || double_cell_ >= 4) return 0;
        I64 affected = 0;
        for (int i = selected_+1; i < GROUPS; ++i) {
            const int ordinary = (ordinary_[double_cell_] >> i) & 1;
            const int marked = (marked_[double_cell_] >> i) & 1;
            affected += (ordinary+marked)*shape_.weight[i];
        }
        return std::max(I64{0}, shape_.weight[selected_]-affected);
    }

    void initialise_caps() {
        for (int b = 0; b < MASKS; ++b) {
            for (int c = 0; c < MASKS; ++c) {
                I64 complement = SCALE, extra = 0;
                for (int i = 0; i < GROUPS; ++i) {
                    const int count = ((b >> i) & 1) + ((c >> i) & 1);
                    const I64 mass = count * shape_.weight[i];
                    if (i < shape_.prime) complement = complement * (SCALE - mass) / SCALE;
                    else extra += mass;
                }
                raw_[b][c] = SCALE - complement + extra;
            }
        }
        absorbed_.resize(PROFILES);
        for (int code = 0; code < PROFILES; ++code) {
            int remaining = code;
            Line result{};
            for (int i = 0; i < GROUPS; ++i) {
                const int type = remaining % 6;
                remaining /= 6;
                const Line term = i < shape_.prime ? shape_.stage[i][type]
                    : mix(short_count[type] * shape_.weight[i], long_count[type] * shape_.weight[i]);
                result.start += term.start;
                result.end += term.end;
            }
            absorbed_[code] = result;
        }
    }

    int profile(int s, int l) const {
        const int short_b = ordinary_[s], long_b = ordinary_[l];
        const int short_c = marked_[s], long_c = marked_[4+l];
        int code = 0, place = 1;
        for (int i = 0; i < GROUPS; ++i) {
            int u = ((short_b >> i) & 1) + ((short_c >> i) & 1);
            int v = ((long_b >> i) & 1) + ((long_c >> i) & 1);
            if (i == selected_) {
                u += 2 * (double_cell_ == s);
                v += 2 * (double_cell_ == 4+l);
            }
            const int digit = index_for_counts[u][v];
            if (digit < 0) throw std::runtime_error("too many active labels in a group");
            code += digit * place;
            place *= 6;
        }
        return code;
    }

    bool assign_marks(std::size_t depth, Interval interval) {
        ++visits_;
        const I64 pending = remaining_[depth];
        std::array<I64, 4> s{};
        std::array<I64, 3> l{};
        const I64 extra = mode_ == Deep::marked_double ? 2 * shape_.weight[selected_] : 0;
        for (int i = 0; i < 4; ++i) {
            s[i] = raw_[ordinary_[i]][marked_[i]] + (double_cell_ == i ? extra : 0);
        }
        for (int i = 0; i < 3; ++i) {
            l[i] = raw_[ordinary_[i]][marked_[4+i]] + (double_cell_ == 4+i ? extra : 0);
        }
        const I64 sum_s = s[0]+s[1]+s[2], sum_l = l[0]+l[1]+l[2];
        const I64 reserve = geometry_.reserve;
        if (!interval.require(mix(sum_s + 6*(s[3]+pending), 3*sum_l), 9*reserve)) return false;
        if (!interval.require(mix(13*sum_s + 51*s[3], 30*(sum_l+pending)), 90*reserve)) return false;
        const Line unused = mix(0, pending);
        const I64 saving = short_saving_numerator();
        const Line absorbed_saving{saving * geometry_.low.num / (2*geometry_.low.den),
                                   saving * geometry_.high.num / (2*geometry_.high.den)};
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 3; ++j) {
                if (i == j) continue;
                const bool pruned = (i == double_cell_);
                const I64 raw_short = s[i] - (pruned ? saving/2 : 0);
                if (!interval.require(mix(raw_short, l[j]+pending), reserve)) return false;
                Line added = absorbed_[profile(i, j)];
                if (pruned) {
                    added.start -= absorbed_saving.start;
                    added.end -= absorbed_saving.end;
                }
                if (!interval.require({added.start+unused.start, added.end+unused.end}, reserve)) return false;
            }
        }
        if (depth == marks_.size()) {
            std::cout << "ordinary";
            for (int b : ordinary_) std::cout << ' ' << b;
            std::cout << "\nmarked";
            for (int c : marked_) std::cout << ' ' << c;
            std::cout << "\ndouble cell " << double_cell_
                      << ", normalised interval " << interval.lower.num << '/' << interval.lower.den
                      << " through " << interval.upper.num << '/' << interval.upper.den << '\n';
            return true;
        }
        const int mask = marks_[depth].mask;
        for (int cell = 0; cell < 7; ++cell) {
            if (mask) marked_[cell] |= mask;
            else double_cell_ = cell;
            if (assign_marks(depth+1, interval)) return true;
            if (mask) marked_[cell] ^= mask;
            else double_cell_ = -1;
        }
        return false;
    }

    bool assign_ordinary(int group, int used) {
        if (group == GROUPS) {
            ++ordinary_count_;
            return assign_marks(0, Interval{});
        }
        if (group == selected_ && mode_ == Deep::marked_double) return assign_ordinary(group+1, used);
        const int mask = 1 << group;
        for (int digit = 0; digit < 4; ++digit) {
            if (digit > used && digit != 3) continue;
            ordinary_[digit] |= mask;
            if (assign_ordinary(group+1, used + (digit == used && digit != 3))) return true;
            ordinary_[digit] ^= mask;
        }
        return false;
    }

public:
    Scan(Geometry geometry, const Shape& shape, Deep mode)
        : geometry_(geometry), shape_(shape), mode_(mode), selected_(shape.deep ? GROUPS-shape.deep : -1) {
        initialise_caps();
        for (int i = 0; i < GROUPS; ++i) {
            if (i == selected_) {
                if (mode == Deep::marked_double) marks_.push_back({0, 2*shape.weight[i]});
            } else marks_.push_back({1 << i, shape.weight[i]});
        }
        std::sort(marks_.begin(), marks_.end(), [](Mark x, Mark y) { return x.weight > y.weight; });
        remaining_.resize(marks_.size()+1);
        for (std::size_t i = marks_.size(); i > 0; --i) {
            remaining_[i-1] = remaining_[i] + marks_[i-1].weight;
        }
    }

    bool remains_feasible() {
        const bool found = assign_ordinary(0, 0);
        std::cout << ordinary_count_ << " ordinary profiles, " << visits_ << " search nodes, "
                  << (found ? "profile remains" : "none feasible") << std::endl;
        return found;
    }
};

bool run(Geometry geometry, const Shape& shape, Deep mode) {
    std::cout << "P=" << shape.prime << ", C=" << shape.comp << ", D=" << shape.deep;
    if (mode == Deep::ordinary_single) std::cout << ", one ordinary deeper label";
    if (mode == Deep::marked_double) std::cout << ", two at one marked deeper cell";
    std::cout << ": " << std::flush;
    return Scan(geometry, shape, mode).remains_feasible();
}
} // namespace

int main() {
    Geometry geometry;
    int count;
    if (!(std::cin >> geometry.low.num >> geometry.low.den >> geometry.high.num >> geometry.high.den
                  >> geometry.reserve >> count) || count < 0 || geometry.low.den <= 0 ||
        geometry.high.den <= 0 || less(geometry.high, geometry.low) ||
        less(geometry.low, {1, 3}) || less({28, 81}, geometry.high)) {
        throw std::runtime_error("invalid geometry or shape table");
    }
    bool feasible = false;
    for (int i = 0; i < count; ++i) {
        const Shape shape(std::cin);
        if (shape.deep < 2) throw std::runtime_error("expected a remaining deeper template");
        feasible |= run(geometry, shape, Deep::marked_double);
    }
    return feasible ? 1 : 0;
}
