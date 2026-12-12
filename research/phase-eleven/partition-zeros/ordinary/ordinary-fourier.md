# A Fourier inequality and the angular minimum of an exponential tail

The angular minimum used in the fixed-threshold partition argument
admits a proof without interval certificates. It follows from a
finite inequality for log-concave sequences.

## Fourier comparison on an interval

Let \(p\) range over log-concave probabilities supported on intervals
of at most \(N\) consecutive integers, with no internal zeros. Write
\(\phi_p(t)=\sum_k p_k e^{ikt}\) and \(D_m(s)=\sin(ms)/\sin s\),
with \(D_m(0)=m\). Use \(\operatorname{sinc} x=\sin(x)/x\) with value one at zero.

**Theorem.** If \(0\le u<2\pi/N,\ u\le v\le\pi\), then
\[
 \max_p\frac{|\phi_p(v)|}{|\phi_p(u)|}
   =\max\left\{1,\frac{|D_N(v/2)|}{D_N(u/2)}\right\}.               \tag{1}
\]
Thus a point mass or the uniform law on the full grid attains the
sharp bound.
For nonzero continuous nonnegative log-concave functions on
\([0,1]\), with \(\widehat f(b)=\int_0^1 e^{ibt}f(t)\,dt\), the analogue is
\[
 \sup_f\frac{|\widehat f(y)|}{|\widehat f(b)|}
   =\max\left\{1,
     \frac{|\operatorname{sinc}(y/2)|}{\operatorname{sinc}(b/2)}\right\}
 \qquad(0\le b<2\pi,\ y\ge b).                                    \tag{2}
\]

**Proof.** Shift the support into \(\{0,\ldots,N-1\}\). A single
site or \(u=0\) is immediate. First \(\phi_p(u)\ne0\), by unimodality.
Write \(p\) as a positive combination of indicators of nested
superlevel intervals. Each interval of \(m\) sites and center \(d\)
contributes \(e^{idu}D_m(u/2)\) with positive amplitude. Centers of
nested intervals differ by at most \((N-1)/2\), so these phases occupy
an interval of width below \(\pi\). The same layer integral for
a continuous \(f\) gives \(\widehat f(b)\ne0\) when \(b<2\pi\).

