# All unit Gamma shapes at large negative marks

Use the notation of [the ordered recurrence](uniform.md), with
\(0\le\lambda\le a\le1\) and \(a>0\). Put
\[
 d_m=(a)_m/m!,\qquad
 C_m=\frac{[z^m](1-X(\rho z)+bz^j U_j(\lambda\rho z))^{-a}}{d_m}.
\]

**Theorem.** If \(j\ge10^{14}\) and \(jb\ge10^{14}\), a zero \(C_m=0\)
forces \(C_{m+1},\ldots,C_{m+j}\) to be strictly of one sign.
This includes the diagonal \(\lambda=a\) and all row indices.
The proof controls the variation of the recurrence with the row number.
The first delayed coefficient can be of order \(j\), and its ratio
to the next one can be of order \(1/a\).

## Coefficients and delayed tails

Let \(x=\lambda\rho\le\min(a,.7)\), and retain \(p_h,q_r,P_i\)
and (2) of the ordered proof. Define
\[
 g_{n,h}=\frac{n-h+ah}{n}\frac{d_{n-h}}{d_n}\quad(1\le h\le n),
 \qquad B_v=g_{j+v,j}\quad(v\ge0).
\]
The quotient \(g_{n,h+1}/g_{n,h}\) is
\[
 1+\frac{a(1-a)h}{(n-h-1+a)(n-h+ah)} .
\]
As \(g_{n,1}=1\), each weight is at least one and decreases weakly
with \(n\) at fixed \(h\). Its maximum is
\(a/d_h\le h\). Also \(g_{n,h}\le n/(n-h)\) when \(h<n\).
Consequently \(1\le B_v\le2\) for \(v\ge j\).
Cancellation gives
\[
 \frac{B_{v+1}}{B_v}
 =\frac{v+1+aj}{v+aj}\frac{v+a}{v+1}\frac{v+j}{v+j+a}
 \ge\frac{v+a}{v+1}.                                                \tag{1}
\]
For \(n\ge j\) we have
\[
              \sum_{h<j}p_h(g_{n,h}-1)\le100/n^2.                    \tag{2}
\]
Indeed through \(h\le n/2\) the quotient product gives
\(g_{n,h}\le\exp(2h^2/n^2)\le1+4h^2/n^2\).
For the remaining terms use \(g_{n,h}\le h\) and
\(p_h\le1/h!\), bounding \(n^2 h\) by \(4h^3\) there.
Both sums are below the stated constant even on extending them to all
positive indices.

Write \(C_n=0\) at negative indices, and
\[
 L_v=B_v\sum_{r=0}^v Q_{v,r} C_{v-r},\qquad
 Q_{v,r}=q_r g_{j+v,j+r}/B_v,\qquad W_m=\sum_{i=0}^{j-2}P_i C_{m-i}.
\]
Use \(L_v=0\) for \(v<0\). Logarithmic differentiation of the
generating function gives
\[
 C_n=\sum_{h<j}p_h g_{n,h} C_{n-h}-bL_{n-j},\qquad
 W_n-W_{n-1}=-bL_{n-j}+e_n,                                        \tag{3}
\]
where \(e_n=\sum_{h<j}p_h(g_{n,h}-1)C_{n-h}\) and \(h>n\) is omitted.
In particular, \(e_n\ge0\) if the short history is nonnegative, and
for \(n\ge j\) its absolute value is at most \(100/n^2\) times the
maximum absolute entry of that short history.

We have \(Q_{v,0}=1\) and
\[
 Q_{v,r}\le (2a/j)^r\quad(1\le r<v),\qquad
 Q_{v,v}\le (2a/j)^v/a\quad(v\ge1).
\]
In fact \(q_r\le(a/j)^r\), and the other ratio is at most
\(d_{v-r}/d_v\le v/(v-r)\le r+1\) if \(r<v\), or \(v/a\) if
\(r=v\). The same bounds apply to the quotient for an additional
\(r\) steps beginning at any index in the sum, with \(v\) replaced
by the remaining length. If the starting coefficient vanishes, all
subsequent ones vanish.

