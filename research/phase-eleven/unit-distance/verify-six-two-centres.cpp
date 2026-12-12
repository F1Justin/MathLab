// Test a stronger list condition on a superset of the realizable diamonds.
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

#ifdef NDEBUG
#error "Certificate checks require assertions"
#endif

using namespace std;
using Z = int64_t;
using Word = uint64_t;
constexpr Z P = 2147483647;
constexpr Z Unit = 343*343;
constexpr int Old = 1693, Sites = 38059, Models = 984;
constexpr int Words = (Models+63)/64;
using Palette = array<array<Word,5>, Words>;
struct Point { Z v, w; };
Z mod(Z x) {
    Z r = x % P;
    return r < 0 ? r+P : r;
}
bool length(Point a, Point b, Z squared = Unit) {
    return mod((a.v-b.v)*(a.w-b.w)) == squared;
}
Point old[Old], site[Sites];
Palette forbidden[Old], allowed[Sites];
int degree_old[Sites];
vector<int> heavy;
Word valid[Words];
Z sqrt_a, sqrt_b, inv6;
unordered_set<Word> known;
Word key(Point p) { return (Word(p.v)<<32)|Word(p.w); }

Z coordinate(Z a, Z b, Z r) {
    return mod(mod(3*(a+b)+r*(b-a))*inv6);
}
Point centre(Point a, Point b) {
    return {coordinate(a.v,b.v,sqrt_a),coordinate(a.w,b.w,sqrt_b)};
}
bool old_neighbour(Point a) {
    for (Point b : old) if (length(a,b)) return true;
    return false;
}

void read(istream &in) {
    Z prime;
    int old_n, n, m;
    assert(in >> prime >> sqrt_a >> sqrt_b >> inv6 >> old_n >> n >> m);
    assert(prime == P && old_n == Old && n == Sites && m == Models);
    assert(mod(sqrt_a*sqrt_a) == P-3 && mod(sqrt_a+sqrt_b)==0 && mod(6*inv6)==1);
    for (int j=0;j<Models;++j) valid[j/64] |= Word(1)<<(j%64);
    for (int i=0;i<Old;++i) {
        string row;
        assert(in>>old[i].v>>old[i].w>>row && int(row.size()) == Models);
        assert(old[i].v>=0 && old[i].v<P && old[i].w>=0 && old[i].w<P);
        for (int j=0;j<Models;++j) {
            int c=row[j]-'0';
            assert(0<=c && c<5);
            forbidden[i][j/64][c] |= Word(1)<<(j%64);
        }
    }
    for (int i=0;i<Sites;++i) {
        int count;
        assert(in>>site[i].v>>site[i].w>>count && count>=2 && count<=Old);
        assert(site[i].v>=0 && site[i].v<P && site[i].w>=0 && site[i].w<P);
        degree_old[i]=count;
        if (count>=3) heavy.push_back(i);
        for (int w=0;w<Words;++w) allowed[i][w].fill(valid[w]);
        while (count--) {
            int x;
            assert(in>>x && x>=0 && x<Old);
            for (int w=0;w<Words;++w) for (int c=0;c<5;++c) allowed[i][w][c]&=~forbidden[x][w][c];
        }
    }
    string extra;
    assert(!(in>>extra));
    assert(heavy.size()==11846);
}

bool equal_tips(int a,int b,int x,int y,bool touch_x,bool touch_y,bool linked) {
    for (int w=0;w<Words;++w) for (int c=0;c<5;++c) {
        Word common=allowed[a][w][c]&allowed[b][w][c];
        if (!common) continue;
        for (int d=0;d<5;++d) if (!touch_x || d!=c) {
            Word left=common&allowed[x][w][d];
            if (!left) continue;
            for (int e=0;e<5;++e) if ((!touch_y || e!=c) && (!linked || d!=e)) {
                if (left&allowed[y][w][e]) return true;
            }
        }
    }
    return false;
}

int main(int argc,char **argv) {
    assert(argc==2);
    ifstream in(argv[1]);
    assert(in);
    read(in);
    for (auto p : old) assert(known.insert(key(p)).second);
    for (auto p : site) assert(known.insert(key(p)).second);
    Z old_links=0,site_links=0;
    for (auto p : old) for (auto q : site) old_links+=length(p,q);
    for (int a=0;a<Sites;++a) for (int b=a+1;b<Sites;++b) site_links+=length(site[a],site[b]);
    Z tips=0, centres=0, leaves=0, tested=0, gaps=0;
    Z familiar=0;
    vector<array<int,4>> examples;
    vector<int> left,right;
    for (int a=0;a<Sites;++a) {
        for (int b=a+1;b<Sites;++b) {
            if (!length(site[a],site[b],3*Unit)) continue;
            ++tips;
            Point u=centre(site[a],site[b]),v=centre(site[b],site[a]);
            assert(length(u,v) && length(u,site[a]) && length(u,site[b])
                   && length(v,site[a]) && length(v,site[b]));
            if (known.count(key(u)) || known.count(key(v))) {++familiar;continue;}
            if (!old_neighbour(u) || !old_neighbour(v)) continue;
            ++centres;
            left.clear();right.clear();
            for (int t : heavy) if (t!=a && t!=b) {
                if (length(u,site[t])) left.push_back(t);
                if (length(v,site[t])) right.push_back(t);
            }
            for (int x : left) for (int y : right) if (x!=y) {
                ++leaves;
                bool xa=length(site[x],site[a]), xb=length(site[x],site[b]);
                bool ya=length(site[y],site[a]), yb=length(site[y],site[b]);
                bool linked=length(site[x],site[y]);
                if (degree_old[a]+2+xa+ya<5 || degree_old[b]+2+xb+yb<5 ||
                    degree_old[x]+1+xa+xb+linked<5 || degree_old[y]+1+ya+yb+linked<5) continue;
                ++tested;
                if (!equal_tips(a,b,x,y,xa||xb,ya||yb,linked)) {
                    ++gaps;
                    if (examples.size()<500) examples.push_back({a,b,x,y});
                }
            }
        }
        if (a%10000==9999) cerr << "tips " << tips << " tests " << tested << " gaps " << gaps << endl;
    }
    cout << "{\"positions\":" << Sites << ",\"models\":" << Models << ",\"heavy\":" << heavy.size()
         << ",\"old_links\":" << old_links << ",\"site_links\":" << site_links
         << ",\"sqrt_three_pairs\":" << tips << ",\"known_centre\":" << familiar
         << ",\"both_at_old\":" << centres
         << ",\"private_assignments\":" << leaves << ",\"tested\":" << tested << ",\"gaps\":" << gaps
         << ",\"examples\":[";
    for (size_t t=0;t<examples.size();++t) {
        auto e=examples[t];
        if (t) cout << ',';
        cout << '[' << e[0] << ',' << e[1] << ',' << e[2] << ',' << e[3] << ']';
    }
    cout << "]}" << endl;
}