We give the extremal argument for the required equality constraint,
following the discrete localization argument of
[Marsiglietti and Melbourne](https://arxiv.org/abs/2004.12005) for log-concave sequences. We impose a phase constraint and prove the reduction here.
Fix \(\psi=\arg\phi_p(u)\), \(\omega=\arg\phi_p(v)\), omitting
the trivial upper-bound case \(\phi_p(v)=0\), and write
\[
 C=\max_{1\le m\le N}\frac{|D_m(v/2)|}{D_m(u/2)}.
\]
Maximize
\[
 \sum_k q_k\big(\cos(kv-\omega)-C\cos(ku-\psi)\big)
\]
over log-concave probabilities on the same grid with interval
support and \(e^{-i\psi}\phi_q(u)\) real and nonnegative. This is
a compact set, as log-concavity with interval support is expressed
by the closed inequalities
\(q_s^{r-l}\ge q_l^{r-s}q_r^{s-l}\) for all \(l<s<r\).
The nonnegativity constraint is automatically strict by nonvanishing.
Among the maximizers choose one maximizing \(\sum q_k^2\).

It is geometric on its support. Otherwise the three functions
\(1,k,\log q_k\) are linearly independent there. Choose a nonzero
linear combination \(H_k\) such that
\(\sum q_kH_k=\sum q_kH_k\sin(ku-\psi)=0\).
Keep the masses outside the support zero. Both
\(q_k(1\pm\epsilon H_k)\) stay feasible for sufficiently
small \(\epsilon>0\). Strict inequalities persist, and at any
equality of the adjacent log-concavity test, \(H\) is affine on
the three sites, so the positive factors themselves are log-concave
there. These two perturbations average to the maximizer, contradicting
the choice of the strictly convex tie-breaking functional.

It remains to prove the upper bound in (1) for a geometric
progression on \(m\le N\) sites. This implies the maximum objective
is nonpositive, and the original \(p\) is feasible. Write the
common ratio as \(e^{2a}\) and put
\[
 S=\sinh^2(ma),\quad s=\sinh^2(a),\quad
 A(t)=\sin^2(mt/2),\quad B(t)=\sin^2(t/2).
\]
Apart from a constant independent of \(t\), its squared modulus is
\((S+A(t))/(s+B(t))\). By definition, \(C\ge1\) and
\(A(v)B(u)\le C^2 A(u)B(v)\). Also
\(|A'(t)|=m|\sin(mt)|/2\le m^2\sin(t)/2=m^2B'(t)\) on \([0,\pi]\),
and \(S\ge m^2s\). Thus
\[
 s(A(v)-A(u))\le S(B(v)-B(u)).
\]
Combining the last two bounds and \(C\ge1\) gives
\[
 (S+A(v))(s+B(u))\le C^2(S+A(u))(s+B(v)).
\]
Thus \(C\) is the exact upper bound, attained by a uniform law on
a maximizing number of sites.

It remains to reduce the maximum to the two endpoint lengths.
Write \(\alpha=u/2,\ \beta=v/2\). Suppose \(m<N\) and
\(y=|D_m(\beta)|>x=D_m(\alpha)\). Then \(m\ge2\) and
\(m\alpha>\pi/2\), since \(D_m\) decreases up to \(\pi/m\) by
the decrease of \(s\cot s\), and beyond \(\pi/m\) its absolute
value is at most \(1/\sin(\pi/m)<D_m(\pi/(2m))\).
Also \((m+1)\alpha<\pi\), so \(x>1\).
On \(0\le t\le\pi/2,\ z>1,\ z\sin t\le1\), put
\[
 H(t,z)=\cos t-\sqrt{z^{-2}-\sin^2t}
       =\cos t-\sqrt{\cos^2t-(1-z^{-2})}.
\]
This is positive and strictly increasing in each variable.
The rectangle from \((\alpha,x)\) to \((\beta,y)\) is in its
domain. The addition formula gives
\[
 \frac{|D_{m+1}(\beta)|}{y}
 \ge H(\beta,y)>H(\alpha,x)
 =\frac{D_{m+1}(\alpha)}x,
\]
using \(\cos(m\alpha)<0\) at the last step. Thus once the ratio
exceeds one it increases strictly with the number of sites.
Since \(m=1\) gives one, this proves (1).

Sample \(f\) at \(k/N,\ 0\le k<N\), at frequencies \(b/N,y/N\).
The sample sum is positive for all large \(N\). The Riemann sums
converge, and the right side of (1) tends to the right side of (2).
This gives the upper bound in (2). Uniform density gives the sinc
ratio and the normalized densities \(e^{-kt}\) tend to a point
mass as \(k\to\infty\). This gives sharpness.

## Exact initial ranges

For \(N\ge3\) set
\[
 M_N=\max_{\pi/N\le s\le\pi/2}|D_N(s)|,\qquad D_N(s_N)=M_N,
 \qquad 0<s_N<\pi/N.
\]
The largest \(U\) for which \(|\phi_p(v)|\le|\phi_p(u)|\) holds
for every such \(p\), \(0\le u\le U\) and \(u\le v\le\pi\), is
\(U=2s_N\). For \(N=1,2\) all frequencies through \(\pi\) work.
Indeed \(D_N\) decreases strictly on \((0,\pi/N)\) by decrease of
\(x\cot x\). The bound \(M_N\le1/\sin(\pi/N)<D_N(\pi/(2N))\)
gives \(s_N>\pi/(2N)\). Thus (1) gives the comparison up to
\(2s_N\) simultaneously for all lengths. Just
above it the uniform law on \(N\) sites fails at a maximizing
later frequency.

In the continuous case the largest initial range is \(0\le b\le2s_*\),
where
\[
 \operatorname{sinc}(s_*)=\max_{s\ge\pi}|\operatorname{sinc}(s)|,
 \qquad \pi/2<s_*<\pi.
\]
Indeed sinc decreases to zero in its first interval and the later
absolute values are at most \(1/\pi<\operatorname{sinc}(\pi/2)\).
Apply (2) with \(b/2\le s_*\). The uniform law on \([0,1]\) fails
immediately above this boundary. In particular (2) gives
\(|\widehat f(y)|\le|\widehat f(\pi)|\) for \(y\ge\pi\).

## The first minimum is the only global minimum

For any integer \(j\ge2\), write
\[
 B_j(z)=\sum_{k\ge j}z^k/k!,\qquad
 K_m(z)=\int_0^1(1-t)^m e^{tz}\,dt,\qquad D=z\partial_z .
\]
On \(z=Re^{i\theta}=a+iy,\ 0\le\theta\le\pi\), let \(q_B\) be
the first positive zero of \(V(\theta)=\Im DB_j(z)\).

**Theorem.** For every \(R>0\) the unique minimum of
\(\Re B_j(Re^{i\theta})\) on the upper semicircle occurs at \(q_B\).

**Proof.** The beta representations are
\[
 B_j=\frac{z^j}{(j-1)!}K_{j-1},\qquad
 DB_j=\frac{z^j}{(j-2)!}K_{j-2}.
\]
When \(0<y\le\pi\), both integrals have arguments strictly between
0 and \(y\), and
\(\Im(K_{j-2}\overline{K_{j-1}})>0\). Indeed pairing \(s>t\)
with its reverse in the double integral leaves the positive factor
\((s-t)\sin((s-t)y)\) times a positive weight in the interior.
It follows that
\[
 \frac{d}{d\theta}\log|B_j(z)|=-\Im(DB_j/B_j)<0                    \tag{3}
\]
throughout the portions with \(0<y\le\pi\).

For \(R>\pi\), set \(\beta=\arcsin(\pi/R)\). On the entire interval
\(\beta\le\theta\le\pi-\beta\), (2) with
\(f(t)=(1-t)^{j-1}e^{at}\) gives
\[
 |K_{j-1}(a+iy)|\le |K_{j-1}(a+i\pi)|
                    \le |K_{j-1}(R\cos\beta+i\pi)|.                 \tag{4}
\]
For the second inequality the modulus at height \(\pi\) increases
with \(a\). To see this, write the squared modulus in midpoint
coordinates \(s=(t+u)/2,\ v=(t-u)/2\) as
\[
 4\int_0^1 e^{2as}\int_0^{\min(s,1-s)}
 ((1-s)^2-v^2)^{j-1}\cos(2\pi v)\,dv\,ds .
\]
The inner integral is positive for \(0<s<1\), by integration by
parts against the nonnegative primitive
\(\sin(2\pi v)/(2\pi)\) on \([0,1/2]\), since the weight decreases
strictly. This proves (4). For \(R\le\pi\), (3) alone applies over
the entire open upper semicircle.

Let \(q_0\) be the first positive angle where \(B_j\) is negative
real. This exists before \(\min(\pi/j,\beta)\) if \(R>\pi\),
and before \(\pi/j\) otherwise. Indeed the angle
\(j\theta+\arg K_{j-1}(z)\) starts at zero and is strictly between
\(\pi\) and \(2\pi\) at the indicated endpoint. If that endpoint
is \(\pi/j\), use \(0<\arg K_{j-1}<y\le\pi\). At a smaller
endpoint \(\beta\), use
\(\Im B_j(z)=-\sum_{k=1}^{j-1}R^k\sin(k\beta)/k!<0\)
since \(y=\pi\), and \(j\beta+\arg K_{j-1}<2\pi\).

At \(q_0\), (3) gives \(V<0\). Every zero of \(V\) in
\((0,q_0)\) is a downward crossing. Indeed \(DB_j\) is negative
real there, since \(0<j\theta+\arg K_{j-2}<2\pi\). For
\(j\theta\ge\pi/2\), differentiate to obtain
\[
 V'=\Re D^2 B_j
   =(1+a)\Re DB_j+R^j\cos(j\theta)/(j-2)!<0 .
\]
For \(j\theta<\pi/2\), the equation
\(j\theta+\arg K_{j-2}=\pi\) gives \(y>\pi/2\). Also
\[
 V=Re^a\sin(\theta+y)
       -\sum_{k=1}^{j-1}R^k\sin(k\theta)/(k-1)! .
\]
At a zero the first term is positive, so
\(\pi/2<\theta+y<\pi\) since \(\theta+y<2\pi\).
The first term then decreases strictly while every subtracted
summand increases strictly. This proves \(V'<0\) here as well.
Since \(V\) starts positive, \((\Re B_j)'=-V\) changes sign
exactly once on \((0,q_0)\), from negative to positive.
Finally (3) and (4) imply
\(|B_j(Re^{i\theta})|<|B_j(Re^{iq_0})|\) for every \(\theta>q_0\).
So even the negative real value at \(q_0\) beats every later point.
The unique global minimum occurs at the earlier \(q_B\).

This replaces the [former angular minimum proof](../../../../papers/editions/large-blocks/large-blocks.tex#L962-L1141)
in the [uniform contact theorem](ordinary-contact.md). The separate
finite-order estimates used to classify the original rows are
unaffected.
