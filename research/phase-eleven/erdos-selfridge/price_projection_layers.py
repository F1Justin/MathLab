"""Use the same upper values as the no-five baseline to price deleted trit mass."""
from fractions import Fraction as F
from verify_mixed_fifteen import SCALE, backwards, caps, distant_cubic, odd_primes_through, law, score

def main():
    primes=list(odd_primes_through(10**7))
    table=backwards(caps(primes),distant_cubic(primes))
    assert table[0][:2]==[1,2]
    loss=score(table,law(3,F(2)),law(5,F(0)))
    assert loss <= F(738582927,10**9)
    a,b=table[1][:2]
    print("grid cost at 1 and 2",a,b,"scale",SCALE)
    print("lower thresholds on grid costs",a*1000//SCALE,b*1000//SCALE,(b-a)*1000//SCALE)
if __name__=="__main__":
    main()
