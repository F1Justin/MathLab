"""Independent exact audit of the two Gegenbauer determinants, using direct coefficients."""

from fractions import Fraction as F
from itertools import permutations
from math import factorial, prod


def rising(a, n):
    return prod(a+h for h in range(n))


def probability(k, j, q):
    # Normalized DLMF 18.18.22, computed without ratios between neighboring entries.
    lam = F(3, 2)
    d = k-j
    if q > min(j, d):
        return F(0)
    base = (k+lam-2*q) * factorial(j) * factorial(d)
    base /= ((k+lam-q)*factorial(q)*factorial(j-q)*factorial(d-q))
    base *= rising(lam, q)*rising(lam, j-q)*rising(lam, d-q)*rising(2*lam, k-q)
    return base/(rising(lam, k-q)*rising(2*lam, j)*rising(2*lam, d))


def determinant(matrix):
    size=len(matrix)
    total=F(0)
    for columns in permutations(range(size)):
        inversions=sum(columns[i]>columns[j] for i in range(size) for j in range(i+1,size))
        total+=(-1)**inversions*prod(matrix[i][columns[i]] for i in range(size))
    return total


def main():
    for k in (8,14):
        for j in range(k//2+1):
            assert sum(probability(k,j,q) for q in range(j+1))==1
    three=determinant([[probability(8,j,q) for q in range(3)] for j in (2,3,4)])
    four=[[sum(probability(14,j,m) for m in range(q+1,j+1)) for q in range(4)]
          for j in (4,5,6,7)]
    expected=[
        ["7457/10005","163/345","534/2185","630/7429"],
        ["7717/10005","3422/6555","11418/37145","1098/7429"],
        ["149197/190095","61099/111435","668/1955","72/391"],
        ["1529989/1938969","744199/1337220","10477/29716","2911/14858"],
    ]
    assert four == [[F(x) for x in row] for row in expected]
    tail=determinant(four)
    assert three==F(-2,347633) and tail==F(-322543,1318261040819850)
    print("direct product determinant",three,"direct strict-tail determinant",tail)
    print("all 16 displayed strict-tail entries agree")


if __name__=="__main__":
    main()
