#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
using I64 = std::int64_t;
using I128 = __int128;
constexpr I64 SCALE = 100'000'000;
constexpr int GROUPS = 8;
constexpr int MASKS = 1 << GROUPS;
constexpr int PROFILES = 6 * 6 * 6 * 6 * 6 * 6 * 6 * 6;
constexpr int SHORT_CELLS = 4;
constexpr int LONG_CELLS = 3;
constexpr int CELL_COUNT = 7;
constexpr int index_for_counts[3][3] = {{0, 2, 5}, {1, 4, -1}, {3, -1, -1}};
constexpr int short_count[6] = {0, 1, 0, 2, 1, 0};
constexpr int long_count[6] = {0, 0, 1, 0, 1, 2};

struct Q { I64 num, den; };
struct Line { I64 start, end; };
struct Geometry { Q low, high; Line reserve; };

bool less(Q left, Q right) {
    return static_cast<I128>(left.num)*right.den < static_cast<I128>(right.num)*left.den;
}

struct Interval {
    Q lower{0,1}, upper{1,1};

    bool require(Line cost, Line reserve, I64 multiplier = 1) {
        const I64 start = cost.start - multiplier*reserve.start;
        const I64 end = cost.end - multiplier*reserve.end;
        const I64 change = end - start;
        if (change == 0) return start >= 0;
        if (change > 0) {
            const Q edge{-start,change};
            if (less(lower,edge)) lower = edge;
        } else {
            const Q edge{start,-change};
            if (less(edge,upper)) upper = edge;
        }
        return !less(upper,lower);
    }
};

I64 mean(Q p, I64 short_mass, I64 long_mass, bool upwards) {
    return (p.num*short_mass+(p.den-p.num)*long_mass+(upwards ? p.den-1 : 0))/p.den;
}

int first_digit(int cell) {
    return cell < SHORT_CELLS ? cell : cell-SHORT_CELLS;
}

struct Shape {
    int prime, comp, deep;
    std::array<I64,GROUPS> weight{};
    std::array<std::array<Line,6>,GROUPS> stage{};

    explicit Shape(std::istream& in) {
        in >> prime >> comp >> deep;
        if (!in || prime < 2 || comp < 0 || deep < 0 || prime+comp+deep != GROUPS) {
            throw std::runtime_error("invalid group counts");
        }
        for (auto& w : weight) in >> w;
        for (int i=0; i<prime; ++i) for (auto& v : stage[i]) in >> v.start;
        for (int i=0; i<prime; ++i) for (auto& v : stage[i]) in >> v.end;
        if (!in) throw std::runtime_error("truncated stage table");
    }
};

using CellTable = std::array<std::array<I64,MASKS>,MASKS>;

class Scan {
    Geometry geometry_;
    const Shape& shape_;
    const int tail_masks_;
    std::array<std::vector<I64>,6> savings_;
    CellTable raw_{};
    std::vector<Line> stage_;
    std::array<int,SHORT_CELLS> ordinary_{};
    std::array<int,CELL_COUNT> marked_{};
    std::array<int,GROUPS> mark_order_{};
    std::array<I64,GROUPS+1> unplaced_{};
    std::array<int,CELL_COUNT> capacity_{};
    int pure25_ = -1;
    int pure75_ = -1;
    I64 nodes_ = 0;
    I64 ordinary_count_ = 0;

    Line mix(I64 s, I64 l, bool upwards = true) const {
        return {mean(geometry_.low,s,l,upwards), mean(geometry_.high,s,l,upwards)};
    }

