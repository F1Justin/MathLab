"""Count distinct conjugate pairs by negative inertia at rational real marks."""
import argparse
from fractions import Fraction
import json
import sys
sys.dont_write_bytecode = True
from check_smaller_fourier import integrated_jets, require_worker


def verify(n, j, shape, shape_radius, radius, bits, marks):
    from flint import arb, ctx
    if not (2 <= j <= n and 0 <= shape_radius < shape and radius > 0 and bits >= 96):
        raise ValueError("Require a positive shape interval and radius, a valid row and at least 96 bits.")
    if len(set(marks)) != len(marks) or not marks:
        raise ValueError("Use distinct real sample marks.")
    def ball(x):
        return arb(x.numerator)/x.denominator
    metadata=[]
    slopes=[]
    diagonal=[]
    with ctx.workprec(bits):
        for t in marks:
            vals, info=integrated_jets(n,j,shape,t,radius,bits,shape_radius)
            f,g,h=vals
            if not abs(f)>0:
                raise ArithmeticError(f"Evaluation at {t} contains zero.")
            slopes.append(info["center"]+g/f)
            diagonal.append((g/f)**2-h/f)
            metadata.append(info)
        # Store -K so positive pivots prove negative definiteness of K.
        matrix=[[arb(0) for _ in marks] for _ in marks]
        for i,t in enumerate(marks):
            matrix[i][i]=-diagonal[i]
            for k in range(i):
                off=(slopes[i]-slopes[k])/ball(marks[k]-t)
                matrix[i][k]=matrix[k][i]=-off
        original=[[str(v) for v in row] for row in matrix]
        pivots=[]
        for k in range(len(marks)):
            pivot=matrix[k][k]
            if not pivot>0:
                raise ArithmeticError(f"Pivot {k+1} not positive: {pivot}")
            pivots.append(str(pivot))
            for i in range(k+1,len(marks)):
                for h in range(i,len(marks)):
                    val=matrix[i][h]-matrix[i][k]*matrix[k][h]/pivot
                    matrix[h][i]=matrix[i][h]=val
        return dict(row=n,threshold=j,shape=str(shape),shape_radius=str(shape_radius),
                    distinct_nonreal_pairs_at_least=len(marks),marks=list(map(str,marks)),
                    negative_kernel=original,positive_pivots=pivots,fourier_jets=metadata)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row",type=int,required=True)
    parser.add_argument("--threshold",type=int,default=9)
    parser.add_argument("--shape",type=Fraction,required=True)
    parser.add_argument("--shape-radius",type=Fraction,default=Fraction(0))
    parser.add_argument("--radius",type=Fraction,default=Fraction(212,25))
    parser.add_argument("--bits",type=int,default=160)
    parser.add_argument("--marks",required=True,help="Comma-separated rational marks.")
    args=parser.parse_args()
    require_worker()
    marks=[Fraction(t) for t in args.marks.split(",")]
    print(json.dumps(verify(args.row,args.threshold,args.shape,args.shape_radius,args.radius,args.bits,marks)))


if __name__=="__main__":
    main()
