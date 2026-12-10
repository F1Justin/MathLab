// Check common slopes for each binary quartic normal form over F_7.
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <set>
#include <utility>
#include <vector>

constexpr int q = 7;
using Form = std::vector<int>;
using Values = std::array<int, q * q>;
constexpr std::array<std::array<int, 5>, 5> binomial{{
    {1, 0, 0, 0, 0}, {1, 1, 0, 0, 0}, {1, 2, 1, 0, 0},
    {1, 3, 3, 1, 0}, {1, 4, 6, 4, 1}
}};

int mod(int value) {
    const int remainder = value % q;
    return remainder < 0 ? remainder + q : remainder;
}

int power(int base, int exponent) {
    int result = 1;
    for (int i = 0; i < exponent; ++i) result = mod(result * base);
    return result;
}

Form normalize(Form form) {
    for (int coefficient : form) {
        if (!coefficient) continue;
        const int inv = power(coefficient, q - 2);
        for (int& value : form) value = mod(value * inv);
        break;
    }
    return form;
}

Form transform(const Form& quartic, int a, int b, int c, int d) {
    Form result(5);
    for (int j = 0; j <= 4; ++j) {
        for (int r = 0; r <= 4-j; ++r) {
            for (int s = 0; s <= j; ++s) {
                const int value = quartic[j] * binomial[4-j][r] * binomial[j][s]
                    * power(a, 4-j-r) * power(b, r) * power(c, j-s) * power(d, s);
                result[r+s] = mod(result[r+s] + value);
            }
        }
    }
    return normalize(result);
}

std::vector<Form> forms(int degree) {
    std::vector<Form> result(1, Form());
    for (int i = 0; i <= degree; ++i) {
        std::vector<Form> next;
        for (const Form& prefix : result) {
            for (int value = 0; value < q; ++value) {
                next.push_back(prefix);
                next.back().push_back(value);
            }
        }
        result = std::move(next);
    }
    return result;
}

Form translation_cubic(const Form& quartic, int a, int b) {
    Form result(4);
    for (int j = 0; j < 4; ++j)
        result[j] = mod(a * (4-j) * quartic[j] + b * (j+1) * quartic[j+1]);
    return result;
}

Values evaluate(const Form& form) {
    const int degree = static_cast<int>(form.size()) - 1;
    Values result{};
    for (int x = 0; x < q; ++x) {
        for (int y = 0; y < q; ++y) {
            for (int j = 0; j <= degree; ++j)
                result[q*x+y] = mod(result[q*x+y] + form[j] * power(x, degree-j) * power(y, j));
        }
    }
    return result;
}

struct Step {
    Values translate;
    std::array<std::uint64_t, q> functional_masks{};
};

std::vector<Step> steps() {
    std::vector<Step> result;
    for (int a = 0; a < q; ++a) {
        for (int b = 0; b < q; ++b) {
            if (q*a+b >= q*mod(-a)+mod(-b)) continue;
            Step step{};
            for (int x = 0; x < q; ++x) {
                for (int y = 0; y < q; ++y) {
                    step.translate[q*x+y] = q*mod(x+a) + mod(y+b);
                    step.functional_masks[mod(a*x+b*y)] |= std::uint64_t{1} << (q*x+y);
                }
            }
            result.push_back(step);
        }
    }
    return result;
}

bool common_slope(const Values& poly, const std::vector<Step>& directions) {
    std::uint64_t allowed = (std::uint64_t{1} << (q*q)) - 1;
    for (const Step& step : directions) {
        std::uint64_t at_step = 0;
        std::bitset<q> seen;
        for (int point = 0; point < q*q; ++point) {
            const int slope = mod(poly[step.translate[point]] - poly[point]);
            if (!seen.test(slope)) {
                seen.set(slope);
                at_step |= step.functional_masks[slope];
                if (seen.all()) break;
            }
        }
        allowed &= at_step;
        if (!allowed) return false;
    }
    return true;
}

void print_form(const Form& form) {
    for (int value : form) std::cout << ' ' << value;
}

bool check_split_cubics() {
    int non_surjective = 0;
    for (int a = 0; a < q; ++a) {
        for (int b = 0; b < q; ++b) {
            for (int c = 0; c < q; ++c) {
                std::bitset<q> image;
                for (int x = 0; x < q; ++x)
                    for (int y = 0; y < q; ++y)
                        image.set(mod(x*x*x+y*y*y+a*x*y+b*x+c*y));
                if (image.all()) continue;
                if (a || b || c || image.to_ulong() != 0b1100111) return false;
                ++non_surjective;
            }
        }
    }
    std::cout << "normalized_split_cubics 343 non_surjective " << non_surjective
              << " missing 3 4\n";
    return non_surjective == 1;
}

int main() {
    if (!check_split_cubics()) return 2;
    const auto directions = steps();
    const auto cubics = forms(3);
    const auto quadratics = forms(2);
    std::vector<Values> quadratic_values;
    for (const Form& quadratic : quadratics) quadratic_values.push_back(evaluate(quadratic));
    std::set<Form> known_quartics;
    int orbits = 0;
    int rank_two = 0;
    int checked = 0;
    int failures = 0;
    for (const Form& quartic : forms(4)) {
        if (quartic == Form(5) || normalize(quartic) != quartic || known_quartics.count(quartic))
            continue;
        ++orbits;
        for (int a = 0; a < q; ++a)
            for (int b = 0; b < q; ++b)
                for (int c = 0; c < q; ++c)
                    for (int d = 0; d < q; ++d)
                        if (mod(a*d-b*c))
                            known_quartics.insert(transform(quartic, a, b, c, d));
        std::set<Form> shifts;
        for (int a = 0; a < q; ++a)
            for (int b = 0; b < q; ++b)
                shifts.insert(translation_cubic(quartic, a, b));
        std::set<Form> known_cubics;
        const Values quartic_values = evaluate(quartic);
        rank_two += shifts.size() == q*q;
        for (const Form& cubic : cubics) {
            if (known_cubics.count(cubic)) continue;
            for (Form shifted : shifts) {
                for (int i = 0; i <= 3; ++i) shifted[i] = mod(shifted[i]+cubic[i]);
                known_cubics.insert(std::move(shifted));
            }
            const Values cubic_values = evaluate(cubic);
            for (std::size_t k = 0; k < quadratics.size(); ++k) {
                Values values{};
                for (int j = 0; j < q*q; ++j)
                    values[j] = mod(quartic_values[j]+cubic_values[j]+quadratic_values[k][j]);
                ++checked;
                if (common_slope(values, directions)) continue;
                ++failures;
                if (failures > 5) continue;
                std::cout << "quartic";
                print_form(quartic);
                std::cout << "; cubic";
                print_form(cubic);
                std::cout << "; quadratic";
                print_form(quadratics[k]);
                std::cout << '\n';
            }
        }
        if (known_cubics.size() != cubics.size()) return 2;
    }
    std::cout << "normalized_quartics " << known_quartics.size() << " orbits " << orbits
              << " rank_two_orbits " << rank_two << " rows " << checked
              << " obstructions " << failures << '\n';
    return known_quartics.size() == 2801 && directions.size() == 24 ? 0 : 2;
}
