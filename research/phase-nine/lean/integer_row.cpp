// Integer-only validation of the original threshold-nine row at -60293/125000.
// Compile with a C++17 compiler and GMP's C++ bindings.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
#include <vector>

struct Box { mpz_class lo,hi; };
struct Row { unsigned exponent=0; std::vector<Box> c; };

static Box plus(const Box& a,const Box& b) { return {a.lo+b.lo,a.hi+b.hi}; }

static Box mark(const Box& a) {
    Box b{-60293*a.hi,-60293*a.lo};
    mpz_fdiv_q_ui(b.lo.get_mpz_t(),b.lo.get_mpz_t(),125000);
    mpz_cdiv_q_ui(b.hi.get_mpz_t(),b.hi.get_mpz_t(),125000);
    return b;
}

int main(int argc,char** argv) {
    std::ifstream group("/proc/self/cgroup");
    std::string membership;
    std::getline(group,membership);
    if (membership.find("/mathlab-phase-nine.service") == std::string::npos) {
        std::cerr << "Use the Kanako research worker to run the full integer recurrence.\n";
        return 78;
    }
    unsigned target=argc>1 ? std::stoul(argv[1]) : 18420;
    unsigned precision=argc>2 ? std::stoul(argv[2]) : 3600;
    if (target>18420 || precision>30000) throw std::invalid_argument("row/precision out of range");
    std::array<Row,10> ring;
    ring[0].c.push_back({1,1});
    mpz_class fact=1,leading;
    for (unsigned m=0;m<target;++m) {
        auto& out=ring[(m+1)%10];
        fact*=m+1;
        long raw=static_cast<long>(mpz_sizeinbase(fact.get_mpz_t(),2))-3L*(m+1)-precision;
        // Taking a maximum also covers the initial decreasing part of bitlength(n!)-3n.
        out.exponent=std::max(ring[m%10].exponent,static_cast<unsigned>(std::max(0L,raw)));
        unsigned lag=std::min(m,8u), base=ring[(m-lag)%10].exponent;
        unsigned shift=out.exponent-base;
        std::array<mpz_class,9> weights;
        for (unsigned h=0;h<=lag;++h) {
            mpz_bin_uiui(weights[h].get_mpz_t(),m,h);
            weights[h]<<=(ring[(m-h)%10].exponent-base);
        }
        out.c.resize((m+1)/9+1);
        for (size_t k=0;k<out.c.size();++k) {
            Box& v=out.c[k];
            v.lo=0; v.hi=0;
            if(k<ring[m%10].c.size()) {
                auto& prev=ring[m%10].c[k];
                leading=weights[0]*(k+1);
                mpz_mul(v.lo.get_mpz_t(),prev.lo.get_mpz_t(),leading.get_mpz_t());
                mpz_mul(v.hi.get_mpz_t(),prev.hi.get_mpz_t(),leading.get_mpz_t());
            }
            for (unsigned h=1;h<=lag;++h) {
                const auto& r=ring[(m-h)%10].c;
                if(h==8 && k==0) continue;
                size_t index=(h==8 ? k-1 : k);
                if(index>=r.size()) continue;
                const auto& a=r[index];
                mpz_addmul(v.lo.get_mpz_t(),a.lo.get_mpz_t(),weights[h].get_mpz_t());
                mpz_addmul(v.hi.get_mpz_t(),a.hi.get_mpz_t(),weights[h].get_mpz_t());
            }
            mpz_fdiv_q_2exp(v.lo.get_mpz_t(),v.lo.get_mpz_t(),shift);
            mpz_cdiv_q_2exp(v.hi.get_mpz_t(),v.hi.get_mpz_t(),shift);
        }
    }
    const auto& row=ring[target%10];
    Box p{0,0},d{0,0},h{0,0};
    for (auto k=row.c.size();k--;){
        h=plus(plus(d,d),mark(h));
        d=plus(p,mark(d));
        p=plus(row.c[k],mark(p));
    }
    mpz_class dabs=std::max(mpz_class(abs(d.lo)),mpz_class(abs(d.hi)));
    bool negative=p.hi<0 && h.hi<0;
    mpz_class ratio=0;
    bool strict=false;
    if(negative) {
        mpz_class num=1000000*dabs*dabs, den=p.hi*h.hi;
        mpz_cdiv_q(ratio.get_mpz_t(),num.get_mpz_t(),den.get_mpz_t());
        strict=(num < 38162*den);
    }
    std::cout<<"{\"row\":"<<target<<",\"degree\":"<<row.c.size()-1
             <<",\"precision\":"<<precision<<",\"row_exponent\":"<<row.exponent
             <<",\"p_and_h_negative\":"<<(negative?"true":"false")
             <<",\"laguerre_ratio_upper_millionths\":"<<ratio
             <<",\"jet_boxes\":[[\""<<p.lo<<"\",\""<<p.hi<<"\"],[\""<<d.lo<<"\",\""<<d.hi
             <<"\"],[\""<<h.lo<<"\",\""<<h.hi<<"\"]]}\n";
    if(target==18420 && !strict) return 1;
}
