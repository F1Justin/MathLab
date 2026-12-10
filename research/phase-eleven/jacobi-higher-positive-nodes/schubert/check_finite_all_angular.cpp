#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <vector>

using I64 = std::int64_t;
using I128 = __int128_t;
constexpr int root_bits = 72;
constexpr int work_bits = 55;
constexpr int sum_bits = 38;
constexpr I128 root_scale = I128{1} << root_bits;
constexpr I64 work_scale = I64{1} << work_bits;
constexpr I64 sum_scale = I64{1} << sum_bits;
constexpr int work_to_sum = work_bits - sum_bits;
constexpr int product_to_sum = 2 * work_bits - sum_bits;
constexpr int first_uncovered_height = 87;

void require(bool condition, const char* label, int n, int index, int h = 0, int k = 0, int group = 0) {
    if (!condition) {
        std::cerr << label << " rank=" << n << " node=" << index
                  << " H=" << h << " K=" << k << " group=" << group << '\n';
        throw std::runtime_error(label);
    }
}

template<class Integer>
Integer floor_divide(Integer value, int denominator) {
    return value / denominator - (value % denominator < 0);
}

I128 fixed_product(I128 a, I128 b) {
    constexpr int limb_bits = root_bits / 2;
    constexpr I128 mask = (I128{1} << limb_bits) - 1;
    const auto a_high = a >> limb_bits, a_low = a & mask;
    const auto b_high = b >> limb_bits, b_low = b & mask;
    const I128 cross = a_high * b_low + a_low * b_high;
    return a_high * b_high + (cross >> limb_bits)
           + ((((cross & mask) << limb_bits) + a_low * b_low) >> root_bits);
}

std::array<I128,2> square_limbs(I128 x) {
    constexpr int limb_bits = root_bits / 2;
    constexpr I128 mask = (I128{1} << limb_bits) - 1;
    const I128 upper = x >> limb_bits, lower = x & mask;
    const I128 cross = 2 * upper * lower;
    const I128 tail = ((cross & mask) << limb_bits) + lower*lower;
    return {upper*upper + (cross >> limb_bits) + (tail >> root_bits),
            tail & (root_scale-1)};
}

I128 floor_sine(I128 x) {
    const auto fixed = square_limbs(x);
    const auto remaining = [&](I128 guess) {
        const auto square = square_limbs(guess);
        return std::array<I128,2>{root_scale-fixed[0]-square[0], fixed[1]+square[1]};
    };
    const auto fits = [&](I128 guess) {
        const auto [high, low] = remaining(guess);
        return high > (low >> root_bits)
               || (high == (low >> root_bits) && (low & (root_scale-1)) == 0);
    };
    const long double a = std::ldexp(static_cast<long double>(x), -root_bits);
    I128 guess = static_cast<I128>(std::ldexp(std::sqrt((1-a)*(1+a)),root_bits));
    for (int step = 0; step < 2 && guess > 0; ++step) {
        const auto [high, low] = remaining(guess);
        const long double residual = static_cast<long double>(high)
                                     - std::ldexp(static_cast<long double>(low),-root_bits);
        const long double slope = std::ldexp(static_cast<long double>(guess),1-root_bits);
        guess = std::clamp(guess + static_cast<I128>(std::floor(residual / slope)),
                           I128{0}, root_scale);
    }
    if (fits(guess) && !fits(guess+1)) return guess;
    I128 radius = 8;
    I128 left = std::max(I128{0},guess-radius), right = std::min(root_scale+1,guess+radius);
    while (!fits(left) || fits(right)) {
        radius *= 2;
        left = std::max(I128{0},guess-radius);
        right = std::min(root_scale+1,guess+radius);
    }
    while (right-left > 1) {
        const I128 midpoint = (left+right)/2;
        if (fits(midpoint)) left = midpoint;
        else right = midpoint;
    }
    return left;
}

I128 endpoint_value(int n, I128 x, I128 sine) {
    I128 value = root_scale, derivative = 0;
    for (int j = 0; j < n; ++j) {
        const I128 damped = floor_divide(j * derivative, j + 3);
        const I128 following = fixed_product(x, value) - fixed_product(sine, damped);
        derivative = fixed_product(sine, value) + fixed_product(x, damped);
        value = following;
    }
    return value;
}

