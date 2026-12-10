// Classify the seven-point candidates and test lists of size three.

#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <unordered_set>
#include <utility>
#include <vector>

constexpr int ORDER=7;
using Graph=std::array<unsigned,ORDER>;
using Pairs=std::array<std::pair<int,int>,21>;

int pop(unsigned mask) { return __builtin_popcount(mask); }
int least(unsigned mask) { return __builtin_ctz(mask); }

bool admissible(const Graph& graph) {
    for (int i=0;i<ORDER;++i) {
        const unsigned neighbors=graph[i];
        if (pop(neighbors)<3 || pop(neighbors)==5) return false;
        for (int j=0;j<i;++j) {
            if (pop(neighbors & graph[j])>2) return false;
        }
        unsigned pending=neighbors;
        while (pending) {
            unsigned boundary=pending & -pending;
            unsigned visited=0;
            bool has_path_end=false;
            while (boundary) {
                unsigned bit=boundary & -boundary;
                boundary^=bit;
                visited|=bit;
                unsigned onward=neighbors & graph[least(bit)];
                const int degree=pop(onward);
                if (degree>2) return false;
                has_path_end|=degree<2;
                boundary|=onward & ~visited;
            }
            if (!has_path_end && pop(visited)!=6) return false;
            pending&=~visited;
        }
    }
    return true;
}

bool list_colour(const Graph& graph,Graph& options,unsigned remaining) {
    if (!remaining) return true;
    int fewest=6,site=-1;
    for (int i=0;i<ORDER;++i) if (remaining & (1u<<i)) {
        const int size=pop(options[i]);
        if (!size) return false;
        if (size<fewest) {
            fewest=size;
            site=i;
        }
    }
    remaining^=1u<<site;
    for (unsigned choices=options[site];choices;choices&=choices-1) {
        unsigned color=choices & -choices;
        unsigned adjacent=graph[site] & remaining;
        unsigned altered=0;
        while (adjacent) {
            unsigned bit=adjacent & -adjacent;
            adjacent^=bit;
            unsigned& other=options[least(bit)];
            if (other & color) {
                other^=color;
                altered|=bit;
            }
        }
        bool success=list_colour(graph,options,remaining);
        while (altered) {
            unsigned bit=altered & -altered;
            altered^=bit;
            options[least(bit)]^=color;
        }
        if (success) return true;
    }
    return false;
}

int failing_lists(const Graph& graph) {
    std::vector<unsigned> masks;
    for (unsigned set=0;set<32;++set) if (pop(set)==3) masks.push_back(set);
    assert(masks.size()==10);
    int failures=0;
    for (int assignment=0;assignment<1000000;++assignment) {
        Graph lists{};
        lists[0]=7;
        int rest=assignment;
        for (int i=1;i<ORDER;++i) {
            lists[i]=masks[rest%10];
            rest/=10;
        }
        if (!list_colour(graph,lists,127)) {
            ++failures;
            assert(std::all_of(lists.begin(),lists.end(),[](unsigned mask){return mask==7;}));
        }
    }
    return failures;
}

int main() {
    Pairs edges{};
    int index[ORDER][ORDER]{};
    int count=0;
    for (int i=0;i<ORDER;++i) for (int j=i+1;j<ORDER;++j) {
        index[i][j]=index[j][i]=count;
        edges[count++]={i,j};
    }
    assert(count==21);
    std::unordered_set<unsigned> represented;
    std::vector<unsigned> obstructing;
    int labeled=0,classes=0;
    for (unsigned mask=0;mask<(1u<<21);++mask) {
        if (pop(mask)<11) continue;
        Graph graph{};
        for (int k=0;k<21;++k) if (mask & (1u<<k)) {
            auto [a,b]=edges[k];
            graph[a]|=1u<<b;
            graph[b]|=1u<<a;
        }
        if (!admissible(graph)) continue;
        ++labeled;
        if (represented.count(mask)) continue;
        ++classes;
        const int failures=failing_lists(graph);
        std::cout<<mask<<" lists "<<failures<<" edges";
        for (auto [a,b] : edges) if (graph[a] & (1u<<b)) std::cout<<' '<<a<<b;
        std::cout<<'\n';
        if (failures) obstructing.push_back(mask);
        std::array<int,ORDER> relabel{0,1,2,3,4,5,6};
        do {
            unsigned other=0;
            for (auto [a,b] : edges) if (graph[a] & (1u<<b)) {
                other|=1u<<index[relabel[a]][relabel[b]];
            }
            represented.insert(other);
        } while (std::next_permutation(relabel.begin(),relabel.end()));
    }
    assert(labeled==8190 && classes==6);
    assert((obstructing==std::vector<unsigned>{122616,378106,380278}));
    std::cout<<labeled<<" labeled graphs, "<<classes<<" classes\n";
}
