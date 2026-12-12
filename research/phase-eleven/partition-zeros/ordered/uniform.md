# Sign runs in the ordered recurrence at large negative marks

For \(0\le\lambda\le1\), take
\[
 X(z)=\sum_{h=1}^{j-1}\lambda^{h-1}z^h/h!,\quad X(\rho)=1,
 \qquad U_j(v)=\sum_{r\ge0}j!v^r/(j+r)!.
\]
Here \(\rho>0\), and at \(\lambda=0\) use \(X(z)=z\). Put
\[
 C_m=[z^m](1-X(\rho z)+bz^jU_j(\lambda\rho z))^{-1}.
\]

**Theorem.** If \(j\ge10^{10}\) and \(jb\ge 10^9\), no two of the
numbers \(C_m\) at positive distance at most \(j\) vanish together.
The result holds for all \(m\ge0\) and all \(0\le\lambda\le1\).

We show that for every fixed mark the signs occur in runs of lengths
between \(j\) and \(2j-3\). A zero starts the next run and forces
strict signs at all of the next \(j\) positions. The upper bound on
length ensures that at the next change of sign the delayed term
comes from the first \(j\) positions of the preceding run.

## Two recurrences

Write \(p_h=\rho(\lambda\rho)^{h-1}/h!\) for \(1\le h<j\),
\(q_r=j!(\lambda\rho)^r/(j+r)!\) and \(P_i=\sum_{h>i}p_h\).
Put \(C_m=0\) for negative indices, \(C_0=1\), and
\[
 L_m=\sum_{r\ge0}q_r C_{m-r},\qquad W_m=\sum_{i=0}^{j-2}P_i C_{m-i}.
\]
Then at \(m\ge1\)
\[
 C_m=\sum_{h=1}^{j-1}p_h C_{m-h}-b L_{m-j},\qquad
 W_m-W_{m-1}=-bL_{m-j}.                                            \tag{1}
\]
We use the following bounds:
\[
 \begin{gathered}
 P_0=1,\quad p_1\ge .69,\quad P_i\le p_{i+1}/p_1,\quad
 \sum_i P_i\le 1.4,\quad \sum_i iP_i\le .5,\quad q_{r+1}\le q_r/j,\\
 p_{h+k}\le r_k p_h,\qquad r_k=.7^k/(k+1)!\ (k\ge 0),\quad
 \sum_{k\ge1}r_k<.45,\quad \sum_{k\ge3}r_k<.017 .
 \end{gathered}                                                     \tag{2}
\]
In fact \(x=\lambda\rho\le.7\) since the sum of the first four positive
terms of the exponential there exceeds one.
Thus \(p_1\ge x/(e^x-1)>.69\), with the continuous value at zero.
The tail bound follows by comparing consecutive ratios with those
starting at \(p_1\). The mean of the truncated law \(p_h\) is bounded
by the untruncated mean \(x/(1-e^{-x})<1.4\), and the second factorial
moment is at most \(x\) times the mean. The remaining estimates follow
by the factorial ratios or the positive exponential series.

Let \(D_i\) denote the renewal sequence obtained by putting \(b=0\).
Then \(.69\le D_i\le1\) for \(i\ge0\). For the lower bound,
induct with \(D_i\ge p_i+p_1\sum_{h<i}p_h\ge p_1\) using (2),
where \(p_i=0\) for \(i\ge j\).

## Inductive conditions

Start the initial run at zero with positive sign. At the first later
entry with the opposite sign or value zero start a new run and reverse
the sign. Continue with this convention. In a run starting at \(s\),
let \(Y_i\) be \(C_{s+i}\) multiplied by that run's sign. Also write
\(E_m=\sum_{r\ge0}10^{-r}|C_{m-r}|\).

For the first \(j\) indices of each run we prove
\[
 \begin{split}
 Y_i&>0,\quad Y_i\ge Y_{i-1}/2,\quad E_{s+i-1}\le10^4Y_i
                                    &&(1\le i\le j-1),\\
 Y_l&\le 2Y_i                      &&(0\le l\le i\le j-1).
 \end{split}                                                       \tag{3}
\]
Each run must end by index \(s+2j-4\). If \(Y_0=0\), we will also have
\(Y_j>0\). These assertions hold for the initial run. Its first \(j\)
terms are \(D_0,\ldots,D_{j-1}\), and
\(W_{2j-3}=1-b\sum_{i=0}^{j-3}L_i\le1-.69 b(j-2)<0\), so that
some term through \(2j-3\) must have changed sign.

