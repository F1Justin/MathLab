# A positive-mark formula for the speed of every old root

Let \(j\ge3\) be fixed. Write
\[
 A(z)=cz+\sum_{h=2}^{j-1} a_h z^h/h!,\qquad
 B(z)=\sum_{h\ge j}z^h/h!,\qquad
 C_k(t)=[z^k]\exp(A(z)+t B(z)).
\]
Allow \(c\ge c_0>0\) without an upper bound and let the other short
weights vary in a fixed compact subset of the positive orthant. A dot
denotes differentiation in \(t\). Write \(F\prec G\) for strict
directed interlacing of simple negative roots, with the newer
rightmost root in \(G\). Put \(D=z\,d/dz\).

**Theorem.** Assume just \(C_{n-1}\prec C_n\). For any root \(-x\)
of \(C_n\), let \(r>0\) solve
\[
                    DA(r)+xDB(r)=n .
\]
This saddle uses the **positive** mark \(x\). As \(n\to\infty\),
uniformly over all such pairs, weights and roots,
\[
 \boxed{\displaystyle
 \partial_c\log x
 =\frac{C_{n-1}(-x)}{x\dot C_n(-x)}
 =\frac{1}{D^2 A(r)/r^2+xe^r/r}+o(1).}                         \tag{1}
\]
The error is absolute. In particular the maximum speed tends to zero
at every fixed \(j\ge4\). At \(j=3\), writing \(b=a_2\), the speed
is at most \(1/(2b)+o(1)\). This last bound is attained in the limit
for fixed \(c,b\) along any unbounded sequence of interlacing pairs.

