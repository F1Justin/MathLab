# Directed interlacing at the ordered point for \(15\le j\le59\)

**Theorem.** For each integer \(15\le j\le59\), the rows
\[
 R_n(y)=[z^n]\left(1-\sum_{h=1}^{j-1}z^h/h!
                      -y\sum_{h\ge j}z^h/h!\right)^{-1},
 \qquad n\in\mathbb Z_{\ge0},
\]
have simple negative roots and strictly interlace at every distance
\(1,\ldots,j\). The later row has the larger rightmost root whenever
the earlier row is nonconstant. We use the empty-root convention for
constants. Together with [the large-cutoff argument](ordered-sixty.md)
this covers all \(j\ge15\) at the ordered point.

The proof uses the signs at one fixed negative mark. After a change
of sign, a comparison of sums controls the next two blocks. Farther
along the same run, a finite polynomial multiplier turns any failure
of a local growth estimate into a contradiction. The only finite
checks are rational coefficient inequalities for the 45 cutoffs.
They are given in [check_medium.py](check_medium.py).

## Renewal bounds

Let \(\rho>0\) be the unique solution of
\(\sum_{h=1}^{j-1}\rho^h/h!=1\). Write
\[
 p_h=\rho^h/h!\quad(1\le h<j),\quad X(z)=\sum p_hz^h,\quad
 Q(z)=\sum_{i\ge0} q_i z^i,\quad q_i=\frac{j!\rho^i}{(j+i)!},
 \qquad P(z)=\frac{1-X(z)}{1-z}.
\]
Outside the indicated range put \(p_h=0\). At \(y<0\), put
\(b=-y\rho^j/j!>0\) and
\[
 C_n=\rho^n R_n(y),\qquad C(z)=\frac1{\Delta_b(z)},\qquad
 \Delta_b(z)=1-X(z)+b z^jQ(z).
\]
Extend entries to negative indices by zero. Products represent
convolutions. For \(W=PC,\ L=QC\) and \(n\ge1\),
\[
 C_n=\sum_h p_h C_{n-h}-bL_{n-j},\qquad
 W_n-W_{n-1}=-bL_{n-j}.                                           \tag{1}
\]
Write \(P_i=[z^i]P,\ \mu=P(1),\ x=.694,\ d=x/(j+1)\).
We will use
\[
 \begin{gathered}
 \rho_-:=.69314718<\rho<.69314719=:\rho_+,\qquad q_{i+1}\le d q_i,\\
 P_i=\sum_{h>i}p_h\le p_{i+1}/\rho\le x^i/(i+1)!,
 \qquad q_i\le P_i\quad(0\le i\le j-2),\\
 1.386<\mu<1.39,\qquad P'(1)<.49 .                               \tag{2}
 \end{gathered}
\]
The root bounds follow by the exponential series at \(\rho_-\)
and its degree 14 truncation at \(\rho_+\).
For the upper bound on \(P_i\) when \(i\le j-2\), compare
\(p_{i+h}/p_{i+1}\) with \(p_h/p_1\) and sum over \(h\ge1\).
For \(i\ge j-1\), \(P_i=0\).
For \(1\le i\le j-2\), use
\((i+1)!/(j+1)^i\le2/(j+1)<\rho\) to get \(q_i\le p_{i+1}\).
Finally \(\mu=X'(1)\) and \(P'(1)=X''(1)/2\).

Let \(D=(1-X)^{-1}\), \(U=QD\).
Then \(D_0=U_0=1\), and for \(n\ge1\)
\[
                     .693\le D_n\le.73,\qquad .693\le U_n\le.8.     \tag{3}
\]
For the lower bound on \(D_n\), use
\(D_n\ge p_n+\rho\sum_{h<n}p_h\ge\rho\) by (2).
For the upper bound, check the first five terms and then use
\(.27p_n\le(.73-x)p_{n-1}\) for \(n\ge6\), keeping the
\(D_1\) term separately. The upper bound on \(U_n\) follows from
\(U_1\le x+d\) and \(U_n\le.73/(1-d)+.27d^2\) for \(n\ge2\).

