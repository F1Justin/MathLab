#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Int = std::int64_t;
using Wide = __int128;
constexpr int N = 15;
constexpr int P[N] = {3,7,11,13,17,19,23,29,31,37,41,43,47,53,59};
constexpr Int S = 1000000000;
constexpr Int GOAL = 261417073;
constexpr int ALL = 1 << N;
struct Label { Int d; int sup; Int other=S; };
using Set = std::array<Int,N>;
using Pairs = std::array<Set,N>;

Label join(Label a, Label b) {
    Wide l = static_cast<Wide>(a.d/std::gcd(a.d,b.d))*b.d;
    // Once larger than every cap, the rounded upper bound is one unit.
    if (l>INT64_MAX) l=INT64_MAX;
    return {static_cast<Int>(l), a.sup|b.sup,std::min(a.other,b.other)};
}

struct Search {
    int n, real, limit;
    std::vector<int> sizes;
    std::array<Int,ALL> cap{};
    std::array<Label,N> item{};
    Set value{}, partial{}, prime{}, cost{}, branch{};
    std::array<int,N> partner{};
    Pairs pair{};
    std::array<int,4> blocks{};
    Int ideals=0, first=0, second=0, partitions=0, final=0;
    bool stop=false;

    explicit Search(int early) : limit(early) {
        if(early<0) throw std::logic_error("bad counts");
        cap[0]=S;
        for(int i=0;i<N;++i) {
            Int c;
            if(!(std::cin>>c>>prime[i]>>branch[i]) || c<S || c>2*S ||
               prime[i]<=0 || prime[i]>S || branch[i]<=0 || branch[i]>S)
                throw std::logic_error("bad density bound");
            for (int m=0;m<(1<<i);++m)
                cap[m|(1<<i)]=static_cast<Int>((static_cast<Wide>(cap[m])*c+S-1)/S);
        }
    }

    Int wt(Label a) const { return std::min(a.other,1+(cap[a.sup]-1)/a.d); }

    // A set of at most three fixed labels still has to meet each remaining group.
    bool enough(const Set& upper) const {
        Int sum=0;
        for(int j=0;j<n;++j) sum+=std::min({GOAL,upper[j],cost[j]});
        return sum>=4*GOAL;
    }

    Int fee(int i,int group) const {
        if(partner[i]>=0 && !(group&(1<<partner[i]))) {
            int rank=std::countr_zero(static_cast<unsigned>(item[i].sup^1));
            return std::min(cost[i],branch[rank]);
        }
        return cost[i];
    }

    Int bound(Label base,int needed) const {
        Int result=wt(base);
        for(int todo=needed;todo;todo&=todo-1){
            int g=std::countr_zero(static_cast<unsigned>(todo));
            Int sum=0;
            for(int mask=blocks[g];mask && sum<result;mask&=mask-1){
                int i=std::countr_zero(static_cast<unsigned>(mask));
                Int b=bound(join(base,item[i]),needed^(1<<g));
                // Only at the root can we absorb a subset of prime labels.
                sum+=needed==15?std::min(fee(i,blocks[g]),b):b;
            }
            result=std::min(result,sum);
        }
        return result;
    }

    void check() {
        ++partitions;
        Int total=bound({1,0},15);
        if(total<GOAL) return;
        ++final;
        if(final<=8){
            std::cout<<"survives "<<total;
            for(int group:blocks){
                std::cout<<" |";
                for(int i=0;i<n;++i) if(group>>i&1) std::cout<<' '<<(i<real?item[i].d:-sizes[i-real]);
            }
            std::cout<<std::endl;
        }
        if(limit && final>=limit) stop=true;
    }

    void partition(int level, int remaining, int minimum, const Set& scores) {
        int count=std::popcount(static_cast<unsigned>(remaining));
        if(level==3){
            if(count==minimum && remaining<=blocks[2]) return;
            blocks[3]=remaining;
            check();
            return;
        }
        int k=3-level;
        for(int size=minimum;size<=count/(k+1);++size) {
            // Enumerate each subset of the given size in compressed coordinates.
            for(int code=(1<<size)-1; code<(1<<count);) {
                int rem=remaining, chosen=0;
                Int mass=0;
                for(int pattern=code; pattern; pattern>>=1, rem&=rem-1) if(pattern&1) {
                    int pos=std::countr_zero(static_cast<unsigned>(rem));
                    chosen|=1<<pos;
                    mass+=std::min(cost[pos],scores[pos]);
                }
                int low=code&-code, nxt=code+low;
                code=nxt+(((nxt^code)/low)>>2);
                if(mass<GOAL || (level && size==minimum && chosen<=blocks[level-1])) continue;
                mass=0;
                for(int part=chosen;part;part&=part-1){
                    int i=std::countr_zero(static_cast<unsigned>(part));
                    mass+=std::min(fee(i,chosen),scores[i]);
                }
                if(mass<GOAL) continue;
                int rest=remaining^chosen;
                Set next{};
                Int sum=0;
                for(int left=rest;left;left&=left-1) {
                    int j=std::countr_zero(static_cast<unsigned>(left));
                    Int col=0;
                    for(int picked=chosen;picked;picked&=picked-1)
                        col+=pair[j][std::countr_zero(static_cast<unsigned>(picked))];
                    next[j]=std::min(scores[j],col);
                    if(k>1) {
                        Int others=0;
                        for(int free=rest;free;free&=free-1)
                            others+=pair[j][std::countr_zero(static_cast<unsigned>(free))];
                        next[j]=std::min(next[j],(others+k-2)/(k-1));
                    }
                    sum+=std::min({GOAL,next[j],cost[j]});
                }
                if(sum<k*GOAL) continue;
                blocks[level]=chosen;
                partition(level+1,rest,size,next);
                if(stop) return;
            }
        }
    }

