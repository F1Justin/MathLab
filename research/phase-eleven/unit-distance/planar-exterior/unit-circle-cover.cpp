// Exact fixed-point interval cover for all old pairs' circle intersections.

#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <tuple>
#include <vector>

using I = std::int64_t;
using W = __int128_t;
using UW = __uint128_t;
constexpr I SCALE = I{1} << 30;
constexpr I TILE = SCALE/2048;
constexpr W RADIUS_SQUARED = W{4}*SCALE*SCALE;

struct Span { I lo,hi; };
struct BigSpan { W lo,hi; };
struct Box { Span x,y; };

I floor_div(W a, I b) {
    assert(b>0);
    return static_cast<I>(a/b - (a%b < 0));
}

I ceil_div(W a, I b) {
    return -floor_div(-a,b);
}

Span diff(Span a, Span b) {
    return {a.lo-b.hi,a.hi-b.lo};
}

BigSpan squared(Span d) {
    W a = W{d.lo}*d.lo, b = W{d.hi}*d.hi;
    return {d.lo<=0 && d.hi>=0 ? 0 : std::min(a,b),std::max(a,b)};
}

BigSpan multiply(Span a, Span b) {
    auto ends = std::minmax({W{a.lo}*b.lo,W{a.lo}*b.hi,W{a.hi}*b.lo,W{a.hi}*b.hi});
    return {ends.first,ends.second};
}

I isqrt(W value) {
    assert(value>=0);
    auto x = static_cast<I>(std::sqrt(static_cast<long double>(value)));
    while (W{x+1}*(x+1) <= value) ++x;
    while (W{x}*x > value) --x;
    return x;
}

Box read_box(std::istream& input) {
    Box b;
    input >> b.x.lo >> b.x.hi >> b.y.lo >> b.y.hi;
    assert(input);
    for (Span axis : {b.x,b.y}) {
        assert(-1024*SCALE<=axis.lo && axis.lo<=axis.hi && axis.hi<=1024*SCALE);
    }
    return b;
}

template<class Add>
void visit(Box p, Add add) {
    I a = floor_div(p.x.lo,TILE), b = floor_div(p.x.hi,TILE);
    I c = floor_div(p.y.lo,TILE), d = floor_div(p.y.hi,TILE);
    assert(b-a<=8 && d-c<=8);
    assert(a>=std::numeric_limits<int>::min() && b<=std::numeric_limits<int>::max());
    assert(c>=std::numeric_limits<int>::min() && d<=std::numeric_limits<int>::max());
    for (I x=a;x<=b;++x) for (I y=c;y<=d;++y) {
        add(static_cast<int>(x),static_cast<int>(y));
    }
}

struct PairCell {
    int x,y, pair;
    auto key() const { return std::tie(x,y,pair); }
    bool operator<(const PairCell& other) const { return key()<other.key(); }
    bool operator==(const PairCell& other) const { return key()==other.key(); }
};

int main(int argc, char** argv) {
    assert(argc==4);
    const int minimum=std::stoi(argv[3]);
    std::ifstream input(argv[1]);
    assert(input);
    int n,known;
    input >> n >> known;
    assert(n>0 && known>=0 && minimum>=3 && minimum<=n && n<10000);
    const int necessary = minimum*(minimum-1)/2;
    std::vector<Box> old;
    for (int j=0;j<n;++j) old.push_back(read_box(input));
    std::vector<bool> covered(n*n,false);
    int removed=0;
    for (int j=0;j<known;++j) {
        int count;
        input >> count;
        assert(input && 2<=count && count<=n);
        std::vector<int> neighbors(count);
        for (int& k:neighbors) {
            input >> k;
            assert(k>=0 && k<n);
        }
        assert(std::is_sorted(neighbors.begin(),neighbors.end()) &&
               std::adjacent_find(neighbors.begin(),neighbors.end())==neighbors.end());
        for (int a=0;a<count;++a) for (int b=a+1;b<count;++b) {
            int key=n*neighbors[a]+neighbors[b];
            removed += !covered[key];
            covered[key] = true;
        }
    }
    assert(input);
    std::vector<PairCell> records;
    long long live_pairs=0;
    for (int u=0;u<n;++u) for (int v=u+1;v<n;++v) {
        const int pair=u*n+v;
        // When either circle intersection y belongs to the module, its
        // opposite p+q-y does too. Both are irrelevant to exterior centers.
        if (covered[pair]) continue;
        const Box p=old[u],q=old[v];
        Span dx=diff(q.x,p.x),dy=diff(q.y,p.y);
        BigSpan sx=squared(dx),sy=squared(dy);
        W low=sx.lo+sy.lo,high=sx.hi+sy.hi;
        if (low>RADIUS_SQUARED) continue;
        assert(low>0);
        ++live_pairs;
        I low_factor= high>=RADIUS_SQUARED ? 0 :
            isqrt((RADIUS_SQUARED-high)*SCALE*SCALE/high);
        I high_factor=1+isqrt((RADIUS_SQUARED-low)*SCALE*SCALE/low);
        BigSpan ax=multiply(dy,{low_factor,high_factor});
        BigSpan ay=multiply(dx,{low_factor,high_factor});
        W x0=W{p.x.lo+q.x.lo}*SCALE,x1=W{p.x.hi+q.x.hi}*SCALE;
        W y0=W{p.y.lo+q.y.lo}*SCALE,y1=W{p.y.hi+q.y.hi}*SCALE;
        Box left{{floor_div(x0-ax.hi,2*SCALE),ceil_div(x1-ax.lo,2*SCALE)},
                 {floor_div(y0+ay.lo,2*SCALE),ceil_div(y1+ay.hi,2*SCALE)}};
        Box right{{floor_div(x0+ax.lo,2*SCALE),ceil_div(x1+ax.hi,2*SCALE)},
                  {floor_div(y0-ay.hi,2*SCALE),ceil_div(y1-ay.lo,2*SCALE)}};
        visit(left,[&](int a,int b){records.push_back({a,b,pair});});
        visit(right,[&](int a,int b){records.push_back({a,b,pair});});
    }
    std::sort(records.begin(),records.end());
    records.erase(std::unique(records.begin(),records.end()),records.end());
    std::ofstream result(argv[2]);
    assert(result);
    result << n << ' ' << minimum << '\n';
    int unresolved=0;
    for (auto first=records.begin();first!=records.end();) {
        auto last=first+1;
        while (last!=records.end() && last->x==first->x && last->y==first->y) ++last;
        if (last-first>=necessary) {
            ++unresolved;
            result << first->x << ' ' << first->y;
            for (auto it=first;it!=last;++it) result << ' ' << it->pair;
            result << '\n';
        }
        first=last;
    }
    assert(result);
    std::cout << "Old pairs with two module intersections (counting tangency once): " << removed
              << "\nUncovered old pairs with possible intersections: " << live_pairs
              << "\nUnique pair/cell incidences: " << records.size()
              << "\nCells still requiring exact reconstruction: " << unresolved << '\n';
}