Take a new run at \(s\), with the previous run starting at \(s_0\).
Multiply the whole sequence by the sign of the previous run in what
follows, so its entries are nonnegative there. In particular
\(Y_k=-C_{s+k}\). By induction
\[
 j\le d=s-s_0\le 2j-3,\qquad u=s-j\in[s_0,s_0+j-3].
\]
Set \(Z_h=C_{s-h}\) for \(1\le h\le d\), and
\(A=C_{u+1}=Z_{j-1}>0\). The position of \(u\) gives
\[
 C_u\le2A,\qquad C_{u+2}\ge A/2,\qquad E_u\le10^4 A.                 \tag{4}
\]

## Lower length bound

For \(0\le k<j\) put \(M_k=L_{u+k}\),
\(S_k=\sum_{h=1}^d p_{h+k}Z_h\), with zero extension of \(p\).
Then
\[
 \left|M_k-\sum_{r=0}^k q_r C_{u+k-r}\right|
                  \le 10^5 A j^{-k-1},\qquad S_k\le r_k S_0.       \tag{5}
\]
This uses \(E_{u-1}\le10E_u\) and (4) for the tail before \(u\). All terms retained in
the sum are nonnegative. Write \(f_k=bM_k-S_k\). By (1),
\[
 Y_i=\sum_{k=0}^i D_{i-k} f_k\quad(0\le i<j).
\]
Here \(Y_0=f_0\ge0\), so \(S_0\le bM_0\le2.01 b A\). Equations
(2), (4), (5) give
\[
 f_1\ge .28 bA,\qquad f_2\ge .32 bA,\qquad
 \sum_{3\le k<j}f_k^-\le .04 bA,                                  \tag{6}
\]
where \(f^- =\max(0,-f)\). Thus, with \(F_i=\sum_{k\le i} f_k^+\),
\[
                 F_i/2\le Y_i\le F_i.                               \tag{7}
\]
Indeed \(Y_i\ge .69 F_i-\sum_{k\le i}f_k^-\), with no loss before
the third step and \(F_i\ge.60 bA\) thereafter. This proves positivity
after the start and the second line of (3).
For \(i=1,2\), \(Y_i\ge p_1Y_{i-1}\). For \(i\ge3\), use
\(Y_{i-1}\ge.30bA\) and (6) to obtain
\(Y_i\ge.69Y_{i-1}-.04 bA>Y_{i-1}/2\).

We will also need, for \(1\le i<j\),
\[
                 Y_i\ge .075 b\sum_{k=0}^i Z_{j-k}.                \tag{8}
\]
At \(i=1\), (6) gives \(Y_1\ge .28 bA\) and the sum is at most
\(3A\). At \(i\ge2\), write \(P=\sum_{k=1}^i Z_{j-k}\ge1.5 A\).
Using only \(f_1,\ldots,f_i\) in \(F_i\), (2) and (5) give
\(F_i\ge b(P-.91A)\). This is at least \(.15 b(P+2A)\).
Now use (7).

If \(Y_0=0\), then \(L_s\le0\) in the new sign convention
(i.e. after multiplying by the new sign). Indeed in the previous
sign convention \(L_s\) contains \(q_{j-1}A\) with nonnegative
terms up to distance \(j-1\), and the remaining absolute tail is
at most \(q_{j-1}10^4 A/j\) by (4). This includes \(q_{j-1}=0\).
The positive short terms in (1) give \(Y_j>0\).

## A bound on the end of the previous run

In the previous sign convention, whenever \(s_0\le v\le u\),
\[
                         |L_v|\le 2.01 A.                           \tag{9}
\]
All entries between \(s_0\) and \(u\) are at most \(2A\) by (3).
The older tail costs at most \(E_{s_0-1}/j\), and
\(E_{s_0-1}\le 10 E_{s_0}\le 2\cdot 10^5 A\) by (3).

