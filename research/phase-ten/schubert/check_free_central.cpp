// Exact fixed-point sampling for the bounded central free double-column tests.
// Run with check_free_central.py inside the Kanako worker.
#ifndef __linux__
#error This verifier is built on the Linux worker.
#endif

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Small = std::int64_t;
using Wide = __int128_t;
using Four = std::array<Small, 4>;
using WideFour = std::array<Wide, 4>;
constexpr Small scale = Small{1} << 46;
constexpr Small output_scale = Small{1} << 16;

Small product(Small left, Small right) {
    return static_cast<Small>(Wide(left)*right/scale);
}

Small floor_div(Wide numerator, Wide denominator) {
    Wide quotient = numerator / denominator;
    if (numerator % denominator < 0) --quotient;
    if (quotient < std::numeric_limits<Small>::min() ||
        quotient > std::numeric_limits<Small>::max())
        throw std::overflow_error("sample enclosure");
    return static_cast<Small>(quotient);
}

struct Bound {
    int first, second, group;
    Small low = std::numeric_limits<Small>::max();
    Small high = std::numeric_limits<Small>::min();
};

struct Domain {
    int left = 0, right = 32;
    bool central() const { return left==0; }
};

bool needs_sample(int h, int k, int group, Domain domain) {
    if (!domain.central()) {
        bool high_tail=Wide(k)*k*(4096-domain.right*domain.right)>=Wide(128)*128*4096;
        bool short_first=Wide(400)*h*h*(4096-domain.left*domain.left)<=Wide(17)*17*4096;
        return !high_tail && !short_first;
    }
    if (group == 0) return k < 337;
    int eight_times_lower = (k-h-1)*h + 2*(h-2)*(h-1) - 56*h - 2064;
    return eight_times_lower < 0;
}

// The sample coordinate is r=(M0^2-j0^2)/(2(M0^2+j0^2)), with odd j0.
void sample(int largest, int h_empty, int h_decor, Small num, Small den, Domain domain,
            const std::vector<std::vector<std::array<int,4>>>& lookup,
            std::vector<Bound>& bounds) {
    std::vector<Small> forward(largest+1), reverse(largest+1);
    std::vector<Four> mask(largest+1), single(largest+1);
    Small r = static_cast<Small>(Wide(scale)*num/den);
    Small square = product(r,r), y = (square-scale)/4, b = square+y;
    Four drift{0, r, product(r,scale+2*b), product(r,scale+2*y)};
    forward[0] = scale;
    forward[1] = r;
    reverse[1] = scale;
    mask[1][0] = forward[1];
    single[1][0] = product(forward[1], reverse[1]);
    for (int j=1; j<largest; ++j) {
        forward[j+1] = static_cast<Small>((Wide(2*j+3)*num*forward[j]
                                          -Wide(j)*den*forward[j-1])/((j+3)*den));
        reverse[j+1] = static_cast<Small>((Wide(2)*num*reverse[j]
                                          -Wide(den)*reverse[j-1])/den);
        int m = j+1;
        Small first = forward[m]-product(r,forward[m-1]);
        mask[m] = {forward[m], first, first+forward[m]-product(b,forward[m-2]),
                   first-product(y,forward[m-2])};
        for (int g=0; g<4; ++g) single[m][g] = product(mask[m][g],reverse[m]);
    }

    int h_max = std::max(h_empty, h_decor);
    std::vector<WideFour> total(h_max+1);
    for (int k=2; k<=largest; ++k) {
        int limit = std::min(k-1,h_max);
        if (k-1<=h_max && k>2) total[k-1] = total[k-2];
        WideFour column{};
        for (int j=1; j<=limit; ++j) {
            if (j<=h_empty) {
                Small triple = product(product(forward[j],forward[k-j]),reverse[k]);
                column[0] += single[j][0]+single[k][0]-triple;
                total[j][0] += column[0];
            }
            if (j<=h_decor) {
                if (j>=2) {
                    Small triple = product(product(mask[j][1],forward[k-j]),reverse[k]);
                    Small first = drift[1]+single[j][1]+single[k][1]-triple;
                    column[1] += first;
                    if (j==2) column[2] += first;
                    if (j>=3) {
                        for (int g=2; g<=3; ++g) {
                            triple = product(product(mask[j][g],forward[k-j]),reverse[k]);
                            column[g] += drift[g]+single[j][g]+single[k][g]-triple;
                        }
                    }
                }
                for (int g=1; g<4; ++g) total[j][g] += column[g];
            }
            if (j>=static_cast<int>(lookup[k].size())) continue;
            for (int g=0; g<4; ++g) {
                int slot=lookup[k][j][g];
                if (slot<0) continue;
                Bound& report = bounds[slot];
                Wide allowance = Wide(domain.central() ? 100 : 1000)*k*k*j;
                Small lo, hi;
                if (domain.central()) {
                    Wide numerator_factor=Wide(den)*output_scale;
                    Wide denominator=Wide(num)*scale;
                    lo=floor_div((total[j][g]-allowance)*numerator_factor,denominator);
                    hi=-floor_div(-(total[j][g]+allowance)*numerator_factor,denominator);
                } else {
                    // Round before the division by r to keep the smoothstep
                    // coordinate's cubic denominator out of the large product.
                    Small raw_lo=floor_div((total[j][g]-allowance)*output_scale,scale);
                    Small raw_hi=-floor_div(-(total[j][g]+allowance)*output_scale,scale);
                    lo=floor_div(Wide(raw_lo)*den,num);
                    hi=-floor_div(-Wide(raw_hi)*den,num);
                }
                report.low=std::min(report.low,lo);
                report.high=std::max(report.high,hi);
            }
        }
    }
}