I128 candidate(int n, int index) {
    double theta = std::acos(-1.0) * (index + 0.25) / (n + 1.5);
    for (int i = 0; i < 8; ++i) {
        const double x = std::cos(theta), sine = std::sin(theta);
        double value = 1, derivative = 0;
        for (int j = 0; j < n; ++j) {
            const double damped = j * derivative / (j + 3);
            const double following = x * value - sine * damped;
            derivative = sine * value + x * damped;
            value = following;
        }
        const double delta = value / (n * derivative);
        theta += delta;
        if (std::abs(delta) < 1e-16) break;
    }
    if (!std::isfinite(theta)) throw std::runtime_error("nonfinite candidate");
    return static_cast<I128>(std::ldexp(std::cos(theta), root_bits));
}

struct RootBox {
    I128 center;
    I128 radius;
    I128 lower_sine;
};

RootBox isolate_root(int n, int index, I128 previous_left) {
    const I128 center = candidate(n, index);
    const int orientation = index % 2 ? 1 : -1;
    for (int radius_exponent : {50, 49, 48}) {
        const I128 radius = root_scale >> radius_exponent;
        const I128 left = center - radius, right = center + radius;
        require(0 < left && right < previous_left, "overlapping brackets", n, index);
        const auto sine_left = floor_sine(left), sine_right = floor_sine(right);
        if (orientation * endpoint_value(n, left, sine_left) < -6*n
            && orientation * endpoint_value(n, right, sine_right) > 6*n) {
            return {center, radius, sine_right};
        }
    }
    require(false, "uncertified bracket", n, index);
    std::abort();
}

I64 work_product(I64 a, I64 b) {
    return static_cast<I64>((I128(a) * b) >> work_bits);
}

I64 pair_product(I64 a, I64 b) {
    return static_cast<I64>((I128(a) * b) >> product_to_sum);
}

struct Coefficients {
    std::vector<I64> a;
    std::array<std::vector<I64>,4> masks;
    std::array<std::vector<I64>,4> first;
    std::array<I64,4> drift;
    I64 debit;
    int orientation;
};

Coefficients coefficients(int n, int index, RootBox box) {
    const I64 x = box.center >> (root_bits - work_bits);
    const I64 sine = floor_sine(I128(x) << (root_bits - work_bits)) >> (root_bits - work_bits);
    const I64 lower_sine = box.lower_sine >> (root_bits - work_bits);
    const I64 radius = (box.radius >> (root_bits - work_bits)) + 2;
    require(lower_sine > 0, "zero lower sine", n, index);
    const I64 error = 4*n + (I128(n)*radius*work_scale + lower_sine-1)/lower_sine
                      + 3*radius + 5;
    require(I128(error)*100 < work_scale, "coarse interval", n, index);
    const I64 debit = ((100*error+(I64{1}<<work_to_sum)-1) >> work_to_sum)+16;
    Coefficients data{{}, {}, {}, {}, debit, 1};
    I64 value = work_scale, derivative = 0;
    data.a.push_back(value);
    for (int j = 0; j < n; ++j) {
        const I64 damped = floor_divide(I128(j)*derivative, j + 3);
        const I64 following = (I128(x)*value-I128(sine)*damped) >> work_bits;
        derivative = (I128(sine)*value+I128(x)*damped) >> work_bits;
        value = following;
        data.a.push_back(value);
    }
    const I64 anchor = work_product(x, data.a[n-1]);
    require(std::abs(anchor) > error, "anchor orientation", n, index);
    data.orientation = anchor > 0 ? 1 : -1;
    require(data.orientation == (index % 2 ? 1 : -1), "node orientation", n, index);
    const I64 y = (I128(x)*x-I128(work_scale)*work_scale) >> (work_bits+2);
    const I64 b = (5*I128(x)*x-I128(work_scale)*work_scale) >> (work_bits+2);
    const auto dalpha_b = work_product(anchor, floor_divide(I128(2*n+1)*b,n-1));
    const auto dalpha_y = work_product(anchor, floor_divide(I128(2*n+1)*y,n-1));
    data.drift = {0, anchor >> work_to_sum, (anchor+dalpha_b) >> work_to_sum,
                  (anchor+dalpha_y) >> work_to_sum};
    for (int group = 0; group < 4; ++group) {
        data.masks[group].resize(n);
        data.first[group].resize(n);
    }
    for (int j = 1; j < n; ++j) {
        data.masks[0][j] = data.a[j];
        if (j >= 2) {
            const I64 f1 = data.a[j] - work_product(x,data.a[j-1]);
            data.masks[1][j] = f1;
            if (j >= 3) {
                data.masks[2][j] = f1+data.a[j]-work_product(b,data.a[j-2]);
                data.masks[3][j] = f1-work_product(y,data.a[j-2]);
            }
        }
        for (int group = 0; group < 4; ++group)
            data.first[group][j] = pair_product(data.masks[group][j],data.a[n-j]);
    }
    return data;
}

