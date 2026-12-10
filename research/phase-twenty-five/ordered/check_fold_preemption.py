"""Certify a denominator root strictly inside the real fold radius."""
import argparse
from fractions import Fraction
import json

from flint import acb, arb, ctx


def ball(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def real_box(left, right):
    return ball((left + right)/2) + arb(0, ball((right - left)/2).upper())


def tail_factor(j, w):
    # Y_j(w) = w^j U_j(w)/j!. Bound the omitted U_j terms geometrically.
    value = term = acb(1)
    count = max(160, 2 * int(float(abs(w).upper())) + 2)
    for k in range(1, count+1):
        term = term*w/(j+k)
        value += term
    ratio = abs(w).upper()/(j+count+1)
    assert ratio < 1
    error = (abs(term)*ratio/(1-ratio)).upper()
    enclosure = arb(0, error)
    return value + acb(enclosure, enclosure)


class Test:
    def __init__(self, j, rho):
        self.j, self.rho = j, ball(rho)
        self.step = self.rho / j
        self.reference = tail_factor(j, acb(self.rho)).real

    def fold_sign(self, w):
        z = acb(w)
        relative = (w * tail_factor(self.j, z) / tail_factor(self.j-1, z) / self.j).real
        return (w-self.rho).exp()*(1-relative)-1

    def value_at(self, z, mark, derivative=0):
        j = self.j
        w = self.rho + acb(0, 2*arb.pi()) + self.step*z
        factor = 1 if derivative == 0 else j if derivative == 1 else j*(j-1)
        ratio = ((w/self.rho)**(j-derivative) * tail_factor(j-derivative, w)
                 / self.reference * factor / self.rho**derivative)
        exponential = (self.step*z).exp()
        if derivative == 0:
            return (exponential-1)/self.step - mark*ratio
        return self.step**(derivative-1)*exponential - mark*self.step**derivative*ratio

    def fold_interval(self, rho):
        left, right = rho, rho+4*rho/self.j
        while self.fold_sign(ball(right)) < 0:
            right = left+2*(right-left)
        assert self.fold_sign(ball(left)) < 0 and self.fold_sign(ball(right)) > 0
        for _ in range(75):
            middle = (left+right)/2
            sign = self.fold_sign(ball(middle))
            if sign < 0:
                left = middle
            elif sign > 0:
                right = middle
            else:
                break
        w = real_box(left, right)
        slope = ((w/self.rho)**(self.j-1)*tail_factor(self.j-1, acb(w))
                 / self.reference*self.j/self.rho).real
        scaled_mark = (w-self.rho).exp() / (self.step*slope)
        return left, right, scaled_mark


def short_start(j, problem):
    shape = problem.rho.expm1()

    def powers(w):
        term, total, slope = acb(1), acb(0), acb(1)
        for order in range(1, j):
            term = term*w/order
            total += term
            if order < j-1:
                slope += term
        return total, slope

    lo, hi = 0., 1.
    while powers(acb(hi))[0].real < shape:
        hi *= 2
    for _ in range(55):
        m = (lo+hi)/2
        if powers(acb(m))[0].real < shape:
            lo = m
        else:
            hi = m
    position = (1+acb((lo+hi)/2))*acb(0, 2*arb.pi()/(j-1)).exp()-1
    for _ in range(10):
        value, slope = powers(position)
        trial = position-(value-shape)/slope
        position = acb(trial.real.mid(), trial.imag.mid())
    return (position-problem.rho-acb(0, 2*arb.pi()))/problem.step


def check(j, rho, use_short_start=False):
    problem = Test(j, rho)
    left, right, mark = problem.fold_interval(rho)
    # Use Newton only to propose a rational disc; all acceptance is directed.
    center = short_start(j, problem) if use_short_start else acb(ball(Fraction(-2, 3)))
    for _ in range(12):
        g = problem.value_at(center, mark.mid())
        dg = problem.value_at(center, mark.mid(), 1)
        trial = center-g/dg
        center = acb(trial.real.mid(), trial.imag.mid())
    denominator = 10**9
    proposed = (round(float(center.real)*denominator), round(float(center.imag)*denominator))
    center = acb(*(ball(Fraction(v, denominator)) for v in proposed))
    epsilon = ball(Fraction(1, 10000))
    square_radius = arb(0, epsilon.upper())
    disc = center + acb(square_radius, square_radius)
    numerator = abs(problem.value_at(center, mark))
    remainder = epsilon**2 * abs(problem.value_at(disc, mark, 2))/2
    linear = epsilon * abs(problem.value_at(center, mark, 1))
    distance = abs(problem.rho + acb(0, 2*arb.pi()) + problem.step*center)
    room = ball(left) - (distance + problem.step*epsilon)
    return {"j": j, "rho": str(rho), "fold_interval": [str(left), str(right)],
            "z_center_numerators": proposed, "z_center_denominator": denominator,
            "z_disc_radius": "1/10000", "verified_preemption": bool(room > 0 and
                                                                     numerator+remainder < linear),
            "separation_lower": float(room.lower()),
            "rouche_slack_lower": float((linear-numerator-remainder).lower())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="+", help="j:rho pairs with positive rational rho")
    parser.add_argument("--short-start", action="store_true",
                        help="propose a center near a root of the short-block polynomial")
    args = parser.parse_args()
    ctx.prec = 192
    for item in args.cases:
        j, rho = item.split(":")
        print(json.dumps(check(int(j), Fraction(rho), args.short_start)), flush=True)
