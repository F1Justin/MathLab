# One formal series for every coefficient of a fixed row

Let \(S_{j-1}(z)=\sum_{i=0}^{j-1}z^i/i!\),
\(L(z)=e^z-S_{j-1}(z)\), \(U(z)=j!z^{-j}L(z)\), and \(H(z)=1-(e^z-1)/\kappa\). For any \(\kappa>0\) the unit series \(q(w)\) specified by
\[
        z=wq(w),\qquad w=z\big(U(z)/H(z)\big)^{1/j},\qquad q(0)=1
\]
depends on \(j,\kappa\) alone. For every \(n\) and \(0\le k\le n/j\),
\[
 \frac{[v^k]R_{n,j}^{(\kappa)}(1+v)}{n!}
   =\frac{(\kappa)_k}{k!\kappa^k(j!)^k}[w^{n-jk}]E_n(w),
 \qquad E_n=q^{-n-1}(q+wq')H(wq)^{-\kappa}.                       \tag{1}
\]
Thus the whole row is obtained by taking every \(j\)-th coefficient of a single series to order \(n\).

In fact the translated EGF gives the left side as
\((\kappa)_k/(k!\kappa^k)[z^n]H^{-\kappa}(L/H)^k\).
Since \(L/H=w^j/j!\) and \(dw/dz\) has constant term one, the formal change of variable in the residue for this coefficient gives (1) with Jacobian \(dz/dw=q+wq'\). It is valid at \(k=0\) and at \(jk=n\).

The exponential in \(q+wq'\) can also be eliminated. Put
\[
 H_*=\frac{j!(\kappa+1-S_{j-1}(wq))}{w^j+\kappa j!}.
\]
The exact identities are
\[
 H(wq)=H_*,\qquad q+wq'=\frac{j\kappa H_*}{(\kappa+1)w+\kappa j q^{j-1}},
 \qquad E_n=\frac{j\kappa\,q^{-n-1}H_*^{1-\kappa}}
                        {(\kappa+1)w+\kappa j q^{j-1}}.               \tag{2}
\]
To verify them, the defining equation is
\[
       (w^j+\kappa j!)e^z=(\kappa+1)w^j+\kappa j! S_{j-1}(z).
\]
Subtract from \((\kappa+1)(w^j+\kappa j!)\) to obtain \(H_*\). Differentiate in \(w\), use \(S_{j-1}-S_{j-1}'=z^{j-1}/(j-1)!\), and cancel \(w^{j-1}\) to get the derivative formula. Both denominators in (2) have nonzero constant coefficient. In particular, the ordered point has the simpler formula
\[
              E_n=\frac{j q^{-n-1}}{2w+jq^{j-1}}\qquad(\kappa=1).
\]

For a coefficient recursion one may read \(q+wq'\) from (2). The right side at \(w=0\), with \(q\) treated as a variable, is \(q^{1-j}\). Comparing the coefficient of \(w^s\), \(s\ge1\), leaves the nonzero divisor \(s+j\) on \([w^s]q\). A second approach computes \(q\) by Newton doubling directly from
\[
 {\cal F}(q)=j!w^{-j}\big(e^{wq}-S_{j-1}(wq)\big)-H(wq)=0,
 \qquad
 {\cal F}'(q)=j!w^{1-j}(e^{wq}-S_{j-2}(wq))+\frac{w}{\kappa}e^{wq}.
\]
Its derivative here is the formal derivative with respect to the value \(q\), with constant coefficient \(j\). Thus \(m\) correct series coefficients can be extended to \(2m\) using exponential, product, and unit reciprocal series operations. Each shift divides only identically vanishing low coefficients. The high-precision coefficient conditioning at a given numerical row requires a separate check.

For \(n=48,\ j=9,\ \kappa=7138\), Kanako evaluated (2) at 512 bits. All six translated coefficients were strictly positive and their enclosures overlapped those of the [independent width-nine recursion](../../phase-nine/ordered/finite-width-recurrence.md). The least relative accuracy was 496 bits, with recorded runtime 0.016 seconds. The comparison tests the whole degree-five row. Its timing and accuracy have been measured at this order only. [Projection checker](check_fixed_row.py) [Execution record](../verification/row-reversion-48.json)
