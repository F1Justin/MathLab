# Gamma rows from interval bounds on the backward recurrence

**Theorem.** For \(4\le j\le 12,\ 0<a\le1\), every Gamma row
\(R_{n,j}^{(a)}(t)\), \(n\ge0\), has simple negative roots.
For every \(1\le e\le j\), the later row \(R_{n+e,j}^{(a)}\)
strictly interlaces the earlier one, with each existing rank farther
right. We number roots from right to left and use the empty list for
a constant.

The [ordered-point argument](ordered-cones.md) bounds histories
that could lead to failure at a negative zero. Three modifications
allow a continuum of exponents. We normalize by the coefficients
for the singleton model. A difference of two delayed equations
controls the earliest part of an arbitrarily long history. Finally
we only test the adjacent comparison, by the
[window implication](gamma-window.md).

## The row recurrence

Write \(X=\sum_{h=1}^{j-1}a^{h-1}z^h/h!\),
\(Q=\sum_{l\ge0}a^l j!z^l/(j+l)!\) and \(D=1-X+bz^jQ\).
The change of variable is \(b=-ta^{j-1}/j!\). Thus
\([z^n]D^{-a}=a^n R_{n,j}^{(a)}(t)/n!\).
Put \(d_n=(a)_n/n!\), and write \(C_n=[z^n]D^{-a}/d_n\).
For \(1\le h\le n\) set
\[
 g_{n,h}=\frac{n-h+ah}{n}\frac{d_{n-h}}{d_n}.
\]
Equating coefficients in \(D z(D^{-a})'+azD'D^{-a}=0\) gives
\[
 C_n=\sum_{h=1}^{j-1}\frac{a^{h-1}}{h!}g_{n,h}C_{n-h}
     -b\sum_{l\ge0}\frac{a^lj!}{(j+l)!}g_{n,j+l}C_{n-j-l}.       \tag{1}
\]
Terms with negative source index are omitted throughout. Crucially
\(g_{n,1}=1\), and for \(1\le h<n\)
\[
 \frac{g_{n,h+1}}{g_{n,h}}=
 1+\frac{a(1-a)h}{(n-h-1+a)(n-h+ah)}\in[1,1/a].                 \tag{2}
\]
The upper bound follows by substituting \(n=h+1\) in this
decreasing function of \(n\), giving \((h+1)/(1+ah)\).

## Starting the induction

Use \(M=8j\). For the prefix check let \(y=-b\),
\(W_n(y)=n![z^n]D^{-a}/a\) for \(n\ge1\).
For each \(h<n\) the term in the recurrence for \(W_n\) is
\[
 \left(\binom{n-1}h+a\binom{n-1}{h-1}\right)W_{n-h}
 \begin{cases}
  a^{h-1},&h<j,\\
  j!a^{h-j}y,&h\ge j.
 \end{cases}
\]
The \(h=n\) term is the same case factor alone.
In particular the coefficients are polynomials in \(a\) with
integer coefficients. The coefficient of \(y^k\) has degree at
most \(n-1-(j-1)k\). Degrees in \(y\) are always \(\lfloor n/j\rfloor\),
with positive coefficients through the full degree, including
at \(a=0\) by taking the last term with step 1 or \(j\), and
building with these steps.

For \(j\le n<M\), put \(d=\lfloor n/j\rfloor,\ e=\lfloor(n+1)/j\rfloor\).
The resultant in \(y\) of \(W_n,W_{n+1}\) has degree at most
\[
 B=e(n-1)+dn-(j-1)de
\]
in \(a\). Indeed the Sylvester determinant uses \(e,d\) coefficients
respectively, with total \(y\)-index \(de\), by the scaling
\(y\mapsto sy\). The [prefix checker](gamma/prefix_gamma.py)
evaluates it at the integers \(0,\ldots,B\), interpolates after
multiplication by \(B!\), and checks an additional point \(B+1\).
For that interpolant \(f\), every coefficient of
\((1+u)^B f(u/(1+u))\) has one strict sign. The convolution in the
script multiplies coefficient \(k\) by \(B!(B-k)!\).
Hence no adjacent pair has a common zero on the unit interval.