At every fixed \(j\), if also \(C_{n-h}\prec C_n\) for
\(1\le h\le j-1\), each old root with \(x\ge\delta n\), for any
fixed \(\delta>0\), has the required strict forward sign at large
orders. At \(j=3\), under both \(C_{n-1}\prec C_n\) and
\(C_{n-2}\prec C_n\), all old roots satisfy
\[
       -\frac{(n+1)C_{n+1}(-x)}{x\dot C_n(-x)}
          \ \ge\ \frac12-o(1).                                  \tag{2}
\]
Thus at threshold three the large-order induction uses only two
old comparisons. For the ordinary weights the
[window lemma](ordinary-new.md) supplies them from the earlier
adjacent edges. The argument gives no numerical starting order.
The [A355144 discussion](https://github.com/PerAlexandersson/RealRooted/issues/601)
reports a stronger one-sided target for ordinary threshold three.
The [root-sign problem](https://github.com/PerAlexandersson/RealRooted/issues/1773)
concerns the sign at every finite order.
At thresholds four and higher (1) by itself does not bound all
the other short-row contributions for sublinear \(x\).

## The finite constraint and its proof

For \(a_1=c\) and \(1\le h\le j-1\) put
\[
 Q_h(t)=C_{n-h}(t)/C_n(t),\qquad
 p_{h,i}=\frac{C_{n-h}(-x_i)}{x_i\dot C_n(-x_i)},
 \qquad C_n(-x_i)=0 .
\]
Whenever \(C_{n-h}\prec C_n\), the following representation holds
with \(p_{h,i}>0\) and \(q_h\ge0\) by partial fractions:
\[
                  Q_h(t)=q_h+\sum_i p_{h,i}\frac{x_i}{t+x_i}.      \tag{3}
\]
The degree difference is zero or one. Implicit differentiation
using \(\partial_c C_n=C_{n-1}\) gives the first equality in (1).
Since \(B'=B+z^{j-1}/(j-1)!\), the insertion identity gives
\[
 -\frac{(n+1)C_{n+1}(-x_i)}{x_i\dot C_n(-x_i)}
 = 1+\frac{x_i p_{j-1,i}}{(j-1)!}
       -\sum_{h=1}^{j-2}\frac{a_{h+1}p_{h,i}}{h!}.                \tag{4}
\]
At \(j=3\), (1) and \(p_{2,i}>0\) imply (2).

Let \(E\) be the set of indices where the left side of (4) is
nonpositive. Assuming all the indicated old comparisons, the same
single set \(E\) must satisfy the inequalities
\[
 \sum_{i\in E}\frac{x_i}{u+x_i}\ \le\
 S(u)-S(\infty),\qquad
 S(u)=\sum_{h=1}^{j-2}\frac{a_{h+1}}{h!}Q_h(u),\qquad u\ge0.      \tag{5}
\]
The inequality is strict if \(E\ne\varnothing\). More generally
replace the kernel by any nonnegative linear combination, or any
signed combination that stays nonnegative on \(x>0\), applying the
same combination to the right side. This follows term by term from
(3) and (4). For this extension the inequality is weak in general,
and is strict if \(E\ne\varnothing\) and the combined kernel is
positive at some old root magnitude. In this form the test controls all ranks together.
The proof below uses the entire positive axis and the common
poles of two rational functions.

## An explicit exclusion for every finite order

Take the ordinary weights \(a_2=\cdots=a_{j-1}=1,\ c\ge1\) and
the old comparisons of (5). For every \(n\ge j\) and \(u\ge1\),
\[
 \boxed{\displaystyle
  \sum_{i\in E}\frac{x_i}{u+x_i}
     \ \le\ \sum_{h=1}^{j-2}\binom jh
                    \left(\frac{n}{ju}\right)^{h/j}.}             \tag{5a}
\]
The inequality is strict for \(E\ne\varnothing\). In particular
every old root with
\[
             x\ \ge\ \frac{n}{j((3/2)^{1/j}-1)^j}
\]
passes the forward sign test. Take \(u=x\) and complete the
binomial sum. For \(j=3\) the shorter bound \(x\ge243n/4\)
follows by taking \(u=x/2\) in the one-term sum.

To prove (5a), translate the mark by 1. Let \(Z_k\) be the sum of
\(c-1\), a Poisson variable of mean one and \(k\) independent
variables with density \(j(1-v)^{j-1}\) on \([0,1]\), all random
summands independent. Put \(A_{d,k}=\mathbb E Z_k^d/d!\), zero
at negative indices. The density has moment generating function
\(j!B(z)/z^j\), by integration of its Taylor coefficients. Thus
\[
 C_n(u)=\sum_{k=0}^{\lfloor n/j\rfloor}
       \frac{(u-1)^k}{(j!)^k k!} A_{n-jk,k}.
\]
Normalize these terms to probabilities and write \(d=n-jk\).
Then \(Q_h(u)\) is the expectation of \(A_{d-h,k}/A_{d,k}\).
The sole possible \(k\) having \(d<j\) is the top index, where
the ratio equals \(Q_h(\infty)\). After subtracting that constant,
we can bound the difference above by keeping just \(d\ge j\)
and dropping the subtraction in those terms.

For \(d\ge j,\ 1\le h\le j-2\), Hölder's inequality gives
\[
 \frac{A_{d-h,k}}{A_{d,k}}
 \ \le\ \frac{(d)_{\underline h}}{(d)_{\underline j}^{h/j}}
        \left(\frac{A_{d-j,k}}{A_{d,k}}\right)^{h/j}
 \ \le\ \frac{(j)_{\underline h}}{(j!)^{h/j}}
        \left(\frac{A_{d-j,k}}{A_{d,k}}\right)^{h/j}.
\]
Indeed the logarithmic derivative of the prefactor in real \(d\)
is nonpositive by comparing the first \(h\) reciprocals
\(1/(d-l)\) with the full \(j\) reciprocals, starting at \(l=0\).
Jensen's inequality bounds the average of the last power by
\((C_{n-j}(u)/C_n(u))^{h/j}\). The single size-\(j\) term of the
positive insertion recurrence gives
\(uC_{n-j}(u)/(j-1)!\le n C_n(u)\). Substitute in (5).

There are also sublinear finite counts even without a lower bound
on \(x\). With \(s=j-1\) and \(B_n=((s-1)!(n+s-1))^{1/s}\),
\[
 |E|\le\sum_{h=1}^{s-1}\frac{B_n^h}{h!},\qquad
 |\{i\in E:x_i\ge1\}|
     \le 2\sum_{h=1}^{s-1}\frac{\log(2n)^h}{h!}\quad(n\ge8).       \tag{5b}
\]
For a proof, the coefficients \(b_k=C_k(u)\) are log-concave
at \(u=0,1\). At \(c=1\) let \(p_h=1/(h-1)!\) up to the
allowed cutoff (\(s\) or infinity) and zero afterwards. The
recurrence \(k b_k=\sum p_h b_{k-h}\) gives
\[
 \frac{b_{k+1}}{b_k}=\frac{1+k\,\mathbb E_k(p_{h+1}/p_h)}{k+1},
 \qquad \Pr_k(h)=p_h b_{k-h}/(k b_k).
\]
Inductively the probability ratio at \(k,k-1\) is increasing in
\(h\) on the common support, with any new mass at the upper end.
Hence the expectation of the displayed decreasing function is
nonincreasing, as follows by pairing terms in the two sums.
The expectation is at most one, giving the next log-concavity
inequality starting with \(b_0=b_1=b_2=1\). At \(c\ge1\) convolve
with the coefficients of \(e^{(c-1)z}\). This preserves
log-concavity by multiplication of the lower triangular Toeplitz
matrices, whose two-row, two-column minors are nonnegative by the
ratio inequalities.

Write \(v_n=b_{n-1}/b_n\), increasing in \(n\). At \(u=0\) the
size-\(s\) term at order \(n+s-1\) gives \(v_n\le B_n\).
At \(u=1\) put \(W=\log(2n)\), \(K=\lceil4W\rceil\). If
\(v_n\ge W\), the first \(K\) terms at order \(n+K-1\) give
\[
 n+K-1\ge W\sum_{l=0}^{K-1}W^l/l!
       \ge W e^W(1-W/K)\ge 3nW/2>n+4W,
\]
impossible for \(n\ge8\). The second inequality bounds the
Poisson tail by its mean divided by \(K\). Now apply (5) at
\(u=0,1\), using \(Q_h(u)\le v_n^h\).

## Detecting the mass at one root

Fix any sequence of old roots \(-x=-x_n\). For a function \(Q\) of
form (3), allow \(Q\) to depend on \(n\), and define
\[
 \mathcal D_n(w)=Q(xw)-Q(x),\quad
 u_i=x_i/x,\quad y_i=1/(1+u_i),\quad
 \nu_n=\sum_i p_i\,\frac{u_i}{(1+u_i)^2}\,\delta_{y_i}.
\]
Then
\[
 \mathcal D_n(w)
   =(1-w)\int_0^1\frac{d\nu_n(y)}{1+(w-1)y}.                     \tag{6}
\]
If \(\mathcal D_n(w)\) has finite limits for all \(w>0\), the
measures converge weakly on \([0,1]\). Indeed \(w=2\) bounds their
masses, and the Taylor series at 1 of the transform of any
subsequential limit determines all its moments. Write \(\nu\) for
the limit and \(\mathcal D\) for its transform on
\(\mathbb C\setminus(-\infty,0]\). At the chosen root
\[
 \limsup p_{*}\ \le\ 4\nu(\{1/2\})
     =\lim_{\epsilon\downarrow0}
            -\epsilon\,\Im\mathcal D(-1+i\epsilon).              \tag{7}
\]
The inequality uses weak convergence on a closed set. The equality
follows by dominated convergence in (6), since the integrand after
taking \(-\epsilon\) times its imaginary part is
\(\epsilon^2/((1-2y)^2+\epsilon^2 y^2)\le4+\epsilon^2\).

A second function of form (3) is
\[
 V(t)=d-t\dot C_n(t)/C_n(t)=\sum_i\frac{x_i}{t+x_i},
                  \qquad d=\deg C_n.
\]
Its weights are all one. Suppose the limiting transforms for \(Q\)
and \(V\) obey \(\mathcal D_Q=\mathcal D_V/m\) for some \(m>0\),
and \(4\nu_V(\{1/2\})\le1\). Equality must hold in this last bound
since the chosen root has unit weight. In a sufficiently short
open interval about \(1/2\), the only point \(y_i\) is then the
chosen one, for all sufficiently large \(n\). To see this, take
a closed interval with boundary of limit measure zero, with
\(y(1-y)>1/5\) throughout and with limiting \(V\)-mass less than
\(1/3\). Two points would give mass greater than \(2/5\). Testing
the weak limits by a continuous function supported in this interval
and equal to one at \(1/2\) proves
\[
                            p_*\longrightarrow 1/m.             \tag{8}
\]

## Bounded positive saddles and large marks

We may pass to subsequences, allowing \(x/n\) and \(c/n\) to
have limits in \([0,\infty]\). If \(c/n\to\infty\), then
\(Q_h(x)\le Q_h(0)\le(n/c)^h\) by (3) and the positive insertion
recurrence at zero, for every \(h\) for which (3) holds. Hence
\(p_{h,*}\le2Q_h(x)\to0\).

Suppose \(c/n\to\gamma<\infty\) and \(x/n\to v<\infty\), with
\(\gamma+v>0\). For any fixed \(w>0\), let \(r_w\) be the positive
saddle at \(xw\). Then \(r_w\to R(w)>0\), where
\[
              \gamma R(w)+vw R(w) B'(R(w))=1.
\]
For every fixed \(h\) one has
\[
                         Q_h(xw)\longrightarrow R(w)^h.         \tag{9}
\]
Indeed at the saddle, \(Q_h(xw)/r_w^h\) is the ratio of the
probabilities at \(n-h,n\) for a sum of independent Poisson
variables with jump size \(k\) and intensity
\([z^k](A(z)+xwB(z))r_w^k\). Its mean is \(n\), its variance is
comparable to \(n\), and the sum of intensities times \(k^3\) is
\(O(n)\). The centered characteristic function is bounded by
\(e^{-\eta n\theta^2}\) on \([-\pi,\pi]\) for some \(\eta>0\).
Use the size-one jump when \(\gamma>0\) and the coprime jumps
\(j,j+1\) otherwise. Fourier inversion at scale \(n^{-1/2}\)
and the quadratic Taylor term give (9).

When \(v=0\), (9) is constant and (7) gives zero mass. For \(v>0\),
(6) applied to \(Q_1\), together with (9) at \(w=1\), continues
\(R(w)\) holomorphically to the slit plane. The equation for \(R\)
persists there. A positive limiting atom for any \(Q_h\) satisfying
(3) would force \(|R(-1+i\epsilon)|\to\infty\) by (7) and (9).
The equation for \(R\) then gives
\[
 e^R=\sum_{k=0}^{j-2}R^k/k!+\frac{1/R-\gamma}{vw}
       \ \sim\ R^{j-2}/(j-2)!.
\]
Thus \(\Re R=O(\log|R|)\), so \(\Im R\) tends to one of the two
infinities by continuity, while \(e^{i\Im R}\) tends to a fixed
unit complex number. A continuous real function tending to infinity
in magnitude cannot have convergent exponential phase. This
contradiction excludes the atom.

Finally if \(x/n\to\infty\) and \(c/n\to\gamma<\infty\), then
\(Q_h(x)\le Q_h(Kn)\) for every fixed \(K>0\) eventually. Apply
(9) with mark \(Kn\) and then let \(K\to\infty\). The right side
tends to zero in this iterated limit. These cases prove the forward
sign assertion at \(x\ge\delta n\) by (4). In all of them \(r\)
stays bounded, and the denominator in (1) is at least \(n/r^2\).
It remains to consider \(x/n,c/n\to0\), which implies \(r_w\to\infty\).

## A positive-axis Fourier estimate

Write \(t=xw\), \(R=r_w\),
\[
 L=t e^R,\qquad U=D^2A(R)/R^2,\qquad M=U+L/R .
\]
Here \(U\) is bounded below by a positive constant. At the positive
saddle take the independent Poisson sum \(N\) from the preceding
section. Write \(\phi(u)\) for the characteristic function of
\((N-n)/R\). Fourier inversion gives
\[
 Q_1(t)-R=
 \frac{\int_{-\pi R}^{\pi R} R(e^{iu/R}-1)\phi(u)\,du}
      {\int_{-\pi R}^{\pi R}\phi(u)\,du}.                          \tag{10}
\]

We give the estimates needed in both large-radius cases. Put
\(p=j-1,\ \omega=R(1-\cos(u/R)),\ v=R\sin(u/R)\). Throughout,
positive constants in bounds can depend on \(j,c_0\) and the compact
set of short weights. On \(|u|\le\pi R/p\),
\[
 |\phi(u)|\le
 \exp\{-\eta U u^2-\eta L(\min(u^2/R,1)+1-\cos v)\}.              \tag{11}
\]
The short terms give the first loss by the quadratic cosine bound.
The full exponential gives loss \(L(1-e^{-\omega}\cos v)\),
which dominates a constant times the expression multiplied by \(L\)
in (11). Subtracting the terms through power \(p\) from the
exponential costs \(O(L e^{-R}R^{p-2}u^2)\), absorbed by the first
part of the \(L\)-loss. On \(\pi R/p\le |u|\le\pi R\), the bound is
\(\exp(-\eta(cR+R^{p-1}+L))\). For \(p\ge3\) use the two coprime
short powers \(p,p-1\) and the linear power. For \(p=2\) use just
the linear power and \(c\ge c_0\). The exponential loses a fixed
fraction of \(L\) there.

For clarity, the following tail estimates are relative to
\((U+L)^{-1/2}\) in the \(u\)-integrals, and apply also with the
multiplier in (10), bounded by \(|u|\). On
\(\sqrt R\le |u|\le\pi R/p\) the loss is at least
\(\eta(Uu^2+L)\), so this part and the outermost part just bounded
are negligible. On \(|u|\le\sqrt R\), \(dv/du\ge1/2\) eventually.
Each cell \(|v-2\pi k|\le\pi\), \(k\ne0\), contributes in absolute
value at most
\[
       \frac{C(1+|k|)}{\sqrt{1+L}} e^{-\eta M k^2}.              \tag{12}
\]
This follows by integrating the cosine loss in \(v\), using
\(|u|\asymp |k|\) on such a cell. Multiplication of (12) by
\(\sqrt{U+L}\) costs at most \(C\sqrt{1+M}\) in front of the
exponential. The central cell has the bound
\(e^{-\eta(U+L)u^2}\).

If \(M\to\infty\), (12) makes all noncentral cells negligible.
On the central cell the variance of \((N-n)/R\) is
\(U+L(1+o(1))\), and the third absolute jump sum on this scale
is \(O(U+L)\), by differentiating \(A+tB\) three times with \(D\).
The central Gaussian limit and (10) give
\[
                             Q_1(t)=R+o(1).                     \tag{13}
\]
The notation for the variance here allows \(U\) to dominate \(L\).

For fixed \(w>0\) we have \(|r_w-r|\le|\log w|\). Indeed
\[
 \frac{d r_w}{d\log w}=
 -\frac{r_w xw B'(r_w)}
         {A'(r_w)+r_w A''(r_w)+xw(B'(r_w)+r_w B''(r_w))},
                                                                    \tag{14}
\]
and \(B''\ge B'\) on the positive axis. Thus if \(M\to\infty\)
at \(w=1\), it does so at every fixed \(w>0\). Extract a limit
\(\lambda\in[0,1]\) of \(L/(U+L)\) at \(w=1\).
Writing \(y=r_w-r\) and subtracting the saddle equations
at \(w,1\), division by \(r(U+L)\), with \(U,L\) taken at 1,
gives
\[
                  (1-\lambda)y+\lambda(w e^y-1)=o(1).
\]
The polynomial difference divided by \(rU\) is \(y+O(1/r)\);
the tail difference divided by \(rL\) is \(we^y-1+O(1/r)\).
The limiting equation has a unique real solution \(Y(w)\) for
every \(w>0\). By (13) this is the limit in (6) for \(Q_1\).
At \(\lambda=0,1\) it is respectively 0 and \(-\log w\).
For \(0<\lambda<1\), its continuation to the slit plane obeys
\(w e^Y=1-(1-\lambda)Y/\lambda\). Divergence in modulus along
\(-1+i\epsilon\) is impossible by the same continuous phase argument
used after (9). Hence (7) gives \(p_{1,*}\to0\). This proves (1)
when \(M\to\infty\), in particular at all large radii when \(j\ge4\).

## Bounded \(M\) at threshold three

Now \(j=3\). Pass to limits, at \(w=1\), of
\[
              U=2b+c/r\longrightarrow U_*>0,\qquad
              L/r\longrightarrow \ell,\qquad m=U_*+\ell.
\]
All variables in this display use \(R=r\). Two different limiting
functions occur. In both cases the pair \(Q_1,V\) will satisfy (8).

### A bounded tail intensity

Suppose \(L\) stays bounded. Let \(a>0\) solve \(ca+ba^2=n\).
Then \(0\le a-r=O(1)\) by the saddle equation, and after extraction
\(xe^a\to\lambda\ge0\). Here \(m=U_*\). Let \(N_0\) be the sum
of independent Poisson jumps of sizes 1 and 2 with intensities
\(ca, ba^2/2\), respectively. Its mean is \(n\). Let \(J\) have the
law of a Poisson variable of mean \(a\) conditioned to be at least
three, and \(S_k\) be the sum of \(k\) independent copies, independent
of \(N_0\). For \(h=0,1\) the exact expansion is
\[
 a^{n-h}e^{-A(a)} C_{n-h}(xw)
  =\sum_{k\ge0}\frac{(xw B(a))^k}{k!}
                  \Pr(N_0+S_k=n-h).                              \tag{15}
\]
For \(G(v)=(2\pi m)^{-1/2}e^{-v^2/(2m)}\), uniformly in integer \(l\),
\[
 \begin{split}
 a\Pr(N_0=n-l)&=G(l/a)+o(1),\\
 a^2\{\Pr(N_0=n-l-1)-\Pr(N_0=n-l)\}&=G'(l/a)+o(1).
 \end{split}                                                       \tag{16}
\]
Indeed on the scale \(u=a\theta\) the centered characteristic
function tends to \(e^{-m u^2/2}\) and is dominated by a fixed
Gaussian for \(|u|\le\pi a/2\). Beyond, the linear jump gives
exponential loss in \(a\). The extra multiplier for the second
limit is \(a(e^{iu/a}-1)\to iu\), bounded by \(|u|\). The
oscillatory factor depending on \(l\) has modulus one, proving
uniformity by convergence in the absolute integral norm.

Since \(S_k/a\to k\) in probability for each fixed \(k\), (15) and
(16) give locally uniformly in complex \(w\)
\[
 \frac{a^{n+1}e^{-A(a)}}{G(0)} C_n(xw)\ \longrightarrow\
 F(\lambda w),\qquad
 F(z)=\sum_{k\ge0}\frac{z^k}{k!}e^{-k^2/(2m)}.                   \tag{17}
\]
The uniform probability bounds in (16) give a summable exponential
majorant on each compact set. Taking the difference in (16)
similarly yields, for \(w>0\),
\[
 Q_1(xw)-a\longrightarrow
 -\frac1m\frac{\lambda w F'(\lambda w)}{F(\lambda w)},\qquad
 V(xw)-d\longrightarrow
 -\frac{\lambda w F'(\lambda w)}{F(\lambda w)}.                   \tag{18}
\]
For the second formula differentiate (17). Since \(C_n(-x)=0\),
(17) gives \(F(-\lambda)=0\), so \(\lambda>0\).

Every negative root of \(F\) is simple. Indeed
\(F'(z)=e^{-1/(2m)}F(e^{-1/m}z)\). If \(f(s)=F(-s)\) vanished at
\(s,qs\) for \(q=e^{-1/m}\), Rolle would give a root strictly
between \(q^2s\) and \(qs\). Repeating Rolle on the two newest
roots gives successively smaller positive roots, each two steps
decreasing by at least a factor \(q\), contradicting \(f(0)=1\).
Thus the transform from the second formula of (18), after subtraction
at \(w=1\), has residue one at \(-1\). Equations (7) and (8) prove
\(p_{1,*}\to1/m\).

For fixed \(c,b\) the bound in (1) is attained. In (17) take
\(x=e^{-a}\), independently of the roots, so \(m=2b,\lambda=1\).
There is a first positive zero of \(f\). Otherwise \(f\) is
positive and decreasing, and integrating
\(f'(s)=-e^{-1/(2m)}f(qs)\) from \(s\) to \(s/q\) makes
\(f(s/q)\le f(s)(1-e^{-1/(2m)}s(1/q-1))<0\) for large \(s\).
Simplicity and (17) now give an old root at asymptotically this
constant times \(e^{-a}\), where (18) applies with the corresponding
rescaling.

### Diverging tail intensity

Suppose \(L\to\infty\) at \(w=1\). For \(s=\log w\) on compact
real intervals, (14) implies \(R=r_w=r+O(1)\) and \(L=xwe^R\)
is comparable to its value \(L_1=xe^r\). In particular \(L/R\)
is bounded. Formula (14) gives \(dR/ds\to-1\) uniformly. Hence
\(L/L_1\to1\), \(U\to U_*\), \(L/R\to\ell\). More precisely
\[
 \frac{dL}{ds}
 =L\frac{R U+t\{B'(R)+R(B''(R)-B'(R))\}}
           {R U+t\{B'(R)+R B''(R)\}}
 \ \longrightarrow\ m .
\]
Consequently \(R-r\to-s\) and \(L-L_1\to ms\). Pass to a limit
\(L_1\bmod 1\to\beta\bmod 1\).

Define the entire periodic function
\[
 T_m(z)=\sum_{k\in\mathbb Z} e^{-2\pi^2m k^2}e^{-2\pi i k z}.
\]
It is positive on the real axis, as follows by computing the
Fourier series of the periodized Gaussian of variance \(m\).
At the positive saddle we claim
\[
 \begin{aligned}
 \Pr(N=n)&=\frac{T_m(\beta+ms)+o(1)}{R\sqrt{2\pi L}},\\
 Q_1(xw)-R&\longrightarrow
             -\frac{T_m'(\beta+ms)}{T_m(\beta+ms)}.              \tag{19}
 \end{aligned}
\]
For bounded real \(u\) the exponent of the centered characteristic
function is
\[
 -Uu^2/2+L(e^{iu}-1-iu)-\frac{L}{2R}u^2e^{iu}+o(1),
\]
by expansion of \(R(e^{iu/R}-1)\), using \(L=O(R)\).
At \(u_k=2\pi k\), put \(u=u_k+v_0/\sqrt L\). The terms in the
exponent become
\[
  -m u_k^2/2-iLu_k-v_0^2/2+o(1).
\]
The multiplier in (10) tends to \(iu_k\). On each fixed cell of
(12), the difference \(R\sin(u/R)-u=O(R^{-2})\) is negligible on
this scale, so (11) gives an integrable Gaussian majorant in
\(v_0\). The summable bound (12) justifies summing the limits.
Fourier inversion and (10) now give (19).

To count roots locally we also need the transform for \(V\).
The logarithm of the positive coefficient at \(x e^s\) equals
\[
 A(R)+x e^s B(R)-n\log R+\log\Pr(N=n).
\]
The derivative in \(s\) of the first three terms is \(x e^s B(R)
=L+o(1)\) uniformly on compact intervals, by the saddle equation.
Integrating and using (19) gives
\[
 \log\frac{C_n(xe^s)}{C_n(x)}-L_1s
 \longrightarrow
 \frac{m s^2}{2}+\log\frac{T_m(\beta+ms)}{T_m(\beta)} .           \tag{20}
\]
The left side is convex in \(s\) by positivity of the coefficients.
Its derivatives converge to the derivative of the right side,
by bounding them between the two one-sided secant slopes and then
shrinking the secant intervals. Equations (19) and (20) thus give
\[
 \mathcal D_{Q_1}(w)=\mathcal D_V(w)/m
  =-\log w-\frac{T_m'(\beta+m\log w)}{T_m(\beta+m\log w)}
           +\frac{T_m'(\beta)}{T_m(\beta)}.                       \tag{21}
\]
Here the notation denotes the limits in (6).

For completeness, the zeros of \(T_m\) are simple. Set
\(q=e^{-2\pi^2m}\) and \(H(v)=\sum_{k\in\mathbb Z} q^{k^2}v^k\).
This is holomorphic on the punctured plane, nonzero at 1, and
\(H(q^2 v)=(qv)^{-1}H(v)\). For any positive radius \(R_0\)
such that its circle misses the zeros, the winding number on the
circle of radius \(q^2 R_0\) is one less. Thus the annulus between
these circles has precisely one zero counted with multiplicity.
Every zero lies inside such an annulus. The substitution
\(v=e^{-2\pi i z}\) proves the claim.

The right side of (21), with the principal logarithm, continues
meromorphically to the slit plane and, from above, to a neighborhood
of \(-1\). It agrees there with the transform wherever defined by
analytic continuation. At \(-1\) the expression for
\(\mathcal D_V\) is either regular or has a simple pole of residue
one. Indeed the logarithmic derivative has a simple pole of residue
one in its own argument and \(d(\beta+m\log w)/dw=m/w\).
Thus (7) and the unit weight of the chosen root force the pole,
and (8) gives \(p_{1,*}\to1/m\). This proves (1) in the last case.

**Local consequence.** In this last case \(L_1\bmod1\to1/2\).
On each compact interval in \((0,\infty)\) with endpoints off
the limiting set, the ratios \(x_i/x\) converge with multiplicities
to
\[
                         \{\exp(k/m):k\in\mathbb Z\}.
\]
Indeed \(H(-1/q)=0\) by pairing \(k\) with \(1-k\). The annulus
argument and the functional equation give all its zeros as
\(-q^{2k-1}\). At \(-u\) from above, \(u>0\), the argument of
\(H\) in (21) is \(q^{-1} e^{-2\pi i(\beta+m\log u)}\).
The pole at \(u=1\) forces \(\beta=1/2\bmod1\), and precisely the
displayed ratios give poles. Their residues for \(\mathcal D_V\)
are \(u\). In (6) the boundary test at \(-u\) gives
\[
 -\lim_{\epsilon\downarrow0}\epsilon\Im\mathcal D_V(-u+i\epsilon)
     =(1+u)^2\nu_V(\{1/(1+u)\}).
\]
The integrand is bounded by \((1+u)^2+\epsilon^2\).
Every interior limit of ratios must give at least the mass of one
point by weak convergence on closed intervals shrinking to the
limit. Thus all such limits are poles, and two ratios cannot tend
to the same pole. Each pole attracts at least one ratio by weak
convergence on open intervals. This proves the assertion.

All subsequence extractions above apply to arbitrary choices of the
old root and the allowed weights. This gives the asserted uniformity.

The deformed exponential and the periodic Gaussian also occur in the
[negative-mark proof](ordinary-three.md). The argument here uses
only positive-mark Fourier bounds for the coefficients. The limiting
atom is identified from the ratio and the logarithmic derivative of
the same old row. The positivity in (3) is a condition on whole
old polynomials. It is absent from the finite pointwise histories
in [the local obstructions](ordinary-signed.md).
