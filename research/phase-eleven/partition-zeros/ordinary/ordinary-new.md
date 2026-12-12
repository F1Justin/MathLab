# A longest-gap comparison and monotonicity in the singleton weight

For \(j\ge2\) and \(w_1\ge w_2\ge\cdots\ge w_{j-1}>0\) let
\[
 P_n(t)=n![z^n]\exp\left(\sum_{h=1}^{j-1}w_h z^h/h!
                   +t\sum_{h\ge j}z^h/h!\right).
\]
Every coefficient through degree \(\lfloor n/j\rfloor\) is positive,
as one can take \(k\) blocks of size \(j\) and fill the remaining
labels with singletons. The degree cannot be larger.
Write \(f\prec g\) for strict directed interlacing of simple negative
roots with positive leading coefficients. The newer polynomial \(g\)
has the same degree or one more, and its rightmost root comes last.
Constant cases have the evident empty root lists. At a root of \(f\)
the sign is \(g/f'<0\), and at a root of \(g\) it is \(f/g'>0\).
We use the elementary fixed-side sum rule. With compatible degrees,
a positive combination of predecessors remains a predecessor, and
the same holds for successors. This follows by evaluating at the
fixed polynomial's roots and counting sign changes, using the positive
constant and leading terms. A copy of the fixed polynomial can be
included if at least one strict comparison supplies the signs.

**Theorem.** Suppose \(P_k\prec P_{k+1}\) for all \(0\le k<N\).

1. Every pair through row \(N\) at distance at most \(j\) strictly
   interlaces. For \(N\ge j-1\), the next row already satisfies
   \(P_{N+1-j}\prec P_{N+1}\). In particular it has simple negative
   roots before any new adjacent comparison has been made.
2. The same statements hold after any increase of \(w_1\), leaving
   every other weight fixed. Every root in rows \(j,\ldots,N\) moves
   strictly to the left as \(w_1\) increases.

The proof uses the [Pascal endpoint argument](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6311057429)
and [delayed induction](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6311422841).
We prove the distance-\(j\) assertion directly at the new row, including
the case when its adjacent edge is unknown. Nonincreasing short weights
are handled by positive prefix sums. No large-order estimate enters.

## The two sums in the insertion rule

