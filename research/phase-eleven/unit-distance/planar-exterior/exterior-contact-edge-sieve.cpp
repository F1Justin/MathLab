// Modular candidates for every exterior-exterior or exterior-module unit edge.

#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

constexpr std::int64_t PRIME=2147483647;
struct Image { std::int64_t first,second; };

bool possible(Image a,Image b,std::int64_t target) {
    if (a.first<0 || b.first<0) return true;
    std::int64_t residue=(a.first-b.first)*(a.second-b.second)%PRIME;
    return (residue<0 ? residue+PRIME : residue)==target;
}

int main(int argc,char** argv) {
    assert(argc==3);
    std::ifstream input(argv[1]);
    int inside,outside;
    std::int64_t target;
    input>>inside>>outside>>target;
    assert(input && inside>=0 && outside>=0 && 0<=target && target<PRIME);
    std::vector<Image> points(inside+outside);
    for (auto& point : points) {
        input>>point.first>>point.second;
        assert(input && -1<=point.first && point.first<PRIME && -1<=point.second && point.second<PRIME);
        assert((point.first<0)==(point.second<0));
    }

    std::ofstream out(argv[2]);
    assert(out);
    int mixed=0,external=0;
    for (int x=inside;x<inside+outside;++x) {
        for (int y=0;y<inside;++y) if (possible(points[x],points[y],target)) {
            out<<x<<' '<<y<<'\n';
            ++mixed;
        }
        for (int y=inside;y<x;++y) if (possible(points[x],points[y],target)) {
            out<<x<<' '<<y<<'\n';
            ++external;
        }
    }
    assert(out);
    std::cout<<mixed<<" modular mixed pair candidates\n"
             <<external<<" modular exterior pair candidates\n";
}