    void generate_caps() {
        const int deep_start = shape_.prime+shape_.comp;
        for (int b=0; b<MASKS; ++b) {
            for (int c=0; c<MASKS; ++c) {
                I64 complement = SCALE, extra = 0;
                for (int i=0; i<GROUPS; ++i) {
                    const int count = ((b >> i) & 1)+((c >> i) & 1);
                    const I64 mass = count*shape_.weight[i];
                    if (i<shape_.prime) complement = complement*(SCALE-mass)/SCALE;
                    else extra += mass;
                }
                raw_[b][c] = SCALE-complement+extra;
            }
        }
        for (auto& row : savings_) row.resize(tail_masks_*tail_masks_);
        for (int b=0; b<tail_masks_; ++b) {
            for (int c=0; c<tail_masks_; ++c) {
                std::array<I64,2*GROUPS> placed{};
                int size = 0;
                I64 total = 0;
                for (int i=0; i<shape_.deep; ++i) {
                    const int count = ((b >> i) & 1)+((c >> i) & 1);
                    for (int j=0; j<count; ++j) {
                        placed[size++] = shape_.weight[deep_start+i];
                        total += shape_.weight[deep_start+i];
                    }
                }
                for (int live=2; live<=3; ++live) {
                    for (int available=3; available<=5; ++available) {
                        I64 remaining=total, best=total;
                        const int limit=std::min(size,available-live);
                        I64 largest_bucket=0;
                        for (int n=1; n<=size; ++n) {
                            // Among the first n labels, at least this many
                            // share an available digit.
                            const int occupancy=(n+available-1)/available;
                            const I64 smallest_cluster=std::accumulate(
                                placed.begin()+n-occupancy,placed.begin()+n,I64{0});
                            largest_bucket=std::max(largest_bucket,smallest_cluster);
                        }
                        for (int k=0; k<=limit; ++k) {
                            const int denominator=available-k;
                            const I64 tail=k ? std::min(remaining,total-largest_bucket) : remaining;
                            best=std::min(best,(3*tail+denominator-1)/denominator);
                            if (k<limit) remaining -= placed[k];
                        }
                        savings_[3*(live-2)+available-3][b*tail_masks_+c] = total-best;
                    }
                }
            }
        }
        stage_.resize(PROFILES);
        for (int code=0; code<PROFILES; ++code) {
            int rest=code;
            Line value{};
            for (int i=0; i<GROUPS; ++i) {
                const int type=rest%6;
                rest/=6;
                const Line term=i<shape_.prime ? shape_.stage[i][type] :
                    mix(short_count[type]*shape_.weight[i],long_count[type]*shape_.weight[i]);
                value.start+=term.start;
                value.end+=term.end;
            }
            stage_[code]=value;
        }
    }

    int profile(int s, int l) const {
        const int short_b=ordinary_[s], long_b=ordinary_[l];
        const int short_c=marked_[s], long_c=marked_[SHORT_CELLS+l];
        int code=0, place=1;
        for (int i=0; i<GROUPS; ++i) {
            const int u=((short_b >> i) & 1)+((short_c >> i) & 1);
            const int v=((long_b >> i) & 1)+((long_c >> i) & 1);
            code+=index_for_counts[u][v]*place;
            place*=6;
        }
        return code;
    }

    bool first_anchor(int marked_cell) const {
        int ordinary_digit=0;
        while (!(ordinary_[ordinary_digit] & 1)) ++ordinary_digit;
        if (first_digit(marked_cell)==ordinary_digit) return true;
        return marked_cell>=SHORT_CELLS || ordinary_digit<LONG_CELLS;
    }

    // Two or three prescribed cells in each branch admit a disjoint
    // matching. Its unplaced marked labels can contribute at most once.
    bool require_disjoint_matches(const std::array<I64,CELL_COUNT>& raw,
                                  const std::array<I64,CELL_COUNT>& saving,
                                  I64 pending, Interval& interval) const {
        std::array<I64,SHORT_CELLS> s{};
        std::array<I64,LONG_CELLS> l{};
        for (int i=0; i<SHORT_CELLS; ++i) s[i]=raw[i]-saving[i];
        for (int i=0; i<LONG_CELLS; ++i) l[i]=raw[SHORT_CELLS+i]-saving[SHORT_CELLS+i];
        std::sort(s.begin(),s.end());
        std::sort(l.begin(),l.end());
        return interval.require(mix(s[0]+s[1],l[0]+l[1]+pending),geometry_.reserve,2) &&
               interval.require(mix(s[0]+s[1]+s[2],l[0]+l[1]+l[2]+pending),geometry_.reserve,3);
    }

