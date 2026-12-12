# Strict spacing and angular bounds for Kummer zeros

Write \(M(A,B,w)={}_1F_1(A;B;w)\). For real \(p>0\) put
\[
 F_p(w)=M(1,p+2,w)=(p+1)\int_0^1 (1-u)^p e^{wu}\,du .
\]
The integral follows by expanding the exponential. For integral \(p\)
this is the normalized exponential remainder
\((p+1)!(e^w-\sum_{k=0}^p w^k/k!)/w^{p+1}\), continued at zero.

**Theorem.** All zeros of \(F_p\) are simple and nonreal. Its upper
half-plane zeros have a unique enumeration
\[
 w_m=L_m+i(2\pi m+\delta_m),\qquad \theta_m=\arg w_m,\qquad m\ge1,
\]
with
\[
 \begin{aligned}
 p&<L_1<L_2<\cdots\longrightarrow\infty,\\
 0&<\delta_1<\delta_2<\cdots\longrightarrow p\pi/2,\\
 2\arctan(1/\sqrt{p+1})&<\theta_1<\theta_2<\cdots\longrightarrow\pi/2 .
 \end{aligned}                                                     \tag{1}
\]
In particular the consecutive imaginary gaps exceed \(2\pi\) and
tend to \(2\pi\). At every index,
\[
         (p+1)\theta_m-\pi/2<\delta_m<p\theta_m .                    \tag{2}
\]
At the endpoint \(p=0\), \(F_0(w)=(e^w-1)/w\) has upper half-plane
gaps exactly \(2\pi\).

## An angular bound for nonreal Kummer zeros

