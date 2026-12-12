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

    struct Conditions {
        std::array<int,N> incompatible{};
        int omit=0;
    };
    // Subset weights depend on the ideal, independent of the subsequent split.
    std::array<Int,ALL> seen{}, weight{};
    std::array<Label,ALL> combined{};
    Int serial=0, initial=0;
    Int subset(int mask) {
        if(mask==0) return S;
        if(seen[mask]!=serial) {
            int i=std::countr_zero(static_cast<unsigned>(mask)), prev=mask&(mask-1);
            if(prev) {
                subset(prev);
                combined[mask]=join(combined[prev],item[i]);
            } else combined[mask]=item[i];
            seen[mask]=serial;
            weight[mask]=wt(combined[mask]);
        }
        return weight[mask];
    }

    Int root_fee(int i,int group) const {
        Int b=fee(i,group);
        int rank=std::countr_zero(static_cast<unsigned>(item[i].sup));
        if(blocks[0]==1 && rank>0 && rank<N && P[rank]==item[i].d)
            b=std::min(branch[rank],b);
        return b;
    }

    // When charging a common residue class externally, do not reuse any fees.
    Int bound(int fixed,int needed,int ruled,const Conditions& cond,Int ceiling) {
        Int result=std::min(ceiling,subset(fixed));
        for(int todo=needed;todo && result;todo&=todo-1){
            int g=std::countr_zero(static_cast<unsigned>(todo));
            Int sum=0;
            for(int mask=blocks[g]&~ruled;mask && sum<result;mask&=mask-1){
                int i=std::countr_zero(static_cast<unsigned>(mask));
                Int b=needed==15 && !cond.omit ? root_fee(i,blocks[g]) : S;
                sum+=bound(fixed|(1<<i),needed^(1<<g),ruled|cond.incompatible[i],
                           cond,std::min(result-sum,b));
            }
            result=std::min(result,sum);
        }
        return result;
    }

    bool possible(const Conditions& cond,Int charge=0) {
        if(charge>=GOAL) return true;
        return bound(0,15,cond.omit,cond,GOAL-charge)>=GOAL-charge;
    }

    // For each prime, partition its labels by their prescribed residue.
    bool split(int rank, int rest, const Conditions& cond){
        if(!rest) {
            for(++rank;rank<N;++rank) {
                if(rank==0 && blocks[0]==1) continue;
                for(int i=0;i<real;++i) if(item[i].sup>>rank&1) rest|=1<<i;
                if(rest&(rest-1)) break;
                rest=0;
            }
            if(!rest) return true;
        }
        int first=rest&-rest, other=rest^first;
        for(int ones=other;;ones=(ones-1)&other){
            int same=ones|first, diff=rest^same;
            Conditions child=cond;
            for(int m=same;m;m&=m-1)
                child.incompatible[std::countr_zero(static_cast<unsigned>(m))]|=diff;
            for(int m=diff;m;m&=m-1)
                child.incompatible[std::countr_zero(static_cast<unsigned>(m))]|=same;
            bool valid=true;
            // With sixteen moduli every direct label must still cover a private point.
            for(int group:blocks) {
                int m=group&same;
                if(m && (m&(m-1))) {
                    int i=std::countr_zero(static_cast<unsigned>(m));
                    if(item[i].d==P[rank] || (blocks[0]==1 && item[i].d==3*P[rank]))
                        valid=false;
                }
                for(int i=0;i<real && valid;++i)
                    if(!(group&~child.incompatible[i])) valid=false;
            }
            if(valid && diff) valid=possible(child);
            if(valid && rank>0) {
                Conditions removed=child;
                removed.omit=same;
                Int charge=prime[rank];
                if(blocks[0]==1) charge=std::min(charge,branch[rank]);
                valid=possible(removed,charge);
            }
            if(valid && split(rank,diff,child)) return true;
            if(!ones) break;
        }
        return false;
    }

    void check() {
        ++partitions;
        Conditions empty;
        if(!possible(empty)) return;
        ++initial;
        if(!split(-1,0,empty)) return;
        ++final;
        if(final<=12){
            std::cout<<"survives";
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
        if(ideals%5000000==0)
            std::cerr<<"at "<<ideals<<" ideals, "<<partitions<<" tested, "<<initial
                     <<" before residue constraints, "<<final<<" after"<<std::endl;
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
            ++serial;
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
            Int cap=t==5?(S+20)/21:t<=7?(S+6)/7:t==8?(2*S+8)/9:S/4;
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
        ideals=first=second=partitions=initial=final=0;
        stop=false;
        generate(0,0);
        std::cout<<"size "<<total<<" nested";
        for(int t:deep) std::cout<<' '<<t;
        std::cout<<" threshold "<<GOAL<<" ideals "<<ideals
                 <<" pair bound "<<first<<" triple bound "<<second
                 <<" tested "<<partitions<<" initial "<<initial<<" remaining "<<final
                 <<" complete "<<!stop<<std::endl;
        return final==0;
    }
};
}

int main(int argc,char** argv){
    if(argc<2 || argc>3) return 2;
    int total=std::stoi(argv[1]);
    if(total!=N+1) return 2;
    static Search proof(argc==3?std::stoi(argv[2]):0);
    if(!proof.run(total,{})) return 1;
    for(int a=5;a<=std::min(10,total);++a){
        if(!proof.run(total,{a})) return 1;
        for(int b=a;b<=10 && a+b<=total;++b)
            if(!proof.run(total,{a,b})) return 1;
    }
}
