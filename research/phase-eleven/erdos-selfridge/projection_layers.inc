    struct Level { int rank; Int power; int group; };
    std::vector<Level> levels;
    Int leaves=0, pass=0, marked=0, branch_nodes=0;
    bool pure_bonus=false;

    Int charge_for(const Level& layer,const Conditions& base) const {
        int rank=layer.rank;
        if(layer.power==P[rank] && rank) {
            Int amount=prime[rank];
            return blocks[0]==1?std::min(amount,branch[rank]):amount;
        }
        Label atom{layer.power,1<<rank};
        if(rank && blocks[0]==1) atom=join(atom,item[0]);
        Int b=wt(atom);
        if(pure_bonus && rank==0 && layer.power>3) b=(972*b+999)/1000;
        if(base.omit) throw std::logic_error("nested paid labels");
        return b;
    }

    bool split(int step,int rest,const Conditions& cond) {
        if(!rest) {
            if(++step==static_cast<int>(levels.size())) return true;
            rest=levels[step].group;
        }
        const Level layer=levels[step];
        int first=rest&-rest, other=rest^first;
        for(int ones=other;;ones=(ones-1)&other) {
            ++branch_nodes;
            int same=ones|first, diff=rest^same;
            Conditions child=cond;
            for(int m=same;m;m&=m-1)
                child.incompatible[std::countr_zero(static_cast<unsigned>(m))]|=diff;
            for(int m=diff;m;m&=m-1)
                child.incompatible[std::countr_zero(static_cast<unsigned>(m))]|=same;
            bool valid=true;
            for(int group:blocks) {
                int m=group&same;
                if(m && (m&(m-1))) {
                    int i=std::countr_zero(static_cast<unsigned>(m));
                    if(item[i].d==layer.power ||
                       (blocks[0]==1 && layer.rank>0 && item[i].d==3*layer.power))
                        valid=false;
                }
                for(int i=0;i<real && valid;++i)
                    if(!(group&~child.incompatible[i])) valid=false;
            }
            if(valid && diff) valid=possible(child);
            if(valid) {
                Conditions removed=child;
                removed.omit=same;
                removed.paid=(layer.rank==0 || layer.power==P[layer.rank])?layer.rank:-1;
                if(layer.rank==0 && blocks[0]==1 && layer.power>3)
                    removed.tritPower=layer.power;
                Int charge=charge_for(layer,child);
                valid=possible(removed,charge);
            }
            if(valid && split(step,diff,child)) return true;
            if(!ones) break;
        }
        return false;
    }

    void make_levels() {
        levels.clear();
        for(int rank=0;rank<N;++rank) {
            for(Int d=P[rank];d<=item[real-1].d;) {
                int mask=0;
                for(int i=0;i<real;++i) if(item[i].d%d==0) mask|=1<<i;
                if(!(mask&(mask-1))) break;
                if(!(rank==0 && d==3 && blocks[0]==1))
                    levels.push_back({rank,d,mask});
                if(d>INT64_MAX/P[rank]) break;
                d*=P[rank];
            }
        }
        std::sort(levels.begin(),levels.end(),[](const Level& a,const Level& b){
            return a.power<b.power;
        });
    }

    bool read(std::istream& in) {
        if(!(in>>n)) {
            if(!in.eof()) throw std::logic_error("read failed");
            return false;
        }
        if(!(in>>real) || real<1 || n>N || n<real) throw std::logic_error("bad count");
        ++serial;
        sizes.clear();
        for(int i=0;i<n;++i) {
            Int d;
            if(!(in>>d)) throw std::logic_error("truncated label");
            if(i<real) {
                if(d<3) throw std::logic_error("bad direct label");
                Int left=d;
                int sup=0;
                for(int r=0;r<N;++r) if(left%P[r]==0) {
                    sup|=1<<r;
                    while(left%P[r]==0) left/=P[r];
                }
                if(left!=1) throw std::logic_error("bad prime");
                item[i]={d,sup};
            } else {
                int t=-d;
                if(t<5 || t>10) throw std::logic_error("bad deep label");
                sizes.push_back(t);
                Int cap=t==5?(S+20)/21:t<=7?(S+6)/7:t==8?(2*S+8)/9:S/4;
                item[i]={1,0,cap};
            }
            int rank=std::countr_zero(static_cast<unsigned>(item[i].sup));
            value[i]=wt(item[i]);
            cost[i]=(rank<N && d==P[rank])?prime[rank]:value[i];
            if(pure_bonus && d>3 && item[i].sup==1)
                cost[i]=(972*cost[i]+999)/1000;
            partner[i]=-1;
            if(d>3 && d%3==0) for(int r=1;r<N;++r) if(d==3*P[r])
                for(int j=1;j<i;++j) if(item[j].d==P[r]) partner[i]=j;
        }
        int all=0;
        for(int& group:blocks) {
            if(!(in>>group) || group<=0 || (group&all)) throw std::logic_error("bad block");
            all|=group;
        }
        if(all!=(1<<n)-1 || item[0].d!=3) throw std::logic_error("incomplete");
        return true;
    }

    void replay(std::istream& in) {
        while(read(in)) {
            ++leaves;
            if(blocks[0]==1) ++marked;
            Conditions empty;
            if(!possible(empty)) continue;
            ++pass;
            make_levels();
            if(!split(-1,0,empty)) continue;
            ++final;
            if(final<=12) {
                std::cout<<"survives";
                for(int group:blocks) {
                    std::cout<<" |";
                    for(int i=0;i<n;++i) if(group>>i&1)
                        std::cout<<' '<<(i<real?item[i].d:-sizes[i-real]);
                }
                std::cout<<std::endl;
            }
        }
        std::cout<<"all "<<leaves<<" singleton "<<marked<<" before splitting "<<pass
                 <<" tested buckets "<<branch_nodes<<" remaining "<<final<<std::endl;
    }
};
}
int main(int argc,char** argv){
    if(argc!=3) return 2;
    std::ifstream in(argv[1]);
    if(!in) return 2;
    static Search proof(0);
    proof.pure_bonus=std::stoi(argv[2]);
    proof.replay(in);
    return proof.final?1:0;
}