Take any real \(A\) and \(B>0\). If \(w=L+ib\), \(b\ne0\), is a zero
of \(M(A,B,\cdot)\), then for some \(T>1\),
\[
 L=(B-2A)T,\qquad |w|>BT,\qquad b^2>4A(B-A)T^2.                     \tag{3}
\]
To see this, multiply \(e^{-wt/2}M(A,B,wt)\) by a positive constant
to obtain \(f\) with \(\int_0^1 t^B|f|^2\,dt=1\). Set
\(T=\int_0^1 t^{B-1}|f|^2\,dt>1\). By
[Kummer's equation](https://dlmf.nist.gov/13.2.E1),
\[
 (t^B f')'=\left(\frac{w^2}4 t^B-\frac{(B-2A)w}2 t^{B-1}\right)f.
\]
Multiply by \(\bar f\) and integrate. The boundary terms vanish
since \(f(1)=0\) and \(f,f'\) are bounded at zero. The imaginary
part gives the first equality in (3), and the real part then gives
\(|w|^2=4\int_0^1 t^B|f'|^2\,dt\). A second integration by parts yields
\[
 |w|^2-B^2T^2=\int_0^1 t^B |2f'+BTf|^2\,dt>0.
\]
Equality would force \(f\) to solve a first-order homogeneous
equation with terminal value zero, contradicting its normalization.
Subtracting \(L^2\) proves the last inequality of (3).

For \(A=1,\ B=p+2,\ b>0\), this gives \(L>p\) and
\(b/L>2\sqrt{p+1}/p\), proving the lower angular bound in (1).
The integral for \(F_p\) excludes real zeros. A double zero away
from the origin would contradict uniqueness for Kummer's equation.

## Two positive cosine transforms

For \(w=L+ib\), \(L\ge p\), put \(J(w)=F_p(w)/(p+1)\) and
\[
 H(w)=w\int_0^\infty(1+u)^p e^{-wu}\,du
     =1+p\int_0^\infty(1+u)^{p-1}e^{-wu}\,du .
\]
We claim
\[
 \Re H>1,\qquad \Re(H/w)>0,\qquad \Im H<0\quad(b>0).               \tag{4}
\]
The last sign follows by pairing each positive half-period of
\(\sin(bu)\) with the following negative one against the strictly
decreasing weight \((1+u)^{p-1}e^{-Lu}\).

For the two real parts consider the even functions
\[
 G_L(u)=(1+|u|)^p e^{-L|u|},\qquad G_L(u)/(1+|u|).
\]
Both have strictly positive Fourier transforms. Here are details
for fractional \(p\), including the endpoint \(L=p\). With kernel
\(e^{-ibu}\), the transforms of \(e^{-c|u|}\) and
\((1+c|u|)e^{-c|u|}\), \(c>0\), are
\(2c/(c^2+b^2)\) and \(4c^3/(c^2+b^2)^2\). Both transforms are
integrable and strictly positive, so the same holds for the transform
of any nonempty finite product of these factors by convolution.

Write \(p=k+r\), \(k=\lfloor p\rfloor,\ 0\le r<1\). For \(x=|u|\),
\[
 G_L(u)=e^{-(L-p)x}[(1+x)e^{-x}]^k g_r(x),\qquad
 g_r(x)=(1+x)^r e^{-rx}.
\]
Omit constant factors. When \(0<r<1\), let \(C=r+V\), where \(V\)
has density \(v^{-r}e^{-v}/\Gamma(1-r)\) on \(v>0\). Then
\[
 -g_r'(x)=rx\,\mathbb E e^{-Cx},\qquad
 g_r(x)=\mathbb E\!\left[\frac{r}{C^2}(1+Cx)e^{-Cx}\right].
\]
The second formula integrates the first from \(x\) to infinity.
Thus \(G_L\) is a positive mixture of the stated products. The
additional factor \((1+x)^{-1}=\int_0^\infty e^{-v}e^{-vx}\,dv\)
preserves this representation. Fubini applies since the mixed
functions are nonnegative and their integrals are finite. The two
transforms are \(2\Re(H/w)\) and \(2(\Re H-1)/p\), proving (4).

## Enumerating the zeros

Split the integral for \(e^w\Gamma(p+1)/w^{p+1}\) at \(1\) to obtain
\[
 e^w\int_0^\infty x^p e^{-wx}\,dx=J(w)+H(w)/w .
\]
Use principal logarithms and put
\[
 h(w)=w-p\log w-\log H(w)+\log\Gamma(p+1).
\]
Then \(e^h-1=wJ/H\) and \(h'=1/H\), the latter by
\(H'=(1-p/w)H-1\) from the integral for \(H\).
For \(b>0\), (4) gives \(0<\Re h'<1\) and \(\Im h'>0\).
Since \(J(L),H(L)>0\), we have \(h(L)>0\). For fixed \(L\ge p\),
\(\Re h(L+ib)\) decreases strictly to \(-\infty\) as \(b\)
increases from zero, using \(|H|>1\). Hence it vanishes at
a unique \(b=b(L)>0\).
On this curve \(s=\Im h(L+ib(L))\) is positive because
\(\partial_b\Im h=\Re h'>0\). Implicit differentiation gives
\[
 b'(L)=\Re h'/\Im h'>0,\qquad s'(L)=|h'|^2/\Im h'>0 .
\]

To locate the first index, take \(L=p\) and \(0<b\le b(p)\).
The weight \((1-u)^p e^{pu}\) decreases strictly on \([0,1]\).
Extend it by zero and pair sine half-periods as above to get
\(\Im J>0\). Thus \(\arg w+\arg J-\arg H\in(0,2\pi)\).
Since \(\Re h\ge0\), reaching \(\Im h=2\pi\) would force
\(wJ/H=e^h-1\) to be nonnegative real, an impossibility.
Consequently \(0<s(p)<2\pi\).

As \(L\to\infty\), \(H\to1\) uniformly in \(b\) by its second
integral. On the curve,
\(L=p\log|w|-\log\Gamma(p+1)+o(1)\), whence \(b\to\infty\),
\(\theta=\arg w\to\pi/2\) and \(s\to\infty\). Put
\(\delta=b-s=p\theta+\arg H\). It tends to \(p\pi/2\) and is
positive since \(b-\Im h(L+ib)\) vanishes at \(b=0\) and has
positive \(b\)-derivative at fixed \(L\). Along the curve,
\[
 \frac{dw}{ds}=iH,\qquad
 \frac{d\delta}{ds}=\Re H-1>0,\qquad
 \frac{d\theta}{ds}=\Re(H/w)>0 .
\]
Also \(-\pi/2<\arg H-\theta<0\) by (4) and the quadrants of
\(H,w\). Together with \(\arg H<0\) this proves (2).
Since every upper zero has \(L>p\), the points \(s=2\pi m\),
\(m=1,2,\ldots\), exhaust them and prove (1). \(\square\)

## Fewer candidates for fixed singularities

For integral \(p=j-1\ge1\), a
[fixed singularity](gamma-fixed-exceptions.md) in the upper half-plane
requires \(\delta_m=2\pi q\) with integer \(q\). By (1) and (2),
\[
 \lambda_p<q<p/4,\qquad
 \lambda_p=\frac{p+1}{\pi}\arctan\frac1{\sqrt{p+1}}-\frac14 .
\]
Here \(0<\lambda_p<p/4\). Indeed, \(x\arctan(1/\sqrt{x})\) increases
for \(x\ge1\) from \(\pi/4\), and \(\arctan(1/\sqrt{x})<\pi/4\)
for \(x>1\).
Each \(q\) occurs at most once and determines
\(\kappa=e^{L_m}-1\). The number of possible positive parameters
is therefore at most
\[
        \left\lfloor\frac{p-1}{4}\right\rfloor-\lfloor\lambda_p\rfloor
        =p/4-\sqrt p/\pi+O(1).
\]
The existence of any such parameter remains open here.

## Earlier work

[Boussaada, Mazanti and Niculescu, Proposition 4 and Corollary 1](https://arxiv.org/pdf/2106.03378#page=7)
give half-plane and sector bounds via the Green–Hille transformation.
See also their [Remark 4](https://arxiv.org/pdf/2106.03378#page=9)
on the earlier sector bound of Saff and Varga.
For \(B\ge2,\ B\ne2A\), their sector inequality reads
\((B-2A)^2 b^2>[4A(B-A)-2B]L^2\). For nonreal zeros and
\(B>0,\ B\ne2A\), (3) gives the larger coefficient \(4A(B-A)\).
At \(B=2A>0\), (3) gives \(L=0\) and \(|b|>B\) directly.

In [Whittaker notation](https://dlmf.nist.gov/13.14.E2),
\(A=\tfrac12+\ell-k,\ B=1+2\ell\). Thus every nonreal zero of
\(M_{k,\ell}\) with real \(k,\ell\) and \(\ell>-\tfrac12\)
satisfies \(L=2kT,\ |w|>(1+2\ell)T\) for \(T>1\).
This recovers the real-part bounds attributed to Tsvetkov
[in Proposition 2 of the same paper](https://arxiv.org/pdf/2106.03378#page=5)
for nonreal zeros. Their first counterexample shows why this
qualification matters. The real zero \(w=B\) of \(M(-1,B,w)\)
satisfies \(L=B<B+2=2k\).

[DLMF 13.9.9](https://dlmf.nist.gov/13.9.E9) gives the large-index
asymptotic formula for fixed Kummer parameters. For exponential
remainders, [Yıldırım, §4](https://doi.org/10.4153/CMB-1994-041-5)
uses the limiting gap of the moduli of successive conjugate pairs.
[Hassen and Nguyen, Appendix I](https://arxiv.org/pdf/math/0509637#page=17)
give large-root phase estimates and locate individual roots in strips
for \(p=1,2\). The curve above fixes the starting index and gives
strict increases of both the offsets and the angles for every real
\(p>0\).