void certify(int smallest, int largest, int density, Domain domain) {
    if (smallest<26 || largest<smallest || largest>749 || density<2 || density>16)
        throw std::invalid_argument("use 26 <= first <= last <= 749 and density 2..16");
    if ((!domain.central() && (domain.left<32 || domain.left>=domain.right ||
                               domain.right>63 || density<3)) ||
        (domain.central() && domain.right!=32))
        throw std::invalid_argument("upper bands require 32 <= left < right <= 63 in sixty-fourths and density >=3");
    std::vector<Bound> reports;
    std::vector<std::vector<std::array<int,4>>> lookup(largest+1);
    int h_empty=0, h_decor=0;
    for (int k=smallest; k<=largest; ++k) {
        for (int h=3; h<k; ++h) {
            for (int g=0; g<4; ++g) {
                if (!needs_sample(h,k,g,domain)) continue;
                if (static_cast<int>(lookup[k].size())<=h)
                    lookup[k].resize(h+1,{-1,-1,-1,-1});
                lookup[k][h][g]=static_cast<int>(reports.size());
                reports.push_back({h,k,g});
                if (g==0) h_empty=std::max(h_empty,h);
                else h_decor=std::max(h_decor,h);
            }
        }
    }
    int panels=density*largest;
    Small twom=2*panels;
    for (int index=0; !reports.empty() && index<panels; ++index) {
        Small t=2*index+1;
        Small num, den;
        if (domain.central()) {
            num=twom*twom-t*t;
            den=2*(twom*twom+t*t);
        } else {
            Small cube=twom*twom*twom;
            Small shift=t*t*(3*twom-2*t);
            num=domain.left*cube+(domain.right-domain.left)*shift;
            den=64*cube;
        }
        sample(largest,h_empty,h_decor,num,den,domain,lookup,reports);
    }
    int failed=0;
    Small least=std::numeric_limits<Small>::max();
    std::array<int,3> tight{};
    for (const Bound& report : reports) {
        Small d=report.second-1;
        Small correction=(domain.central() ? 2 : 6)*d*d;
        Small denominator=Small(panels)*panels-correction;
        Small amplitude=std::max(report.high,-report.low);
        Small lower=report.low-(-floor_div(-Wide(correction)*amplitude,denominator));
        if (lower<=0) ++failed;
        if (lower<least) { least=lower; tight={report.first,report.second,report.group}; }
    }
    std::cout << "{\"range\":[" << smallest << "," << largest << "],\"density\":" << density
              << ",\"panels\":" << panels << ",\"checked\":" << reports.size() << ",\"failed\":" << failed;
    if (!domain.central()) std::cout << ",\"band_sixty_fourths\":[" << domain.left << "," << domain.right << "]";
    if (!reports.empty())
        std::cout << ",\"minimum_times_65536\":" << least << ",\"at\":[" << tight[0] << "," << tight[1] << "," << tight[2] << "]";
    std::cout << "}" << std::endl;
    if (failed) throw std::runtime_error("inconclusive lower enclosures");
}

int main(int argc, char** argv) {
    try {
        if (argc!=4 && argc!=6) throw std::invalid_argument("supply first, last, density, and optional two band endpoints");
        Domain domain;
        if (argc==6) { domain.left=std::stoi(argv[4]); domain.right=std::stoi(argv[5]); }
        certify(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),domain);
        return 0;
    } catch (const std::exception& ex) {
        std::cerr << ex.what() << '\n';
        return 1;
    }
}