    // Absorb some shallow primes at their own stages and bound the union
    // of the other shallow primes under the resulting conditional caps.
    bool require_mixed_plans(int s, int l, I64 short_saving, I64 long_saving,
                             Interval& interval) const {
        std::array<int,GROUPS> s_count{}, l_count{};
        std::array<int,GROUPS> types{};
        I64 short_other=0, long_other=0;
        for (int i=0; i<GROUPS; ++i) {
            s_count[i]=((ordinary_[s] >> i) & 1)+((marked_[s] >> i) & 1);
            l_count[i]=((ordinary_[l] >> i) & 1)+((marked_[SHORT_CELLS+l] >> i) & 1);
            types[i]=index_for_counts[s_count[i]][l_count[i]];
            if (i>=shape_.prime) {
                short_other+=s_count[i]*shape_.weight[i];
                long_other+=l_count[i]*shape_.weight[i];
            }
        }
        const int all_plans=(1 << shape_.prime)-1;
        for (int absorbed=1; absorbed<all_plans; ++absorbed) {
            I64 short_complement=SCALE, long_complement=SCALE;
            Line stage{};
            for (int i=0; i<shape_.prime; ++i) {
                if ((absorbed >> i) & 1) {
                    const Line payment=shape_.stage[i][types[i]];
                    stage.start+=payment.start;
                    stage.end+=payment.end;
                } else {
                    short_complement=short_complement*(SCALE-s_count[i]*shape_.weight[i])/SCALE;
                    long_complement=long_complement*(SCALE-l_count[i]*shape_.weight[i])/SCALE;
                }
            }
            const Line added=mix(SCALE-short_complement+short_other-short_saving,
                                 SCALE-long_complement+long_other-long_saving);
            if (!interval.require({stage.start+added.start,stage.end+added.end},geometry_.reserve)) {
                return false;
            }
        }
        return true;
    }

    bool assign_marks(int depth, Interval interval) {
        ++nodes_;
        const I64 pending=unplaced_[depth];
        const Line unused=mix(0,pending);
        const int shift=shape_.prime+shape_.comp;
        std::array<I64,CELL_COUNT> raw{}, saving{};
        for (int cell=0; cell<CELL_COUNT; ++cell) {
            const int b=ordinary_[first_digit(cell)], c=marked_[cell];
            raw[cell]=raw_[b][c];
            saving[cell]=savings_[capacity_[cell]][(b>>shift)*tail_masks_+(c>>shift)];
        }
        const I64 first_three=raw[0]+raw[1]+raw[2], all_long=raw[4]+raw[5]+raw[6];
        if (!interval.require(mix(first_three+6*(raw[3]+pending),3*all_long),geometry_.reserve,9)) {
            return false;
        }
        if (!interval.require(mix(13*first_three+51*raw[3],30*(all_long+pending)),geometry_.reserve,90)) {
            return false;
        }
        if (depth<GROUPS && !require_disjoint_matches(raw,saving,pending,interval)) return false;
        for (int i=0; i<SHORT_CELLS; ++i) {
            for (int j=0; j<LONG_CELLS; ++j) {
                if (i==j) continue;
                const int l=SHORT_CELLS+j;
                if (!interval.require(mix(raw[i]-saving[i],raw[l]-saving[l]+pending),geometry_.reserve)) {
                    return false;
                }
                const Line stage=stage_[profile(i,j)];
                const Line credit=mix(saving[i],saving[l],false);
                if (!interval.require({stage.start+unused.start-credit.start,
                                       stage.end+unused.end-credit.end},geometry_.reserve)) return false;
                if (depth==GROUPS && !require_mixed_plans(i,j,saving[i],saving[l],interval)) {
                    return false;
                }
            }
        }
        if (depth==GROUPS) {
            std::cout << "pure 25 digit " << pure25_ << ", pure 75 cell " << pure75_
                      << ", ordinary";
            for (int v : ordinary_) std::cout << ' ' << v;
            std::cout << ", marked";
            for (int v : marked_) std::cout << ' ' << v;
            std::cout << ", relative p interval " << interval.lower.num << '/' << interval.lower.den
                      << " through " << interval.upper.num << '/' << interval.upper.den << '\n';
            return true;
        }
        const int group=mark_order_[depth];
        const int mark=1 << group;
        for (int cell=0; cell<CELL_COUNT; ++cell) {
            if (group==0 && !first_anchor(cell)) continue;
            marked_[cell] |= mark;
            if (assign_marks(depth+1,interval)) return true;
            marked_[cell] ^= mark;
        }
        return false;
    }