    void evaluate() {
        ++ideals;
        if(!enough(value)) return;
        Set upper{};
        for(int i=0;i<n;++i) upper[i]=std::min(value[i],(partial[i]+2)/3);
        if(!enough(upper)) return;
        ++first;
        Pairs original=pair;
        for(int i=0;i<n;++i) for(int j=0;j<i;++j) {
            Label l=join(item[i],item[j]);
            Int total=0;
            for(int k=0;k<n && total<2*pair[i][j];++k)
                if(k!=i && k!=j) total+=wt(join(l,item[k]));
            pair[i][j]=pair[j][i]=std::min(pair[i][j],(total+1)/2);
        }
        for(int i=0;i<n;++i)
            upper[i]=std::min(upper[i],(std::accumulate(pair[i].begin(),pair[i].begin()+n,Int{})+2)/3);
        if(enough(upper)) {
            ++second;
            partition(0,(1<<n)-1,1,upper);
        }
        pair=original;
    }

    bool contains(Int d,int size) const {
        if(d==1) return true;
        for(int i=size-1;i>=0 && item[i].d>=d;--i) if(item[i].d==d) return true;
        return false;
    }

    void add(int count,int primes,Label label) {
        if(count<0 || count>=N) throw std::logic_error("too many labels");
        item[count]=label;
        value[count]=wt(label);
        int rank=std::countr_zero(static_cast<unsigned>(label.sup));
        cost[count]=(label.sup && P[rank]==label.d)?prime[rank]:value[count];
        partner[count]=-1;
        if((label.sup&1) && std::popcount(static_cast<unsigned>(label.sup))==2){
            int high=std::countr_zero(static_cast<unsigned>(label.sup^1));
            if(label.d==3*P[high])
                for(int i=0;i<count;++i) if(item[i].d==P[high]) partner[count]=i;
        }
        partial[count]=0;
        for(int i=0;i<count;++i) {
            Int s=wt(join(item[i],label));
            pair[i][count]=pair[count][i]=s;
            partial[i]+=s;
            partial[count]+=s;
        }
        if(count+1==n) evaluate();
        else if(count+1<real) generate(count+1,primes);
        else {
            int t=sizes[count+1-real];
            Int cap=t==5?(S+20)/21:t==6?(S+6)/7:t==7?(2*S+8)/9:S/4;
            add(count+1,primes,{1,0,cap});
        }
        for(int i=0;i<count;++i) partial[i]-=pair[count][i];
    }

    void generate(int count,int primes) {
        if(stop) return;
        Int last=count?item[count-1].d:1;
        if(primes<0 || primes>=N) throw std::logic_error("too many primes");
        if(P[primes]>last) add(count,primes+1,{P[primes],1<<primes});
        for(int i=0;i<count && !stop;++i) {
            int low=std::countr_zero(static_cast<unsigned>(item[i].sup));
            for(int q=0;q<=low && !stop;++q) {
                Wide tmp=static_cast<Wide>(item[i].d)*P[q];
                if(tmp<=last) continue;
                if(tmp>INT64_MAX) throw std::logic_error("candidate overflow");
                Int d=static_cast<Int>(tmp);
                bool valid=true;
                for(int mask=item[i].sup&~(1<<q);mask;mask&=mask-1)
                    if(!contains(d/P[std::countr_zero(static_cast<unsigned>(mask))],count)) {
                        valid=false;
                        break;
                    }
                if(valid) add(count,primes,{d,item[i].sup|(1<<q)});
            }
        }
    }
    bool run(int total,std::vector<int> deep) {
        sizes=deep;
        real=total-1-std::accumulate(deep.begin(),deep.end(),0);
        n=real+static_cast<int>(deep.size());
        if(n<4) return true;
        if(n>N || real<1) throw std::logic_error("bad number of labels");
        ideals=first=second=partitions=final=0;
        stop=false;
        generate(0,0);
        std::cout<<"size "<<total<<" nested";
        for(int t:deep) std::cout<<' '<<t;
        std::cout<<" threshold "<<GOAL<<" ideals "<<ideals
                 <<" pair bound "<<first<<" triple bound "<<second
                 <<" tested "<<partitions<<" remaining "<<final
                 <<" complete "<<!stop<<std::endl;
        return final==0;
    }
};
}

int main(int argc,char** argv){
    if(argc<2 || argc>3) return 2;
    int total=std::stoi(argv[1]);
    if(total<5 || total>N+1) return 2;
    Search proof(argc==3?std::stoi(argv[2]):0);
    if(!proof.run(total,{})) return 1;
    for(int a=5;a<=std::min(10,total);++a){
        if(!proof.run(total,{a})) return 1;
        for(int b=a;b<=10 && a+b<=total;++b)
            if(!proof.run(total,{a,b})) return 1;
    }
}