## Small marks and the signed tail

Set \(\beta=.48,\ c=1-1/j\). If \(b\le\beta/j\), every entry
is positive. Induct on \(W_n\ge cW_{n-1}>0\) and
\[
                    .671W_n\le C_n\le.742W_n\quad(n\ge1).
\]
Before \(j\) use (3), since \(W_n=1\). At \(n=j\), \(W_j=1-b\).
For \(n>j\), write \(k=n-j\). By the earlier estimates
\[
 L_k\le B W_k,\quad B=\frac{.742}{1-d/c}+.258(d/c)^2,\qquad
                      \beta B<c^{j-1}.
\]
Here \(k=1\) uses \(x+d/c\le B\), and for \(k\ge2\) the extra
term accounts for \(C_0\). Thus (1) gives \(W_n\ge cW_{n-1}\).
For \(n\ge j\), (2) gives
\[
 C_n\ge \rho W_{n-1}-bL_{n-j}
       \ge(1-.307/c)W_n\ge.671 W_n.
\]
Since \(W\) is nonincreasing through this step,
\(C_n=W_n-\sum_{h\ge1}P_h C_{n-h}\le(1-.671(\mu-1))W_n<.742W_n\).

Now let \(b>\beta/j\). Start the first run at zero. At the first
later opposite entry or zero start a new run and reverse the sign.
At a run starting at \(s\) orient the sequence so its new sign is
positive, multiplying all entries by the same sign. If \(s>0\),
suppose the preceding run included at least \(j\) positions with
its last entry strict. For \(v\ge0\), write
\[
                 a_v=-\sum_{h\ge1} q_{v+h} C_{s-h}.
\]
At \(s=0\) take \(a_v=0\). In either case, with \(\tau=.05\),
\[
                         0\le a_{v+1}\le\tau a_v .                 \tag{4}
\]
For \(s>0\) the maximum of \(2^n|C_n|\) for \(0\le n<s\) occurs
among the last \(j\) positions. At an earlier maximizing index
\(n\), solve (1) at \(n+j\) for \(bC_n\), obtaining a contradiction
from
\[
 \frac{1+X(2)}{b\,2^j}+Q(2)-1
        <\frac{5j}{\beta 2^j}+\frac{2d}{1-2d}<1.
\]
Hence \(2^{-h}|C_{s-h}|\le M:=\max_{1\le l\le j}2^{-l}|C_{s-l}|\).
In \(a_v\) the first \(j\) terms are nonnegative and their sum
is at least \(M 2^j q_{v+j}\), since \(2^h q_{v+h}\) decreases.
The absolute sum beyond them is at most \(\theta/(1-\theta)\)
times that first sum, where \(\theta=2x/(2j+1)\).
The first sum for \(a_{v+1}\) is at most \(x/(j+2)\) times that
for \(a_v\), and \(x/((j+2)(1-2\theta))<\tau\). This proves (4).

## Growth within a run

Let \(g=s+j-1,\ \eta=.4\). At the start of the run we will know
that \(C_s\ge0,\ C_i>0\) for \(s<i\le g\), and
\(C_{i+1}\ge\eta C_i\) for \(s\le i<g\).
Define \(C^+\) by retaining the entries from \(s\) onward and
setting earlier entries to zero. Put \(H=PC^+\) and \(f=\Delta_b C^+\).
Use absolute indices for \(f\). On \(s\le l\le g\) the initial
conditions also include
\[
 G_l=\sum_{v=s}^l f_v^+,\qquad
             \sum_{v=s}^l f_v^-\le.13G_l,                         \tag{5}
\]
where \(a^\pm=\max(\pm a,0)\). If \(C_s=0\), we require
\(C_{s+j}>0\) as well. The first run satisfies all these
conditions by (3) and \(f_0=1,\ f_n=0\) for \(n>0\).