At \(a=0\) the rows of positive index are the
[circular tiling polynomials](../../../phase-nine/ordered/strong-mixing.md#the-circle-limit)
times \((n-1)!\), because \(W_n=n! [z^n](-\log(1-z-yz^j))\)
at that endpoint. Their strict window is proved in the cited
argument. Moving up to any \(0<a\le1\), neither degree nor constant
term can be
lost. At a first failure of strict interlacing, a multiple zero
would trap a zero of the other row, giving a common zero as well.
The pairs with a constant row are automatic. This proves adjacency
through \(M\) and hence the full prefix by the window implication.

## Histories at a zero

Induct on the old index \(m\ge M\). At a zero of row \(m\)
orient all \(C_n\) by a common sign so \(C_{m-1}>0\). Then
\(C_{m-1},\ldots,C_{m-j}>0\), and \(C_m=0\). It suffices to show
\(C_{m+1}<0\) at every such zero by the directed root count in
[the ordered proof](all-orders.md), followed by the window implication.
As in the [sign history argument](ordered-cones.md), counting the
roots strictly to the right assigns weak signs to the remaining
entries such that two sign changes are at least \(j\) steps apart.
The initial \(j\) signs are strict because the comparisons through
\(m\) are strict.

Use a closed shape segment \([u,v]\subset[0,1]\), retaining
\(a>0\). The [common positivity theorem](gamma-fold.md) gives
an upper bound on \(w=1/b\) at such a root. For any rational
\(x>0\) with \(X_u(x)>1,\ vx<j+1\), where \(X_u\) uses \(u\)
in place of \(a\), one may take
\[
 0<w<\frac{x^j}{X_u(x)-1}
       \left(1+\frac{vx}{j+1}\frac1{1-vx/(j+2)}\right).
\]
The script chooses \(x\) by bisection, checks these two hypotheses
and rounds the bound up. A rational scale \(0<R<j+1\) is used
on a subinterval \(L\le w/R^j\le H\) with \(H>0\).

Normalize \(Y_i=R^{-i}C_{m-i}/N\) for \(0\le i\le m\),
where \(N=\sum_{i=1}^{j-1}R^{-i}C_{m-i}>0\). Extend by zeros
past \(m\). Let \(Z_i=bR^jY_i,\ T_i=bR^j Z_i\). Put
\(P_h=R^h/h!,\ Q_l=R^l j!/(j+l)!\).
With \(n=m-i\), each of \((U,V)=(Y,Z),(Z,T)\) satisfies
\[
 \sum_{h=1}^{j-1}P_h a^{h-1}g_{n,h}U_{i+h}-U_i
   =\sum_{l\ge0}Q_l a^lg_{n,j+l}V_{i+j+l},\qquad i<m.             \tag{3}
\]

## Uniform bounds into the unobserved past

Here \(i+j\le m\). Divide (3) by \(g_{n,j}\) and call the new
left side \(S_i\). Its absolute coefficient sum is at most
\[
 A_0=1+\sum_{h=1}^{j-1}P_h v^{h-1}
\]
by (2). On the right the first coefficient is 1 and the rest
are \(t_{i,l}=Q_la^lg_{n,j+l}/g_{n,j}\le Q_l\).
If \(\sum_{l\ge1}Q_l<1\), the first admissible bound is
\(A_0/(1-\sum_{l\ge1}Q_l)\).

We give a second bound that also works at larger \(R\). If
\(n\ge j+1\), subtract \(t_{i,1}\) times the next divided equation.
The coefficient at \(V_{i+j+1}\) cancels. Write \(c=1-a\) and
\(B=n-c(j+1)\). For \(2\le l\le n-j\),
\[
 \frac{t_{i,l}}{t_{i,1}t_{i+1,l-1}}=
 \frac{j+1}{j+l}\left(1+
   \frac{ac(l-1)}{B(B-a-c(l-1))}\right)
 \ \in\ \left[\frac{j+1}{j+l},1\right].
\]
Indeed \(B\ge l-1+a(j+1)\) and \(B-a-c(l-1)\ge a(j+l-1)\).
The parenthesis is at most \(1+1/(j+l-1)\).
Thus the new absolute coefficient is at most
\(Q_l(l-1)/(j+1)\), since
\(t_{i,1}t_{i+1,l-1}\le Q_1Q_{l-1}\).

On the left the coefficient of \(U_{i+1}\) increases by at most
\(R/(j+1)\). For \(2\le h<j\) the portion subtracted from
the original positive coefficient, as a fraction of that coefficient,
is
\[
 \frac{h}{j+1}\frac{g_{n,j+1}g_{n-1,h-1}}{g_{n-1,j}g_{n,h}}
 =\frac{h}{j+1}\left(1+\frac a{n-1-cj}\right)
                  \left(1-\frac a{n-ch}\right)
 \le\frac hj<1.
\]
At \(h=j\) a new coefficient of magnitude at most
\(R P_{j-1}v^{j-2}/(j+1)\) appears. Hence put
\[
 A_1=A_0+\frac R{j+1}(1+P_{j-1}v^{j-2}),\qquad
 E=\sum_{l\ge2}Q_l\frac{l-1}{j+1}.
\]
If \(n=j\), use the undifferenced equation alone, with no tail.
This proves the second admissible bound \(A_1/(1-E)\) when \(E<1\).

More precisely use the smaller available bound, rounded upwards
to \(A\). The verifier bounds \(Q\)-tails by summing finitely
and then using a geometric majorant starting at \(K+2\), with
ratio \(R/(j+K+3)\). The sum defining \(E\) uses the same majorant
and its iterated tails. It requires \(HA<1\). Taking maxima at
\(i+j\ge s+j\) in the selected divided equation gives
\[
 \max_{k\ge s+j}|V_k|\le A\max_{k\ge s}|U_k|
\]
for \(s=0,j\) respectively. The new short coefficient at \(h=j\)
is on the \(U\) side. Since \(|Y_i|\le1\) for \(i<j\) and
\(Y_i=(w/R^j)Z_i\), a larger maximum would contradict \(HA<1\).
We have proved
\[
 |Y_i|\le1,\qquad |Z_i|\le A\ (i\ge j),\qquad
 |T_i|\le A^2\ (i\ge2j).                                          \tag{4}
\]

## Intervals at the retained indices

For \(2j\le K<M\) retain the entries in (4) through \(K\).
Use \(Y_0=0,\ \sum_{i=1}^{j-1}Y_i=1\). Define
\[
 D_0=M-K,\quad r=\max_{u\le t\le v}t(1-t),\quad
 G_1=1,\qquad G_{h+1}=G_h
 \left(1+\frac{rh}{(D_0+u)(D_0+1+uh)}\right).
\]
When \(n-h\ge D_0\), (2) gives \(1\le g_{n,h}\le G_h\).
Thus the following intervals apply to retained entries:
\[
 \begin{split}
 P_h a^{h-1}g_{n,h}&\in
   P_h[u^{h-1},\min(1,v^{h-1}G_h)],\\
 Q_l a^lg_{n,j+l}&\in Q_l[u^l,\min(G_j,v^lG_{j+l})].
 \end{split}                                                        \tag{5}
\]
For omitted entries it still suffices to use \(Q_lG_j\) on the
right, by (2) at \(n-j\ge D_0\). Impose (3) at
\(0\le i\le K-j\) and, when the second level is used,
\(j\le i\le K-j\), respectively. The allowable absolute errors
are \(G_j A^d\sum_{l>K-i-j}Q_l\) at levels \(d=1,2\).
For \(U=(w/R^j)V\) at retained indices impose the two
inequalities \(LV\le U\le HV\) at a positive sign and their
reversals at a negative sign. At an unassigned sign use
\(|U-(L+H)V/2|\le(H-L)A^d/2\).

## The failure inequality

At \(n=m+1\), multiply (1) by \(-R/N\). If \(C_{m+1}\ge0\),
then necessarily
\[
 Z_{j-1}+\sum_{i=j}^K Q_{i-j+1} a^{i-j+1} g_{m+1,i+1}Z_i
 -\sum_{h=1}^{j-2} P_{h+1}a^h g_{m+1,h+1}Y_h
 \le 2AG_j\sum_{l\ge K-j+2} Q_l.                                   \tag{6}
\]
Here we used \(g_{m+1,j}\ge1,\ Z_{j-1}\ge0\), and even one
copy of the displayed tail suffices. In (5) for the long terms
we may further increase the upper endpoint by a factor
\(1+1/(i+1)\), keeping the same relaxation as for the ordered
point. For \(Z_{j-1}\) substitute the lower bound \(Y_{j-1}/H\).

When the sign at \(2j-1\) is assigned negative, use the second
level and additionally impose (6) with a different lower bound
for \(Z_{j-1}\). Namely (3) with \(i=j-1,\ n=m-i\) gives
\[
 Z_{j-1}\ge
 \sum_{h=1}^{j-1}P_h a^{h-1}g_{n,h}Z_{j-1+h}
 -\sum_{l=1}^{K-2j+1}Q_l a^l g_{n,j+l} T_{2j-1+l}
 -G_j A^2\sum_{l\ge K-2j+2}Q_l .
\]
This discards \(-g_{n,j}T_{2j-1}\ge0\). All coefficients satisfy
(5), since every retained source index in the original time
direction is at least \(m-K\ge D_0\).

## Proof objects

Each shape segment has its own tree of subdivisions of the mark
interval and of the weak signs. The first \(j\) signs are positive.
After a final run of length \(s\), all permitted continuations of
length \(j\) consist of \(k\) copies of its sign followed by
\(j-k\) copies of the opposite sign, with
\(\max(0,j-s)\le k\le j\). The tree checks every such child when
it splits signs. The scale may be chosen separately on each piece.
At a leaf write each necessary linear inequality with interval
coefficients in the form \(\sum c_i x_i\ge d\).
For \(c_i\in[p,q]\) and \(x_i\ge0\) use \(q x_i\), for
\(x_i\le0\) use \(p x_i\), and otherwise use
\((p+q)x_i/2+(q-p)A^k/2\) at level \(k\). These are upper
bounds, so the resulting inequalities remain necessary.

With the resulting rational system \(Lx\ge f,\ u'\le x\le v'\),
each leaf supplies nonnegative integer multipliers \(z\) satisfying
\[
 z^\top f>\sum_i\max(u'_i(z^\top L)_i,v'_i(z^\top L)_i).
\]
The [independent verifier](gamma/verify_gamma.py) reconstructs
all rows and boxes from the data and checks every strict inequality.
Consequently every leaf excludes failure. Together with the
prefix, this proves the theorem with no upper bound on \(n\).


### Reproduction

From [the certificate directory](gamma), run

`python3 -B prefix_gamma.py 4,8 5,8 6,8 7,8 8,8 9,8 10,8 11,8 12,8`

`python3 -B verify_gamma.py 4 5 6 7 8 9 10 11 12`

The [prefix receipt](../verification/gamma-start.log) uses
python-flint 0.9.0. The [induction receipt](../verification/gamma-cones.log)
uses only the Python standard library. The verifier clears exact
denominators once per branch type after mapping each interval box
to unit size. For a column with sign yet unknown and scaled
coefficient interval \([p,q]\), doubling the row gives coefficient
\(p+q\) and subtracts \(q-p\) from the required right side. At a
fixed sign one uses twice the corresponding endpoint. The two
inequalities for a shared mark are ordered according to the weak
sign of the column. The optional flag `--direct` constructs the unscaled
rational system at each leaf instead.

[find_gamma.py](gamma/find_gamma.py) is optional. It can propose
new trees with HiGHS (highspy 1.16.1 and NumPy 2.2.4) if given
the cutoffs as arguments. Use an empty directory containing
copies of both the search and verification scripts and verify
the resulting files exactly. Search attempts on coarser intervals
can fail before subdivision. The proof uses only the trees that
pass the independent verifier. File digests are in the induction
receipt.

[Earlier work](https://hexagonmath.org/pdf/2612.00306v1#page=2)
established a small-shape interval for each fixed cutoff. The
[ordered-point precedents](all-orders.md#scope-and-reproducibility)
concern exponent and scale equal to one. Here every positive
shape up to one is covered for the displayed cutoffs.