struct Replay {
    std::uint64_t nodes = 0;
    std::uint64_t height_pairs = 0;
    I64 minimum_margin = std::numeric_limits<I64>::max();
    std::array<int,5> worst{};
};

void certify(int n, int index, const Coefficients& data, Replay& report) {
    std::vector<std::array<I64,4>> prefixes(n);
    const auto& [a, masks, first, drift, debit, orientation] = data;
    for (int k = 2; k < n; ++k) {
        std::array<I64,4> row{};
        const I64 last = a[n-k];
        std::array<I64,4> fixed{};
        for (int g = 0; g < 4; ++g)
            fixed[g] = first[g][k]+drift[g];
        row[0] = fixed[0]+first[0][1]-pair_product(masks[0][1],work_product(a[k-1],last));
        prefixes[1][0] += row[0];
        if (k >= 3) {
            const I64 tail = work_product(a[k-2],last);
            row[0] += fixed[0]+first[0][2]-pair_product(masks[0][2],tail);
            row[1] = row[2] = fixed[1]+first[1][2]-pair_product(masks[1][2],tail);
            for (int g = 0; g < 3; ++g)
                prefixes[2][g] += row[g];
        }
        for (int j = 3; j < k; ++j) {
            const I64 tail = work_product(a[k-j],last);
            auto& prefix = prefixes[j];
            for (int g = 0; g < 4; ++g) {
                row[g] += fixed[g]+first[g][j]-pair_product(masks[g][j],tail);
                prefix[g] += row[g];
            }
            if (k < first_uncovered_height) continue;
            const I64 pair_count = I64(j)*k-I64(j)*(j+1)/2;
            for (int g = 0; g < 4; ++g) {
                const I64 margin = orientation*prefix[g]-pair_count*debit;
                require(margin > 0, "unproved height pair", n, index, j, k, g);
                if (margin < report.minimum_margin) {
                    report.minimum_margin = margin;
                    report.worst = {n,index,j,k,g};
                }
            }
        }
        prefixes[k] = prefixes[k-1];
        if (k >= first_uncovered_height) report.height_pairs += k-2;
    }
}

int main(int argc, char** argv) {
    try {
        if (argc != 4 && argc != 6)
            throw std::runtime_error("usage: checker FIRST_RANK LAST_RANK all|central [FIRST_NODE LAST_NODE]");
        const int first = std::stoi(argv[1]), last = std::stoi(argv[2]);
        const std::string mode = argv[3];
        if (first < 88 || last < first || last > 1500 || (mode != "all" && mode != "central"))
            throw std::runtime_error("require 88 <= FIRST_RANK <= LAST_RANK <= 1500");
        const int first_node = argc == 6 ? std::stoi(argv[4]) : 1;
        const int last_node = argc == 6 ? std::stoi(argv[5]) : last/2;
        if (first_node < 1 || last_node < first_node || last_node > last/2)
            throw std::runtime_error("require 1 <= FIRST_NODE <= LAST_NODE <= LAST_RANK/2");
        Replay report;
        for (int n = first; n <= last; ++n) {
            I128 previous_left = root_scale;
            for (int index = 1; index <= n/2; ++index) {
                const RootBox box = isolate_root(n,index,previous_left);
                previous_left = box.center-box.radius;
                if (index < first_node || index > last_node) continue;
                if (mode == "central" && previous_left > root_scale/2) continue;
                certify(n,index,coefficients(n,index,box),report);
                ++report.nodes;
            }
            if (n % 25 == 0 || n == last)
                std::cout << "completed rank " << n << " nodes " << report.nodes
                          << " height pairs " << report.height_pairs << std::endl;
        }
        auto [n,index,h,k,group] = report.worst;
        std::cout << "range " << first << ' ' << last << " mode " << mode;
        if (argc == 6) std::cout << " node range " << first_node << ' ' << last_node;
        std::cout << " nodes " << report.nodes << " height_pairs " << report.height_pairs
                  << " minimum " << report.minimum_margin << '/' << sum_scale
                  << " at " << n << ' ' << index << ' ' << h << ' ' << k << ' ' << group << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