Put
\[
 \begin{aligned}
 C_{n,i}&=\sum_{r=0}^i\binom ir P_{n-r},&
 D_n&=C_{n,n},\\
 A_n&=\sum_{r=j-1}^n\binom nr P_{n-r},&
 R_{n,s}&=\sum_{r=0}^s\binom nr P_{n-r}.
 \end{aligned}
\]
Unavailable indices contribute zero. The long part \(A_n\) counts a
distinguished block after removal of its newest label. We have
\[
 D_n=A_n+R_{n,j-2},\qquad
 P_{n+1}=tA_n+w_{j-1}R_{n,j-2}
       +\sum_{s=0}^{j-3}(w_{s+1}-w_{s+2})R_{n,s}.                 \tag{1}
\]
For \(n\ge j-1\), put \(m=n-j+1\). Vandermonde's identity gives the
positive representation
\[
 A_n=\sum_{i=0}^m\binom{n-i-1}{j-2} C_{m,i}.                      \tag{2}
\]
Indeed the coefficient of \(P_{m-r}\) is
\(\sum_{i=r}^m\binom ir\binom{n-i-1}{j-2}=\binom n{j-1+r}\),
obtained by recording the \((r+1)\)-st smallest member of a
\((j-1+r)\)-subset. For \(n\ge j\) the analogous identity for
\(P_n'=\sum_{h=j}^n\binom nh P_{n-h}\) uses \(m=n-j\) and
\(\binom{n-i-1}{j-1}\).

## Strict induction

At the start of the step from \(n\) to \(n+1\) assume the adjacent
comparisons through \(n\). Along with the width-\(j\) conclusion
through \(n\), maintain, for every \(a<n\),
\[
 C_{a,i}\prec P_{a+1}\quad(0\le i\le a),\qquad
 C_{a,k}\prec C_{a,i}\quad(0\le i<k\le a).
\]
All lists with upper index below \(j\) consist of constants.

First form the Pascal row at \(n\). Because
\[
 C_{n,i}=P_n+\sum_{\ell=0}^{i-1} C_{n-1,\ell},
\]
each \(C_{n-1,h}\) for \(h\ge i\) precedes \(C_{n,i}\), by the old
comparisons with every summand. Adding the terms \(i\le h<k\) now
gives \(C_{n,k}\prec C_{n,i}\) for \(i<k\). The row \(n=0\) is
immediate.

Take \(n\ge j-1\) and \(Q=P_m\), \(m=n-j+1\).
The degree of \(Q\) is \(\deg P_{n+1}-1\). In (2) the term with
\(i=0\) is a multiple of \(Q\), and every other term precedes \(Q\).
Thus \(A_n\prec Q\), with empty comparisons for constants. Also
\(A_n\prec P_b\) for \(m<b\le n\). Indeed the derivative
\(P_n'\) precedes every \(P_b\), \(m\le b\le n\), since it precedes
\(P_m\) by its Pascal representation, precedes \(P_n\) by Rolle,
and the intermediate roots lie between the endpoint lists by
adjacency. The degree of \(P_n'\) is \(\deg P_n-1\), and the
intermediate degrees are \(\deg P_n-1\) or \(\deg P_n\).
Now \(A_n=P_n'+\binom n{j-1}Q\), with \(Q\prec P_b\).
If \(n=j-1\), use constants directly.

In particular every \(R_{n,s}\) for \(0\le s\le j-2\) succeeds
\(Q\). At a root of \(Q\), the term \(tA_n\) and the short part of
(1) have the same strict sign relative to \(Q'\), namely negative.
Hence \(Q\prec P_{n+1}\), even when \(P_n\prec P_{n+1}\) is still
unknown. The cases \(n<j-1\) are constant.

For the next Pascal endpoint, \(A_n\prec D_n\) because \(A_n\)
precedes every summand of \(R_{n,j-2}\). We also have
\(D_n\prec R_{n,s}\), since \(D_n-R_{n,s}\) is a sum of \(A_n\)
and rows older than every summand of \(R_{n,s}\). At a root of
\(D_n\), substitute \(R_{n,j-2}=-A_n\) in (1). The term
\((t-w_{j-1})A_n\) has strictly negative ratio to \(D_n'\), and
each remaining term has nonpositive ratio. Thus
\(D_n\prec P_{n+1}\).

If the new adjacent comparison is given, it now extends to the
entire new window. In decreasing root order the \(i\)-th root of
each intermediate row \(P_b\) lies to the left of the \(i\)-th
root of \(P_{n+1}\) by adjacency. Whenever \(P_{n+1}\) has an
\((i+1)\)-st root, the \(i\)-th root of \(Q\) exists, lies to the
right of it, and bounds the intermediate \(i\)-th roots from the
left. Likewise all \(C_{n,i}\) have degree \(\deg P_n\), and their
roots are bracketed by the corresponding roots of \(D_n\) and
\(P_n\). Both endpoints precede \(P_{n+1}\), giving every Pascal
comparison needed at the next step. This proves part 1.

The same decreasing-order squeeze used for \(P_n'\) above is as
follows. For a root number \(i\) present in the derivative, its
right bound is the \(i\)-th root of \(P_m\), hence also that of
every later row through \(n\). Its left bound is the \((i+1)\)-st
root of \(P_n\), hence also that of any earlier row in which that
root exists.

## Increasing the singleton weight

Write \(c=w_1\). We have
\[
 \partial_c P_a=aP_{a-1}.                                        \tag{3}
\]
Induct on the adjacent edge \(P_n\prec P_{n+1}\), assuming all earlier
edges persist for \(c\ge w_1\). Part 1 now gives
\(Q=P_{n+1-j}\prec P_{n+1}\) on this whole half-line. Both rows of
the edge have simple negative roots, and the degree and positive
leading coefficient cannot change. A first loss on a compact
parameter interval would require a common root \(\alpha\). At that
root, \(Q\prec P_n\) and \(Q\prec P_{n+1}\) imply
\[
 P_{n+1}'(\alpha)/P_n'(\alpha)>0 .
\]
Here \(n\ge j\) since the lower row must have a root. Follow that
lower root \(\alpha(c)\). By (3),
\(\alpha'=-nP_{n-1}(\alpha)/P_n'(\alpha)<0\). At contact,
\[
 \frac{d}{dc}\frac{P_{n+1}(\alpha(c))}{P_n'(\alpha(c))}
   =\frac{P_{n+1}'(\alpha)}{P_n'(\alpha)}\alpha'<0,
\]
since the explicit derivative \((n+1)P_n(\alpha)\) vanishes.
A negative function cannot first reach zero with negative derivative.
This proves part 2.

## An exact ray criterion

Fix \(j\ge3\), the nonincreasing weights \(w_2,\ldots,w_{j-1}>0\)
and a finite prefix through \(N\ge j+1\). Use \(c\ge w_2\) for the
singleton weight and set
\[
 {\cal R}_{N}(c)=\prod_{n=j}^{N-1}
      \operatorname{Res}_t(P_n(c,t),P_{n+1}(c,t)).
\]

**Corollary.** The following three statements are equivalent.

* Every pair of rows through \(N\) at distance at most \(j\) strictly
  interlaces at \(c\).
* \({\cal R}_{N}(u)\ne0\) for all real \(u\ge c\).
* For every real \(t<0\), each of the polynomials
  \(u\mapsto P_k(u,t)\), \(j+1\le k\le N\), has no multiple real
  root in \(u\ge c\).

If the unsuccessful set is nonempty, its upper endpoint \(c_*\)
is the largest real root of \({\cal R}_{N}\) in \([w_2,\infty)\).
At the first failing adjacent pair at \(c_*\), both rows have
simple negative roots. Each common root is a transverse intersection
of two branches of the same rank from the right.

To prove existence of the successful ray, rescale and pass to the
fixed-order limit
\[
 c^{-n}P_n(c,c^j t)\longrightarrow
 M_n(t)=n![z^n]\exp(z+t z^j/j!).
\]
The limiting recurrence
\(M_{n+1}=M_n+\binom n{j-1}tM_{n-j+1}\)
gives every strict window inductively. At a root of any
\(M_b\), \(n+1-j\le b\le n\), both summands have nonpositive ratio
to \(M_b'\), and one is strictly negative. Constants start the
induction. The degrees agree with those before taking the limit,
so the finite prefix is strict for all large \(c\).

The theorem and openness now show that the unsuccessful set, if
nonempty, is exactly \([w_2,c_*]\). At its upper endpoint take the
least \(n\) with a failed adjacent comparison. Part 1 of the theorem gives
simple negative roots on both sides. Approaching from larger \(c\)
shows that failure must be a common root. The shared predecessor
\(P_{n+1-j}\) puts both roots in the same interval between successive
predecessor roots, allowing the two outside intervals. Their ranks
therefore agree. Formula (3) makes the upper velocity zero and the
lower velocity strictly negative there. Thus the resultant product
vanishes at \(c_*\), and (3) also gives a multiple real root in the
singleton variable. Conversely on the successful ray no two adjacent
polynomials have any common root, complex or real, and the fixed
degrees preclude a resultant zero at infinity. This proves the
equivalences. In particular \(c_*\) is algebraic when the other
weights are algebraic.

## Consequences and scope

* At \(j=2\), \(P_{n+1}=cP_n+t(P_n'+nP_{n-1})\). At a negative
  root of \(P_n\), the ratio \(P_{n-1}/P_n'\) is positive by the
  previous comparison. Hence \(P_{n+1}/P_n'<0\) there. Starting at
  \(P_1=c,\ P_2=c^2+t\) proves adjacency for every \(c>0\).
  [Alexandersson's singleton argument](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7183253286)
  already uses the leftward root motion in this case.
* For \(4\le j\le8\) use the
  [ordinary threshold-four result](../../../../papers/editions/large-blocks/large-blocks.tex#L391-L397)
  and the [extension at 5–8](../../../../papers/editions/large-blocks/large-blocks.tex#L795-L823).
  The theorem gives full windows at every singleton weight \(c\ge1\).
* At \(j=3,\ c=w_2=1\), it would suffice for \(n\ge8\) to use
  \(P_{n+1}(\rho)\rho P_n'(\rho)>0\) at every root of \(P_n\).
  The [A355144 report](https://github.com/PerAlexandersson/RealRooted/issues/601#issuecomment-6108976046)
  describes the finite and large-order ranges, and the
  [assembly audit](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6561885840)
  records the strict-interlacing step in the proof. The
  [issue statement](https://github.com/PerAlexandersson/RealRooted/issues/1773)
  identifies an exported splitness theorem only. We leave this
  application conditional on the full strict signs. The initial
  rows \(3,\ldots,8\) are
  \[
  \begin{gathered}
   4+t,\quad 10+5t,\quad 26+26t,\\
   76+117t+10t^2,\quad 232+540t+105t^2,\quad 764+2445t+931t^2 .
  \end{gathered}
  \]
  The linear roots are \(-4,-2,-1\) and \(P_6(-1)=-31\).
  For \((P_6,P_7)\) the signs at \(-5,-1,-1/2\) are respectively
  \((-,+),(-,-),(+,-)\). The same sign pairs hold for
  \((P_7,P_8)\) at \(-3,-1,-2/5\), giving the strict start.

The algebraic reduction itself uses no ordinary classification as an
input. For any fixed \(j,N\), if
the strict adjacent comparisons hold at one permissible \(c\), they
hold for the entire ray above it. A failure at some \(c\) rules out
a successful prefix at any smaller permissible \(c\).

The result does not supply the missing adjacent comparison at the
ordinary starting value \(c=1\). In particular a proof of that
comparison may concentrate on the signs at the lower row's roots.
Simple negative zeros of the successor and the distance-\(j\)
comparison are already consequences of the earlier history.

[Integer reconstruction](check_singleton.py) and [receipt](../verification/singleton.log) for the starting rows and signs.
