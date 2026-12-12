// Determine the least number of three-colour lists for six-vertex unit cores.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
#ifdef NDEBUG
#error "Do not disable assertions"
#endif

using namespace std;
constexpr int n = 6;
using Graph = array<unsigned,n>;
vector<unsigned> lists[4];
int edge_bit(int i, int j) {
    if (i > j) swap(i,j);
    return 1 << (j*(j-1)/2+i);
}

Graph decode(int index) {
    Graph g{};
    for (int i=0; i<n; ++i) for (int j=i+1; j<n; ++j) if (index & edge_bit(i,j)) {
        g[i] |= 1u<<j;
        g[j] |= 1u<<i;
    }
    return g;
}

int size_of(unsigned u) { return __builtin_popcount(u); }
bool admissible(const Graph &g) {
    for (int i=0; i<n; ++i) {
        if (size_of(g[i]) < 2) return false;
        int edges = 0;
        for (int j=0; j<n; ++j) if (j!=i) {
            int s = size_of(g[i]&g[j]);
            if (s > 2) return false;
            if (g[i] & (1u<<j)) edges += s;
        }
        if (edges >= 2*size_of(g[i])) return false;
        for (int j=0; j<n; ++j) if (g[i] & (1u<<j)) {
            unsigned view = g[i]&g[j];
            while (view) {
                int k = __builtin_ctz(view);
                if ((g[k]&g[j]&g[i])) return false;
                view &= view-1;
            }
        }
    }
    return true;
}

int canonical(const Graph &g) {
    int best = 1<<15;
    array<int,n> perm{};
    iota(perm.begin(),perm.end(),0);
    do {
        int code = 0;
        for (int i=0; i<n; ++i) for (int j=i+1; j<n; ++j)
            if (g[i] & (1u << j)) code |= edge_bit(perm[i],perm[j]);
        best = min(best,code);
    } while (next_permutation(perm.begin(),perm.end()));
    return best;
}

bool colour(const Graph &g, Graph data, unsigned left) {
    if (!left) return true;
    int choice = -1, best = 6;
    for (int i=0; i<n; ++i) if (left & (1u << i)) {
        int have = size_of(data[i]);
        if (!have) return false;
        if (have < best) { best=have;choice=i; }
    }
    assert(choice>=0);
    left &= ~(1u<<choice);
    for (unsigned list=data[choice]; list; list &= list-1) {
        Graph next=data;
        unsigned colour_bit = list & -list;
        for (unsigned blocked=g[choice]&left; blocked; blocked&=blocked-1)
            next[__builtin_ctz(blocked)] &= ~colour_bit;
        if (colour(g,next,left)) return true;
    }
    return false;
}

bool test(const Graph &g, unsigned selected, Graph &data, int i) {
    if (i == n) return colour(g,data,(1u<<n)-1);
    int length = 2 + ((selected>>i)&1);
    for (unsigned list : lists[length]) {
        data[i] = list;
        if (!test(g,selected,data,i+1)) return false;
        if (i == 0) break;
    }
    return true;
}

int main() {
    for (unsigned mask = 0; mask < 32; ++mask)
        if (size_of(mask)==2 || size_of(mask)==3) lists[size_of(mask)].push_back(mask);
    set<int> reps;
    for (int code=0;code<(1<<15);++code) {
        Graph g=decode(code);
        if (admissible(g)) reps.insert(canonical(g));
    }
    for (int code : reps) {
        Graph g=decode(code);
        bool found=false;
        for (int size=0;size<=n && !found;++size)
            for (unsigned selected=0;selected<64 && !found;++selected) if (size_of(selected)==size) {
                Graph data{};
                if (test(g,selected,data,0)) {
                    cout << code << ' ' << size << ' ' << selected << endl;
                    found=true;
                }
            }
        assert(found);
    }
}