    bool assign_ordinary(int group, int used) {
        if (group==GROUPS) {
            ++ordinary_count_;
            return assign_marks(0,Interval{});
        }
        const int mask=1 << group;
        for (int digit=0; digit<SHORT_CELLS; ++digit) {
            if (digit>used && digit!=LONG_CELLS) continue;
            ordinary_[digit] |= mask;
            if (assign_ordinary(group+1,used+(digit==used && digit!=LONG_CELLS))) return true;
            ordinary_[digit] ^= mask;
        }
        return false;
    }

public:
    Scan(Geometry geometry, const Shape& shape) : geometry_(geometry), shape_(shape),
        tail_masks_(1 << shape.deep) {
        generate_caps();
        std::iota(mark_order_.begin(),mark_order_.end(),0);
        std::stable_sort(mark_order_.begin(),mark_order_.end(),[&shape](int a,int b) {
            return shape.weight[a]>shape.weight[b];
        });
        for (int i=GROUPS; i>0; --i) unplaced_[i-1]=unplaced_[i]+shape.weight[mark_order_[i-1]];
    }

    bool run() {
        bool found=false;
        for (int p25 : {0,3}) {
            for (int p75 : {0,1,3,4,5}) {
                const int y75=first_digit(p75);
                if (p25==3 && y75==1) continue;
                pure25_=p25;
                pure75_=p75;
                int fixed=0;
                if (p25<3) fixed=std::max(fixed,p25+1);
                if (y75<3) fixed=std::max(fixed,y75+1);
                for (int cell=0; cell<CELL_COUNT; ++cell) {
                    const int available=5-(first_digit(cell)==p25)-(cell==p75);
                    capacity_[cell]=3*(cell>=SHORT_CELLS)+available-3;
                }
                if (assign_ordinary(0,fixed)) {
                    found=true;
                    ordinary_.fill(0);
                    marked_.fill(0);
                }
            }
        }
        std::cout << ordinary_count_ << " ordinary profiles, " << nodes_ << " nodes, "
                  << (found ? "necessary envelope remains" : "none feasible") << std::endl;
        return found;
    }
};
} // namespace

int main() {
    Geometry geom;
    int cases=0;
    if (!(std::cin >> geom.low.num >> geom.low.den >> geom.high.num >> geom.high.den
                  >> geom.reserve.start >> geom.reserve.end >> cases) ||
        cases<0 || geom.low.den<=0 || geom.high.den<=0 || less(geom.high,geom.low) ||
        less(geom.low,{1,3}) || less({10,27},geom.high)) {
        throw std::runtime_error("invalid geometry or shape table");
    }
    bool feasible=false;
    for (int i=0; i<cases; ++i) {
        Shape shape(std::cin);
        std::cout << "shapes " << shape.prime << ' ' << shape.comp << ' ' << shape.deep << '\n';
        feasible |= Scan(geom,shape).run();
    }
    return feasible ? 1 : 0;
}