Suppose a run ends at \(t\ge g\). We claim
\[
              C_{i+1}\ge\eta C_i\quad(s\le i\le t-j+2).            \tag{6}
\]
Assume a first failure at \(i\ge g\), and set
\[
        p=i-j+1,\qquad M=i+j-2=p+2j-3\le t .
\]
On the initial block \(s\le l\le g\), we have
\[
 \begin{split}
 C_l&=(Df)_l\le G_l,\qquad H_l=\sum_{v=s}^l f_v\ge.87G_l,\\
 L_l&=(Uf)_l-a_{l-s},\qquad
                .56G_l\le (Uf)_l\le G_l.                           \tag{7}
 \end{split}
\]
These follow from (3), (5), and the fact that a delay from the
current block cannot arrive before \(s+j\). Also \(H_l=W_l\)
for \(l\ge g\).

### The first two blocks

Consider \(s\le p\le s+j\). The first recurrence in (1) and (2)
give \(bL_p>(\rho-\eta)W_i>.293W_i\) at a failure.
Since \(W_i-W_M=b\sum_{v=p}^{p+j-3}L_v\) and \(W_M>0\),
the inequality \(.293\cdot3.42>1\) then precludes
\[
                 \sum_{v=p+1}^{p+j-3} L_v\ge2.42 L_p.              \tag{8}
\]
We prove (8). If \(p\le s+2\), the interval lies in the initial
block. Since \(a_{p-s}\le G_p\) by \(L_p>0\), use (4), (7)
and \(.56(j-3)-\tau/(1-\tau)>2.42\).

For the remaining cases \(M\ge g+j\). Write
\[
       \gamma_h(l)=\frac{.56(l-h)}{.8h+.2+.56(l-h)}
                       \qquad(1\le h<l).
\]
For \(v=0,1\), \(l=j-v\), we have
\[
                  W_{g+v+h}\ge\gamma_h(l)\,W_{g+v}.               \tag{9}
\]
To see this, split \(L_{s+v},\ldots,L_g\) into sums \(B_1,B_2\)
of lengths \(h,l-h\), and put \(w=s+v+h-1\).
The part of \(B_1\) from \(Uf\) is at most \((.8h+.2)G_w\),
since \(U_0=1,\ U_n\le.8\) for \(n\ge1\). The corresponding part
of \(B_2\) is at least \(.56(l-h)G_w\).
The sum of the \(a\)'s subtracted from \(B_2\) is at most
\(\tau^h/(1-\tau)\) times the sum subtracted from \(B_1\), by (4).
Since \(h\tau^{h-1}\le1\), this factor is at most
\(\tau/(h(1-\tau))<.56/h\le k:=.56(l-h)/(.8h+.2)\).
Hence \(B_2\ge kB_1\).
Since \(W_{g+v}>b(B_1+B_2)\) by \(W_{g+j}>0\),
equation (1) gives (9).

