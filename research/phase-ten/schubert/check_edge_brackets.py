"""Exact Bessel and Jacobi squared-edge brackets through the sixth node."""

from fractions import Fraction as F
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def bessel_sign(x):
    term = total = F(1)
    for j in range(1, 100):
        term *= -x*x / (4*j*(j+1))
        total += term
        next_term = -term*x*x / (4*(j+1)*(j+2))
        if abs(next_term) < abs(term) and total*(total+next_term) > 0:
            return 1 if total > 0 else -1
    raise ArithmeticError(("undecided Bessel endpoint", str(x)))


def lower_node(c, floor):
    m = F(2*floor+3, 2)
    return (1-F(9,4)/(m*m))*c*c*(1-c*c/(6*m*m))**2


def certify():
    edges = [(2,"7.015586","7.015587",47,"49.25"),
             (3,"10.173468","10.173469",95,104),
             (4,"13.323691","13.323692",154,178),
             (5,"16.470630","16.470631",219,272),
             (6,"19.615858","19.615859",283,385)]
    pi_lo, pi_hi = F(333,106), F(355,113)
    reports = []
    for index, lower, upper, d_lo, d_hi in edges:
        l, h = F(lower), F(upper)
        if not (index*pi_hi < l < h < (index+F(1,2))*pi_lo):
            raise ArithmeticError(("wrong zero-index band", index))
        if (bessel_sign(l),bessel_sign(h)) != ((-1)**(index-1),(-1)**index):
            raise ArithmeticError(("Bessel orientation", index))
        if not F(d_lo) < lower_node(l,20) or not h*h < F(d_hi):
            raise ArithmeticError(("Jacobi enclosure", index))
        reports.append({"index":index,"bessel":[lower,upper],
                        "rank_floor":20,"jacobi_d":[str(d_lo),str(d_hi)]})
    l, h = F(edges[0][1]), F(edges[0][2])
    for floor, target in ((36,F(97,2)),(70,F(49)),(100,F(491,10))):
        if lower_node(l,floor) <= target:
            raise ArithmeticError(("second-node floor", floor))
    c, v = F('49.2185'), 462
    eps = F(11,10000)
    if not (c-F(1,16000)<l*l<h*h<c and c*v/(v-F(1,100))<c+eps):
        raise ArithmeticError("second-node corrected phase bracket")
    correction = 100*eps/(3*v)+2*3*50**2*eps/(45*v*v)
    remainder = F(50**4,315*v**3)
    if not (F(1,16000)+correction+remainder < F(1,2500)
            and eps+correction < F(3,2500)):
        raise ArithmeticError("second-node corrected rational bracket")
    return {"edges":reports,"second_node_improved_lower":[[36,"48.5"],[70,"49"],[100,"49.1"]],
            "corrected_second_node":[str(c-F(1,2500)),str(c+F(3,2500))]}


if __name__ == "__main__":
    require_worker()
    print(json.dumps(certify()))
