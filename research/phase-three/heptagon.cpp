// c++ -std=c++17 -O2 heptagon.cpp -o /tmp/heptagon && /tmp/heptagon
// Enumerate the F5-linear maps using sequences f(xi^k), xi = exp(pi*i/21).
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Row = std::array<int, 12>;
using Sequence = std::array<int, 42>;
constexpr Row phi {1,1,0,-1,-1,0,1,0,-1,-1,0,1};
constexpr Row sevenD {-1,3,2,0,1,-4,1,3,3,-4,-5,-2};
constexpr Row sevenConjD {-6,-1,2,9,2,-4,-5,3,7,6,-5,-3};
constexpr unsigned all = (1u << 21) - 1;
struct Counts {
    std::uint64_t roots = 0;
    std::uint64_t unreflected = 0;
    std::uint64_t reflected = 0;
    std::vector<unsigned> byBadSet = std::vector<unsigned>(1u << 21);
};

int mod5(int x) { return (x % 5 + 5) % 5; }

unsigned badSet(const Sequence& a, const Row& vector) {
    unsigned mask = 0;
    for (int k = 0; k < 21; ++k) {
        int value = 0;
        for (int i = 0; i < 12; ++i) value += vector[i] * a[k+i];
        if (mod5(value) == 0) mask |= 1u << k;
    }
    return mask;
}

void count(Sequence& a, int column, Counts& totals) {
    if (column < 12) {
        for (int value = 1; value < 5; ++value) {
            a[column] = value;
            count(a, column+1, totals);
        }
        return;
    }
    for (int k = 12; k < 32; ++k) {
        int value = 0;
        for (int i = 0; i < 12; ++i) value -= phi[i] * a[k-12+i];
        a[k] = mod5(value);
        if (k < 21 && a[k] == 0) return;
    }
    ++totals.roots;
    if (badSet(a, sevenD)) return;
    ++totals.unreflected;
    unsigned bad = badSet(a, sevenConjD);
    ++totals.byBadSet[bad];
    if (!bad) ++totals.reflected;
}

int main() {
    Sequence a {};
    a[0] = 1;
    Counts totals;
    count(a, 1, totals);
    std::cout << "F5 characters normalized by f(1)=1: "
              << totals.roots << ", " << totals.unreflected << ", " << totals.reflected << '\n';
    if (totals.roots != 358071 || totals.unreflected != 1890 || totals.reflected != 0)
        throw std::runtime_error("Unexpected orbit counts");
    // Sum over all bad sets contained in the omitted directions.
    auto& survivors = totals.byBadSet;
    for (unsigned bit = 1; bit <= all; bit <<= 1) {
        for (unsigned mask = 0; mask <= all; ++mask)
            if (mask & bit) survivors[mask] += survivors[mask ^ bit];
    }
    unsigned g449 = 0, minimum = 22, countMinimum = 0, witness = 0;
    for (int k = 0; k < 21; k += 3) g449 |= 1u << k;
    for (unsigned selected = 0; selected <= all; ++selected) {
        if (survivors[all ^ selected]) continue;
        unsigned size = __builtin_popcount(selected);
        if (size < minimum) { minimum = size; countMinimum = 0; witness = selected; }
        if (size == minimum) ++countMinimum;
        if (size == 15 && (((selected << 7) | (selected >> 14)) & all) != selected)
            throw std::runtime_error("Unexpected minimal palette");
    }
    std::cout << "G449 direction characters: " << survivors[all^g449]
              << "; minimum blocking size: " << minimum << "; minimizers: " << countMinimum
              << "; example bit mask: " << witness << '\n';
    if (survivors[all^g449] != 420 || minimum != 15 || countMinimum != 21)
        throw std::runtime_error("Unexpected direction-subset count");
}