For the interval \(I=[p+1,p+j-3]\), all entries contributing to
\(H=PC^+\) on \(I\) are nonnegative. Thus
\[
          \mu\sum_{v\in I} C_v\ge
             \sum_{v\in I} H_v-.49\max_{s\le v\le p} C_v .         \tag{10}
\]
Indeed the terms from before the interval cost at most
\(\sum h P_h=P'(1)<.49\) times that maximum. Also
\(L_v\ge C_v-a_{v-s}\) on \(I\).

If \(p\le g\), (7), (9) and the decrease of \(\gamma_h(j)\)
give \(H_{p+h}\ge.87G_p\gamma_h(j)\) for \(1\le h\le j-3\).
The maximum in (10), \(L_p\) and \(a_{p-s}\) are all at most \(G_p\).
If \(p=g+1\), use (9) first at \(v=0,h=1\) to obtain
\(G_g\le1.31H_p\). Thus the maximum in (10) is at most
\(1.31H_p\). By (2)
\[
    L_p+a_{p-s}\le H_p+(d^{j-1}+d^j)G_g\le1.001H_p.
\]
Now (9) at \(v=1\) gives \(H_{p+h}\ge H_p\gamma_h(j-1)\).
Consequently the two lower bounds on the left side of (8) divided
by \(L_p\) are respectively
\[
 \frac{.87\sum_{h=1}^{j-3}\gamma_h(j)-.49}{1.39}
     -\frac{\tau}{1-\tau},\qquad
 \frac{\sum_{h=1}^{j-3}\gamma_h(j-1)-.49\cdot1.31}{1.39\cdot1.001}
     -\frac{\tau}{1-\tau}.
\]
Both exceed \(2.42\), proving (8).

### Later positions

Now \(p\ge s+j+1\). Put \(r=j-3,\ N=2j-2\) and define
\[
 A_n=[z^n]\,\frac{1}{(1-\eta z)(1-X(z))}.
\]
We need a power series \(B(z)=\sum B_n z^n\) with
\[
 \begin{gathered}
 B_n=A_n\ (0\le n<r),\qquad B_r=0,\qquad
 B_n\ge\eta^n\ (n>r),\qquad B_{r+1}-\eta^{r+1}>.3,\\
 B_n=\eta^n\ (n\ge N),\qquad
 [z^n]\,\Delta_b B\ge\eta^n\quad(n>r).                             \tag{11}
 \end{gathered}
\]
Here is the rational construction in the accompanying script.
For \(n<r\), bound \(B_n=A_n\) below and above by evaluating the
positive recurrence for \(A_n\) at \(\rho_-,\rho_+\), respectively.
At \(r\) both bounds are zero. Denote the bounds by
\(\underline B_n,\overline B_n\). For \(r<n<N\) set both bounds
and \(B_n\) equal to \(\eta^n+\max(0,E_n)\), with
\[
 E_n=\sum_{h=1}^{j-1}\frac{\rho_+^h}{h!}\overline B_{n-h}
    -\frac{\beta}{j}\sum_{k=0}^{n-j}
          \frac{j!\rho_-^k}{(j+k)!}\underline B_{n-j-k}.
\]
Negative indices mean zero. From \(N\) onward set both bounds
and \(B_n\) to \(\eta^n\). The finite checks verify \(E_n\le0\)
for \(N\le n\le N+j-2\) and the stated lower bound at \(r+1\).
For \(n\ge N+j-1\) all the short terms use the geometric tail.
The single delayed term \((\beta/j) B_{n-j}\) dominates them
since \(\beta/j>9\eta^j\), \(X(1/\eta)<9\) and \(n-j>r\).
This proves (11).

Let \(V=(1-\eta z) C^+\). Then \(V_l\ge0\) for \(l\le i\) and
\(V_{i+1}<0\) at the first failure. The coefficients of
\(\Delta_b B-(1-\eta z)^{-1}\) vanish before \(r\), equal \(-A_r\)
at \(r\), and are nonnegative later. Since \(M-r=i+1\),
\[
       [z^M]\Delta_b B V\ge C_M-A_rV_{i+1}>0.                      \tag{12}
\]
For \(n\ge s+j\), all short terms in (1) are retained in \(C^+\).
Thus \(f_n=b((QC^+)_{n-j}-L_{n-j})=b a_{n-s-j}\).
Since \(M-N=p-1\ge s+j\), throughout the
indices used below \(f_n\ge0,\ f_{n+1}\le\tau f_n\).
The same coefficient in (12) is
\[
       [z^M](1-\eta z)Bf
       = f_M+\sum_{n=0}^{N-1}(B_n-\eta^n)
                    (f_{M-n}-\eta f_{M-n-1}).
\]
Only the initial \(f_M\) and the term \(n=r\) can be positive.
The former is at most \(\tau^2 f_{M-2}\), absorbed by the term
\(n=1\) since \((\eta-\tau)\rho>\tau^2\).
The latter is at most \(\eta^{r+1} f_{M-r-1}\), absorbed by the
term \(n=r+1\) since \(.3(\eta-\tau)>\eta^{r+1}\).
This contradicts (12) and completes (6).

## Crossing to the next run

Put \(s'=t+1,\ u=s'-j\ge s\). Keep the old orientation for the
moment. For \(0\le k<j\) set
\[
 S_k=\sum_{h=1}^{j-1-k}p_{h+k}C_{s'-h},\qquad
 F_k=b L_{u+k}-S_k.
\]
Then \(F_0=-C_{s'}\ge0,\ bL_u\ge S_0>0\), and
\(0\le S_k\le x^k S_0/(k+1)!\).
By (6) the entries of \(V=(1-\eta z) C^+\) are nonnegative
through \(u+2\). Applying \(Q\) and using (4) gives
\[
                  L_{u+1}\ge\eta L_u,\qquad
                  L_{u+2}\ge\eta L_{u+1}.
\]
Also, by summing (6) backwards,
\[
 a_{u-s}\le(QC^+)_u\le C_u/(1-d/\eta)\le1.13 C_u,
 \qquad L_{u+1}\ge(\eta-1.13\tau)C_u.
\]
Hence \(a_{u-s}\le3.4 L_{u+1}\).
Set \(J=bL_{u+1}>0\). The preceding bounds imply
\[
 \begin{split}
 F_1/J&\ge1-x/(2\eta)\ge.132,\qquad
 F_2/J\ge\eta-x^2/(6\eta)\ge.199,\\
 \sum_{k=3}^{j-1} F_k^-/J&\le .017/\eta+3.4\tau^3/(1-\tau)<.043,\\
 \max_{3\le k<j}F_k^-/J&\le x^3/(24\eta)+3.4\tau^3<.036 .
 \end{split}
\]
Here \(\sum_{k\ge3} x^k/(k+1)!<.017\), and for \(k<j\)
the contribution to \(L_{u+k}\) from the current run is nonnegative.

In the new orientation \(Y_k=-C_{s'+k}\), the initial forcing
is exactly \(F_k\) for \(0\le k<j\) by (1).
Therefore \(Y_k=\sum_{l=0}^k D_{k-l} F_l\).
The negative forcing in any prefix is at most \(.13\) times
the positive forcing, since it only starts at step three and
\(.043<.13\cdot.331\). This is (5) for the new run.
In particular \(Y_1>0\) and \(Y_k\ge.56\cdot.331J\) for
\(2\le k<j\). At steps one and two \(Y_k\ge\rho Y_{k-1}\).
After that,
\[
       Y_k\ge\rho Y_{k-1}-.036J>\eta Y_{k-1}\quad(3\le k<j).
\]
The signed tail property (4) applies at \(s'\) because the old
run included at least \(j\) positions. If \(Y_0=0\), the delayed
term at \(s'+j\) in the new orientation is nonnegative by (4),
and the short terms give \(Y_j>0\). This completes the run induction.

## Directed interlacing

At any negative real zero of \(R_m\), the previous entry is nonzero, and
the next \(j\) entries have its opposite sign. Induct on the later
index \(n\) of a pair \(m<n\le m+j\). If \(m<j\), the later row
has degree at most one. Otherwise order the roots \(\xi_l\) of
\(R_m\) from right to left, starting at \(l=1\).
The earlier pair \(R_{m-1},R_m\) gives
\(\operatorname{sgn} R_{m-1}(\xi_l)=(-1)^{l-1}\).
By the run argument \(R_n(\xi_l)\) has sign \((-1)^l\).
Since \(R_n\) has positive constant and leading coefficients
and degree \(\lfloor n/j\rfloor\), it has one root between zero
and \(\xi_1\), one in each successive gap and one farther left
if the degree increases. The degree count proves simplicity and
the required orientation.