Put \(\delta=a/10\), \(E_0=1\), and
\[
 E_m=\sum_{l=0}^{m-1}\delta^l|C_{m-l}|+\delta^{m-1}|C_0|
 \quad (m\ge1).
\]
Thus \(E_m=|C_m|+\delta E_{m-1}\) for \(m\ge2\).
For \(v=m+k\), \(m,k\ge0\), the absolute sum in \(L_v/B_v\)
from indices strictly before \(m\) is bounded by
\[
                 (2/j)^k (20/j)E_m.                                \tag{4}
\]
Indeed compare the coefficient at \(m-l\) with \(\delta^l\)
for \(1\le l<m\), and with \(\delta^{m-1}\) at \(l=m\).
The sum from indices at or before \(m\) is at most \((2/j)^k E_m\)
when \(m\ge1\). The special weight at zero includes the possible
loss of the factor \(a\).

## Short propagation and the first run

The sequence with \(b=0\) satisfies
\[
                  .69\le C_n\le 1.4 .
\]
For the lower bound compare (3) to the ordered renewal recurrence.
For the upper bound expand in the number \(k\) of blocks, using
\(d_k/d_n\le n/k\) for \(1\le k\le n\). At \(n\ge1\) this gives
\[
 C_n\le [z^{n-1}]\frac{(X(\rho z))'}{1-X(\rho z)}\le \sum h p_h
 \le1.4
\]
by the ordered renewal bound. A unit impulse in the short recurrence
starting at an index \(s\ge j\) propagates at each of the next \(j-1\)
indices with value between \(.69\) and \(1.001\). The upper bound
follows by multiplying the row sums \(1+100/n^2\) from (2), and
the lower bound again follows by ordered comparison.

Use runs and changes of sign as in the ordered proof, starting the next
run at the first opposite sign or zero. The initial run has length
\(s\) between \(j\) and \(j+\lfloor .001j\rfloor\).
In fact, while positive and through index \(j+\lfloor .001j\rfloor\)
the entries are at most \(1.4\) by the positive short comparison.
At each index starting at \(j\), the decrement \(bL_{n-j}\) in (3)
is at least \(.69 b\). The total error from (2) is at most \(140/j\),
and \(W_{j-1}\le1.4^2\). Continuing through this interval would make
\(W\) negative.

For all subsequent runs starting at \(s\), denote signed magnitudes by
\(Y_i\), so \(Y_0\ge0\). We prove that every such run has length
between \(j\) and \(2j-3\), that \(Y_0=0\) forces \(Y_j>0\), and that
\[
 \begin{split}
 Y_i&>0,\quad Y_i\ge Y_{i-1}/2,\quad E_{s+i-1}\le10^5Y_i
                              &&(1\le i\le j-1),\\
 Y_l&\le 2Y_i                 &&(0\le l\le i\le j-1).
 \end{split}                                                     \tag{5}
\]
At the initial run, we use the bounds \(.69\le C_i\le1.4\)
for \(i<j\) in place of the last comparison, and
\(C_i\ge p_1 C_{i-1}\) there.

## Growth after a change of sign

Let the preceding run start at \(s_0\). Multiply the sequence by its
sign, so that \(Y_i=-C_{s+i}\). Set
\[
 d=s-s_0,\quad u=s-j\in[s_0,s_0+j-3],\quad
 Z_h=C_{s-h}\ (1\le h\le d),\quad A=C_{u+1},\quad F=b B_{u+1} A .
\]
We have \(A>0\), \(E_u\le10^5A\), \(C_u\le2A\),
\(C_{u+2}\ge A/2\), including when the preceding run is initial.
For \(0\le k<j\) put
\[
 S_k=\sum_{h=1}^d p_{h+k}g_{s+k,h+k}Z_h,\qquad
 f_k=bL_{u+k}-S_k ,
\]
omitting \(h+k\ge j\). The forcing \(f_k\) drives the short
recurrence on the new run. In particular \(Y_0=f_0\ge0\).
Comparison of the terms of \(S_k\) with \(S_0\) gives
\[
 S_k\le(1+k/j)\frac{x^k}{(k+1)!}S_0 .                              \tag{6}
\]
Indeed \(d_s/d_{s+k}\le(s+k)/s\), and
\((s-h+a(h+k))/(s-h+ah)\le1+k/s\).
The multipliers in (6) sum over \(k\ge1\) to at most
\(.451 x/.7\), and over \(k\ge3\) to at most \(.017(x/.7)^3\).
For \(k\ge1\) the loss in replacing \(b L_{u+k}\) by the lower
bound \(b B_{u+k}C_{u+k}\) sums to less than \(10^{-6} F\), by
(4), monotonicity of \(B\), and \(E_u\le10^5 A\).

The following estimates hold uniformly:
\[
 f_1\ge .25 F,\qquad f_2\ge .21 F,\qquad
 \sum_{3\le k<j}f_k^-\le .05 F,\qquad
 \sum_{k\ge1} S_k\le 1.4 F .                                       \tag{7}
\]
Here and below a sum of the \(S_k\) stops at \(j-1\).
To check them split at the initial run.

* If \(s_0>0\), then \(u\ge j\) and
  \(S_0\le bL_u\le 2.01 F\) by (1), (4), (5). In units of \(F\)
  the main terms in \(bL_{u+1},bL_{u+2}\) are at least \(1,.499\).
  Apply (6).
* If \(s_0=0\) and \(u\ge1\), then
  \(S_0/F\le 2.91/(1+a)\) by (1), (4) and
  \(C_u/A\le1/.69\). The two main terms are at least
  \(1,(2/3)\cdot.69\), respectively. In (6) use
  \(x/(1+a)\le1/2\), \(x^2/(1+a)\le.35\) and
  \(.017\cdot2.91<.05\).
* If \(u=0\), then \(C_0=1,\ C_1=p_1=\rho\) and
  \(S_0/F\le1/(a\rho)\) by (1).
  The main terms are at least \(1,.69/2\). Use
  \(x/(a\rho)=\lambda/a\le1\) and \(x^2/(a\rho)\le.7\).
  In particular \(\sum_{k\ge3}S_k/F\le .017/.7\).

With \(G_i=\sum_{k=0}^i f_k^+\), short propagation and (7) give
\[
                    .58 G_i\le Y_i\le1.001 G_i .                   \tag{8}
\]
Indeed before index three all forcings are positive or zero.
Thereafter \(G_i\ge .46 F\) and
\(.69 G_i-1.001\cdot.05 F\ge .58G_i\).
This proves strict positivity for the first \(j-1\) entries after the
start and the last line of (5). For \(i=1,2\),
\(Y_i\ge .69 Y_{i-1}\). For later \(i\), use
\(Y_{i-1}\ge.58\cdot.46 F\) and
\(Y_i\ge.69Y_{i-1}-.05 F> Y_{i-1}/2\).

If \(Y_0=0\), the delayed sum \(L_s\) in the previous sign
convention is nonnegative. Its term with \(r=j-1\) has entry
\(A\), and its subsequent absolute tail, after dividing by
\(B_s Q_{s,j-1}\) when nonzero, is at most \((2/j)E_u\)
if \(u\ge1\), and at most \(2/j\) if \(u=0\). In the latter case
this is the single additional step down to \(C_0=1\), compared to
\(A=\rho\ge.69\).
This follows from the additional-step quotient estimate preceding
(4). Equation (3) gives \(Y_j>0\).

Write \(V_k=B_{u+k}Z_{j-k}\) for \(0\le k<j\). For \(i\ge1\),
(7) and (4) show that \(G_i\) is at least the larger of
\(.25 F\) and \(b\sum_{k=1}^iV_k-1.401 F\).
Consequently
\[
 Y_i\ge .035 b\sum_{k=t}^i V_k\quad(1\le i<j),\qquad
 t=\begin{cases}1&s_0=0,\\0&s_0>0.\end{cases}                      \tag{9}
\]
Here \(b V_0\le2.01 F\) if \(s_0>0\), and
\(.58\cdot.25>.035(1.651+2.01)\).

## Backward comparison

We prove the history bound in (5), and the following estimates when
\(s_0>0\):
\[
 |L_v|\le4.1 A\quad(s_0\le v\le u),\qquad
 Z_h\le12 h bA\quad(1\le h\le d).                                  \tag{10}
\]
In this case all entries from \(s_0\) through \(u\) are bounded by
\(2A\) and \(E_{s_0}\le2\cdot10^5 A\) by (5). Apply (4) at
\(m=s_0\) and use \(B_v\le2\) to obtain the first bound.
Since \(g_{s,h}\ge1\), the tail comparison for \(P_i\) gives
\[
 W_{s-1}\le S_0/p_1\le2.01 F/.69\le6 b A .
\]
Put \(i_0=s_0+j-1\). For \(s-h\ge i_0\), summing (3) backwards,
the short error has the favorable sign. Thus
\[
 Z_h\le W_{s-h}\le W_{s-1}+b\sum_{r=1}^{h-1}L_{u-r}\le 6h b A .
\]
For earlier indices of the run use \(C_i\le2 C_{i_0}\) from (5).
This proves (10). Summing the geometric weights gives
\(E_{s-1}\le16 bA\). The tail from before \(s_0\) costs at most
\(\delta^{d-1} E_{s_0}\), and \(jb\ge10^{14}\).

When \(s_0=0\), the older history is uniformly bounded by \(1.4\)
in magnitude. We give the needed comparison to \(F\), which can be
small. At \(u=0\), \(bB_0\ge S_0\ge.69^2\), so
\(F=b B_1\rho\ge .69^3 a\) by (1), and
\(E_{s-1}\le3\le 50F/a\). For \(u\ge1\),
\(W_{s-1}\le S_0/p_1\le 4.3F\).
For \(0\le r\le u\), (1) telescopes to give
\[
        B_{u-r}/B_{u+1}\le (r+2)/a .
\]
Indeed when \(u-r>0\) one may use \((u+1)/(u-r)\le r+2\);
at zero the first factor costs \(1/a\). Since
\(|L_v|\le2 B_v\) for \(0\le v\le u\), the backward sum above
gives \(Z_h\le10h^2 F/a\) when \(s-h\ge j-1\), using
\(A\ge.69\). The earlier terms are at most
\((1.4/.69)C_{j-1}\), so \(Z_h\le30 h^2 F/a\) throughout.
Summation gives \(E_{s-1}\le 50 F/a\), including the special weight
of the initial entry. This also covers \(u=0\).

In all cases \(E_s\le Y_0+5F\), while
\(Y_1\ge .69Y_0+.25F\). The remaining history inequality in (5)
now follows at \(i=1\) and propagates using
\(E_{s+i}=Y_i+\delta E_{s+i-1}\) and \(Y_{i+1}\ge Y_i/2\).

## The length bound

Put
\[
 T=\sum_{k=0}^{j-1} V_k,\qquad
 H=\sum_{k=t}^{j-1}(j-k-2)_+ V_k .
\]
We prove
\[
                            T\le .003 bH.                           \tag{11}
\]
First let \(s_0=0\), so that \(t=1\) and \(u\le.001 j\).
With \(K=\lfloor j/2\rfloor\), the sum
\(R=\sum_{k=1}^K V_k\) is at least \(.69 K B_{u+K}\ge.34 j\),
since all corresponding indices are below \(j\).
The term \(V_0\) is at most \(1.4j\) and the terms after \(K\)
sum to at most \(1.4(j-K-1) B_{u+K}\) by (1).
Thus \(T\le8R\) and \(H\ge(j-K-2)R\ge.06 j T\), proving (11).

When \(s_0>0\), \(t=0\), all \(B_{u+k}\) are between one and two,
and \(H\ge (j-3)A\). We also have
\[
                         H\ge .001 j A/b .                          \tag{12}
\]
For \(b\ge .002\) this follows already. Otherwise let
\(N=\lfloor .04/b\rfloor\), so \(20\le N\le .04j/10^{14}\).
From \(i=u+1\) through \(u+N\), entries up to and including
\(i_0=s_0+j-1\) are at least \(A/2\) by (5).
For later indices of this interval,
\[
 W_i\ge W_{i_0}-4.1 bNA\ge .33 A
\]
by (3) and (10), since \(e_n\ge0\) at those steps.
Sum \(C_i\) up to \(i_0\) and \(W_i\) thereafter on the interval.
Each entry in the interval has weight at most
\(\sum P_l\le1.4\). Contributing older entries have indices at
least \(s_0\), and their total contribution is at most
\(2A\sum l P_l\le A\). Thus
\[
             1.4\sum_{i=u+1}^{u+N} C_i\ge(.33N-1)A\ge.28N A .
\]
Each of these entries has weight at least \(j-N-2\) in \(H\),
which gives (12).

In \(T\), terms with \(j-k\ge 2+1000/b\) sum to at most
\(.001 bH\). The remainder is bounded by
\(12 b A(3+1000/b)^2\) using (10) and \(B_{u+k}\le2\).
For \(b\le1\) this is at most \(1.3\cdot10^7 A/b\), below
\(.001 bH\) by (12) and \(jb\ge10^{14}\).
For \(b>1\) it is at most \(1.3\cdot10^7 bA\), below
\(.001 bH\) by \(H\ge(j-3)A\). This proves (11).

## Completing the induction

We have
\[
                  \sum_{k=0}^{j-1}|L_{u+k}|\le2T,\qquad
                  E_{s-1}\le2T .                                   \tag{13}
\]
For the first estimate retain the positions \(u,\ldots,u+k\)
in \(L_{u+k}\). By monotonicity of \(B\) and the bounds on \(Q\),
their total contribution is at most \((1+4/j)T\).
The older tail costs at most \((40/j) B_u E_u\) by (4).
If \(s_0=0\), use \(B_u\le j, E_u\le3,T\ge .34j\).
Otherwise use \(B_u\le2,E_u\le10^5 A,T\ge A\).
The second estimate follows by summing the last \(j\) absolute
entries with weight at most one, and bounding the older contribution
by \(\delta^{j-1}E_u\).

Suppose that the new run remains positive through \(s+2j-3\)
after its possibly zero start. Write \(\widetilde W,\widetilde L\)
in that new sign convention, and \(M=\max_{0\le i\le2j-3}Y_i\).
For \(i<j\), (8) and (13) give \(Y_i\le 3 bT\).
The increments from the short errors in (3) are bounded above by
\(100 M/j^2\) throughout, since older entries of the opposite sign
in the short history have nonpositive contribution. For
\(0\le i\le j-3\), (4) including the endpoint at \(m=s-1\)
and \(B_{s+i}\le2\) give
\[
                 \widetilde L_{s+i}\ge Y_i-4(2/j)^{i+1}T .
\]
Summing (3) from \(\widetilde W_{s-1}\le0\) and using (13), we
obtain, at every \(j-1\le l\le2j-3\),
\[
 Y_l\le\widetilde W_{s+l}
 \le 2 bT+16 bT/j+200 M/j
                  -b\sum_{i=0}^{l-j}Y_i .
\]
This implies \(M\le 3 bT\). At the terminal index,
(9) gives \(\sum_{i=0}^{j-3}Y_i\ge.03 bH\).
Indeed the multiplicity of \(V_k\) in the double sum is
\((j-k-2)_+\) except for \(k=0\), if present, where it is \(j-3\).
We conclude
\[
     \widetilde W_{s+2j-3}\le 3 bT-.03 b^2 H<0
\]
by (11). This contradicts positivity of its entire short history.
Every new run therefore ends by \(s+2j-4\), as required. The
induction proves the theorem.
