"""When a group consists of d=3, the common hole lies in its first-prime class."""
from pathlib import Path


def main():
    source = Path("verify_projected_five.cpp").read_text()
    old = 'sum+=needed==15?std::min(fee(i,blocks[g]),b):b;'
    new = '''if(needed==15){
                    b=std::min(fee(i,blocks[g]),b);
                    int rank=std::countr_zero(static_cast<unsigned>(item[i].sup));
                    if(blocks[0]==1 && rank>0 && rank<N && P[rank]==item[i].d)
                        b=std::min(branch[rank],b);
                }
                sum+=b;'''
    assert source.count(old)==1
    source = source.replace(old,new)
    old_caps = 't==6?(S+6)/7:t==7?(2*S+8)/9:S/4'
    new_caps = 't<=7?(S+6)/7:t==8?(2*S+8)/9:S/4'
    assert source.count(old_caps)==1
    print(source.replace(old_caps,new_caps),end='')


if __name__ == '__main__':
    main()