The nonnegative terms of \(W_{s-1}\) give
\(W_{s-1}\le S_0/p_1\le 3b A\) by (2). For
\(s-h\ge s_0+j-1\), (1) backwards and (9) give
\[
 0\le Z_h\le W_{s-h}=W_{s-1}+b\sum_{r=1}^{h-1}L_{u-r}
                       \le 3h bA .
\]
For the earlier part of the run, (3) bounds every entry by twice
\(C_{s_0+j-1}\), which is covered by this inequality. Consequently
\[
 Z_h\le6h bA\quad(1\le h\le d),\qquad E_{s-1}\le 8 bA.              \tag{10}
\]
For the second estimate sum the geometric weights and use
\(10^{-d} E_{s_0-1}\le2\cdot10^{5-j}A\), together with \(jb\ge10^9\).
Then \(E_s\le2.81 bA\), while \(Y_1\ge.28 bA\). This proves the
remaining bound in (3) at \(i=1\), and propagation follows from
\(E_{s+i}=Y_i+E_{s+i-1}/10\) and \(Y_{i+1}\ge Y_i/2\).

## Upper length bound

Write
\[
 T=\sum_{h=1}^j Z_h,\qquad H=\sum_{h=3}^j (h-2)Z_h .
\]
We claim
\[
 H\ge (j-3)A,\qquad H\ge .004 jA/b,\qquad T\le .021 bH.            \tag{11}
\]
The first inequality uses \(Z_{j-1}=A\), and it implies the second
if \(b\ge .005\). For smaller \(b\), let \(N=\lfloor .1/b\rfloor\),
so \(20\le N\le10^{-10}j\). For \(i=u+1,\ldots,u+N\) up to and
including \(i_0=s_0+j-1\), one has \(C_i\ge A/2\) by (3).
For any remaining indices in this interval,
\[
 W_i\ge W_{i_0}-2.01 bNA\ge .29 A
\]
by (1), (9), and \(W_{i_0}\ge C_{i_0}\ge A/2\).
On summing \(C_i\) for the first part and \(W_i\) for the remaining
part, each \(C_i\) in the interval has weight at most \(1.4\).
All contributing earlier terms have indices at least \(s_0\) and
are at most \(2A\). Their total contribution is at most
\(2A\sum_l l P_l\le A\). Therefore
\[
 1.4\sum_{i=u+1}^{u+N}C_i\ge (.29N-1) A\ge .24 N A .
\]
Their weights in \(H\) are at least \(j-N-2\), and \(N\ge .095/b\), giving the second
inequality of (11).

For the third, indices \(h\ge 2+60/b\) contribute at most \(bH/60\).
The others contribute, by (10), at most
\(3 bA(3+60/b)^2\). If \(b\le1\) this is at most \(12000 A/b\),
which is at most \(.003 bH\) by \(jb\ge10^9\) and (11).
If \(b>1\) the same bound with \(12000 bA\) is at most \(.003 bH\)
by the first part of (11). This proves (11).

Finally switch to the new run's sign, denoting \(W,L\) there by
\(\widetilde W,\widetilde L\). Since \(\widetilde W_{s-1}\le0\),
(1) and (5) give
\[
 \widetilde W_{s+j-1}\le b\sum_{k=0}^{j-1}M_k\le 2 b T.
\]
Indeed \(\sum M_k\le T/(1-1/j)+10^5 A/(j-1)<2T\).
By (8), summing the first \(j-3\) positive terms gives
\(\sum_{i=1}^{j-3}Y_i\ge .07 bH\): the weight of \(Z_h\) in the
double sum is \((h-2)_+\) except that \(Z_j\) has weight \(j-3\).
The tail from before \(s\) entering \(\widetilde L_{s+i}\) costs
at most \(8 bA j^{-i-1}\) by (10). Hence
\[
 \widetilde W_{s+2j-3}
 \le 2 bT - b\sum_{i=0}^{j-3}\widetilde L_{s+i}
 \le 2 bT -.07 b^2 H + 16 b^2 A/j <0
\]
by (11). All indices entering this last weighted sum are at least
\(s+j-1\), so a new run begins by \(s+2j-3\). This completes the
induction. In particular, a zero is followed by \(j\) strictly
nonzero entries, as required.
