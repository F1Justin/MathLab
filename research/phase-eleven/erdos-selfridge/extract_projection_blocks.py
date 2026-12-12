"""Emit the enumeration part of the sixteen-term residue comparison."""
from pathlib import Path


def main():
    s=Path('verify_projection_residues.cpp').read_text()
    s=s.replace('#include <iostream>', '#include <iostream>\n#include <fstream>')
    s=s.replace('    explicit Search(int early) : limit(early) {','''    static constexpr int cutoff=2048;
    std::array<std::array<Int,N+1>,cutoff+1> remaining{};
    std::ofstream candidates{"candidates.txt"};
    Int omitted=0;

    void tail_table() {
        // Every normalized label is odd and has at most four distinct primes.
        // Above the cutoff its cap is at most 16*S/(cutoff+1).
        std::array<Int,N> top;
        top.fill(1+(16*S-1)/(cutoff+1));
        for(int last=cutoff;last>=1;--last){
            std::partial_sum(top.begin(),top.end(),remaining[last].begin()+1);
            int d=last,mask=0;
            for(int i=0;i<N;++i) if(d%P[i]==0) {
                mask|=1<<i;
                while(d%P[i]==0) d/=P[i];
            }
            if(d!=1 || mask==0) continue;
            int rank=std::countr_zero(static_cast<unsigned>(mask));
            Int k=P[rank]==last ? prime[rank] : wt({last,mask});
            k=std::min(k,GOAL);
            for(Int &v:top) if(v<k) std::swap(v,k);
        }
    }

    explicit Search(int early) : limit(early) {''')
    s=s.replace('        if(stop) return;\n        Int last=count?item[count-1].d:1;', '''        if(stop) return;
        Int last=count?item[count-1].d:1;
        if(sizes.empty()){
            Int sum=remaining[std::min<Int>(last,cutoff)][n-count];
            for(int i=0;i<count;++i) sum+=std::min(GOAL,cost[i]);
            if(sum<4*GOAL){ ++omitted; return; }
        }''')
    s=s.replace('        partial[count]=0;', '''        if(count+1==n && !enough(value)){ ++ideals; return; }
        partial[count]=0;''')
    s=s.replace('mass+=std::min(fee(i,chosen),scores[i]);','mass+=std::min(level?root_fee(i,chosen):fee(i,chosen),scores[i]);')
    start=s.index('    // For each prime, partition')
    end=s.index('    void partition(',start)
    s=s[:start]+'''    void check() {
        ++partitions;
        for(int group:blocks) {
            Int sum=0;
            for(int m=group;m && sum<GOAL;m&=m-1) {
                int i=std::countr_zero(static_cast<unsigned>(m));
                Int b=root_fee(i,group);
                for(int test:blocks) if(test!=group) {
                    Int s=0;
                    for(int u=test;u && s<b;u&=u-1)
                        s+=pair[i][std::countr_zero(static_cast<unsigned>(u))];
                    b=std::min(b,s);
                }
                sum+=b;
            }
            if(sum<GOAL) return;
        }
        Conditions empty;
        if(!possible(empty)) return;
        ++initial;
        candidates<<n<<' '<<real;
        for(int i=0;i<n;++i) candidates<<' '<<(i<real?item[i].d:-sizes[i-real]);
        for(int group:blocks) candidates<<' '<<group;
        candidates<<'\\n';
        if(!candidates) throw std::runtime_error("candidate write failed");
    }

''' +s[end:]
    s=s.replace('<<" before residue constraints, "<<final<<" after"','<<" emitted"')
    s=s.replace('        ideals=first=second=partitions=initial=final=0;', '        ideals=first=second=partitions=initial=final=omitted=0;')
    s=s.replace('<<" threshold "<<GOAL<<" ideals "<<ideals','<<" threshold "<<GOAL<<" pruned prefixes "<<omitted<<" visited leaves "<<ideals')
    s=s.replace('<<" initial "<<initial<<" remaining "<<final','<<" emitted "<<initial')
    s=s.replace('    if(!proof.run(total,{}))', '    proof.tail_table();\n    if(!proof.run(total,{}))')
    s=s.rstrip()[:-1]+'''    proof.candidates.close();
    if(!proof.candidates) throw std::runtime_error("candidate flush failed");
}
'''
    print(s,end='')


if __name__=='__main__':
    main()
