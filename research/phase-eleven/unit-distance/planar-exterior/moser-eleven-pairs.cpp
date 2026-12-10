// Find old pairs with squared distance congruent to 0 or 4 at a prime over 11.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

using Row = std::array<int,6>;
constexpr int P=11;
constexpr Row one{1,0,0,0,0,0};
constexpr Row zeta{0,1,0,0,0,0};
constexpr Row omega{0,0,0,1,0,0};
constexpr int z[5][3]={{1,0,0},{0,1,0},{0,0,1},{1,7,6},{6,10,10}};
constexpr int w[3][2]={{1,0},{0,1},{10,10}};

int mod(std::int64_t x) {
    int r=x%P;
    return r<0?r+P:r;
}

int coefficient(const Row& a,const Row& b,int k) {
    int result=0;
    for (int i=0;i<6;++i) for (int j=0;j<6;++j) {
        result+=a[i]*b[j]*z[i%3+j%3][k%3]*w[i/3+j/3][k/3];
    }
    return mod(result);
}

Row product(const Row& a,const Row& b) {
    Row r{};
    for (int k=0;k<6;++k) r[k]=coefficient(a,b,k);
    return r;
}

Row power(Row a,int k) {
    Row r=one;
    while (k) {
        if (k%2) r=product(r,a);
        k/=2;
        if (k) a=product(a,a);
    }
    return r;
}

Row difference(const Row& a,const Row& b) {
    Row r{};
    for (int k=0;k<6;++k) r[k]=mod(a[k]-b[k]);
    return r;
}

int main(int argc,char** argv) {
    assert(argc==3);
    for (int a=0;a<P;++a) assert(mod(a*a*a+5*a*a+4*a-1)!=0);
    // The resulting cubic field has no third root of unity besides 1.
    assert((P*P*P-1)%3!=0);
    assert(zeta!=one && power(zeta,7)==one);
    assert(omega!=one && power(omega,3)==one);
    const Row negative_one{10,0,0,0,0,0};
    const Row xi=product(negative_one,product(power(zeta,6),power(omega,2)));
    const Row xi_inv=power(xi,41);
    assert(power(xi,42)==one);
    for (int f : {2,3,7}) assert(power(xi,42/f)!=one);
    std::array<Row,12> images,inv_images;
    for (int i=0;i<12;++i) {
        images[i]=power(xi,i);
        inv_images[i]=power(xi_inv,i);
    }

    std::ifstream input(argv[1]);
    int n,scale;
    input>>n>>scale;
    assert(input && n>0 && scale>0 && scale%P);
    std::vector<Row> first(n),second(n);
    for (int i=0;i<n;++i) {
        for (int j=0;j<12;++j) {
            std::int64_t raw;
            input>>raw;
            assert(input);
            int c=mod(raw);
            for (int k=0;k<6;++k) {
                first[i][k]+=c*images[j][k];
                second[i][k]+=c*inv_images[j][k];
            }
        }
        for (int k=0;k<6;++k) {
            first[i][k]=mod(first[i][k]);
            second[i][k]=mod(second[i][k]);
        }
    }
    const Row zero{};
    const int four=mod(4LL*scale*scale);
    std::ofstream out(argv[2]);
    assert(out);
    int zero_count=0,four_count=0;
    for (int u=0;u<n;++u) for (int v=u+1;v<n;++v) {
        Row a=difference(first[u],first[v]), b=difference(second[u],second[v]);
        if (a==zero || b==zero) {
            ++zero_count;
            out<<u<<' '<<v<<" 0\n";
        } else {
            bool match=true;
            for (int k=5;k>0;--k) {
                if (coefficient(a,b,k)!=0) {match=false;break;}
            }
            if (match && coefficient(a,b,0)==four) {
                ++four_count;
                out<<u<<' '<<v<<" 4\n";
            }
        }
    }
    assert(out);
    std::cout<<"Pairs at residue 0: "<<zero_count<<'\n'
             <<"Pairs at residue 4: "<<four_count<<'\n';
}
