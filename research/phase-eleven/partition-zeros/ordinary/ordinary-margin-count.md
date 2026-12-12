# How many roots fail the derivative correction?

Fix \(p=j-1\ge3\) and positive \(a_1,\ldots,a_p\). Put
\[
 A(z)=\sum_{k=1}^p a_k z^k/k!,\qquad B(z)=\sum_{k>p}z^k/k!,
 \qquad C_n(t)=[z^n]e^{A(z)+tB(z)},\qquad D=z\,d/dz.
\]
For all sufficiently large \(n\) the [interlacing theorem](ordinary-contact.md)
gives simple negative zeros. Order their magnitudes as
\(0<x_{n,1}<\cdots<x_{n,\lfloor n/j\rfloor}\), and write
\[
 M_{n,i}=-\frac{(n+1)C_{n+1}(-x_{n,i})}
                   {x_{n,i}\dot C_n(-x_{n,i})},\qquad
 DA(a)=n,\qquad U_0=\frac{D^2A(a)}{a^2},\qquad
 q=\frac{a_{p-1}}{p a_p}.
\]
A dot denotes differentiation in \(t\), so \(M_{n,i}\) is
\(\mathcal M_n(x_{n,i})\) in the [margin estimates](ordinary-root-margin.md).
For the ordinary unit weights,
[Alexandersson's proposed comparison (R)](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312224901)
requires \(M_{n,i}\ge1/p\) at every root. Indeed, with \(P_n=n!C_n\)
and \(\rho=-x_{n,i}\),
\[
 \frac{P_{n+1}(\rho)-\rho P_n'(\rho)/p}{P_n'(\rho)}
       =x_{n,i}(1/p-M_{n,i}).
\]
Thus a positive ratio violates the
[weak directed sign](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312541615)
and also the left inequality of the
[proposed sandwich (S)](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312720748).

**Theorem 1.** If \(q<1\), let \(0<y_q<\pi/2\) solve
\(y_q\cot y_q=q\). Then
\[
 \boxed{\displaystyle
 \#\{i:M_{n,i}<1/p\}\sim
 \#\{i:M_{n,i}\le1/p\}\sim
             \frac{(1-q)y_q}{\pi}\,U_0.}                         \tag{1}
\]
In particular the count for unit weights has order \(n^{1-2/p}\)
at every fixed \(j\ge4\), with \(q=1/p\) and
\(U_0\sim p n/a^2\), \(a\sim((p-1)!\,n)^{1/p}\).
If \(q=1\) both counts are \(o(U_0)\). If \(q>1\) both eventually vanish.

More generally, for each \(c<1\) define \(y_c\in(0,\pi)\) by
\(y_c\cot y_c=c\). For fixed \(c\in\mathbb R\) put
\[
 T_n(c)=\frac1p+\frac{p-1}{pa}(q-c),\qquad
 L(c)=
 \begin{cases}
 (1-c)y_c/\pi,& c<1,\\
 0,&c\ge1 .
 \end{cases}
\]
For every \(\epsilon>0\), eventually all ranks
\(i\le (L(c)-\epsilon)U_0\) have \(M_{n,i}<T_n(c)\), and all ranks
\(i\ge(L(c)+\epsilon)U_0\) have \(M_{n,i}>T_n(c)\).
Both counts at this threshold, divided by \(U_0\), tend to \(L(c)\).

For the smaller ranks use the exact fold of the
[fixed-rank Airy calculation](ordinary-margin-airy.md),
\[
 \begin{gathered}
 D(A-x_f B)(R_f)=n,\qquad D^2(A-x_f B)(R_f)=0,\qquad
 U_f=D^2 A(R_f)/R_f^2,\\
 m_f=\frac{n+1}{n+1+R_f^2 A''(R_f)},\qquad
 \Delta_{n,i}=\frac{x_{n,i}}{x_f}-1,\qquad b_p=\frac{2(p-1)}{3p}.
 \end{gathered}
\]
Here \(R_f=a+1+o(1)\), \(U_f\sim U_0\asymp a^{p-2}\), and
\(x_f e^{R_f}\sim U_f\). In particular \(U_f\to\infty\).

**Theorem 2.** Along every sequence \(i\to\infty,\ i=o(U_f)\),
\[
 \boxed{\displaystyle
 \Delta_{n,i}\sim \left(\frac{3\pi i}{2\sqrt{2}\,U_f}\right)^{2/3},
 \qquad
 M_{n,i}-m_f\sim\frac{b_p}{a}\Delta_{n,i}.}                      \tag{2}
\]
Equivalently one may use \(\log(x_{n,i}/x_f)\) in place of
\(\Delta_{n,i}\). For every \(\eta=\eta_n\to0^+\) with
\(U_f\eta^{3/2}\to\infty\),
\[
 \#\{i:\Delta_{n,i}\le\eta\}
       \sim\#\{i:M_{n,i}\le m_f+b_p\eta/a\}
       \sim\frac{2\sqrt{2}}{3\pi}\,U_f\eta^{3/2}.                 \tag{3}
\]
Each comparison can be made strict with the same asymptotic.

The [two-term minimum](ordinary-margin-second.md) gives the sign
of the first correction for \(q\ne1\). The
[unit-weight Airy limit](https://hexagonmath.org/pdf/2611.01129v4#page=15)
and its fixed-weight extension concern bounded ranks. For unit
weights the phase estimates of the
[earlier paper, Section 4.1](https://hexagonmath.org/pdf/2611.01129v4#page=7)
and [Appendix A.4](https://hexagonmath.org/pdf/2611.01129v4#page=18)
also yield the position counts below by counting phase cells.
Here we treat general fixed positive weights and identify the
forward margins on both scales. We obtain the counts from the logarithmic derivative, first at positive
marks and then at negative marks between the fold and zero.
The latter calculation retains the exact center \(x_f\) even
when the interval being counted is much narrower than \(x_f/a\).

## Recovering counts from two integral kernels

We use the following observation twice. For \(k=1\) or \(2\), let
\(\mu_n,\mu\) be positive measures on \([0,\infty)\) with
finite integrals against \((1+z)^{-k}\). Suppose that for each
\(w>0,\ w\ne1\),
\[
 \int\frac{d\mu_n(z)}{(z+w)(z+1)^{k-1}}
       \longrightarrow
 \int\frac{d\mu(z)}{(z+w)(z+1)^{k-1}} .                          \tag{4}
\]
Then \(\mu_n([0,Z])\to\mu([0,Z])\) at every \(Z>0\) with
\(\mu(\{Z\})=0\), also with the right endpoint omitted.

Indeed weight by \((1+z)^{-k}\) and push forward under
\(v=(1+z)^{-1}\) into the compact interval \([0,1]\).
The kernels become \(1/(1+(w-1)v)\). Taking \(w=2\) bounds
the masses, and any weak subsequential limit has the prescribed
integrals. Expanding at \(w=1\) recovers every moment, including
the total mass. Polynomial approximation gives uniqueness even
at \(v=0\). On \(z\le Z\) the weight has a bounded inverse, which
proves the observation.

## The Lambert distribution

Write \(d_n=U_0e^{-a}\), \(z_{n,i}=x_{n,i}/d_n\). For
\(0<y<\pi\) put
\[
 u(y)=y\cot y,\qquad Z(y)=\frac{y}{\sin y}e^{-u(y)},\qquad
 H(y)=\frac{y(1-u(y))}{\pi}.
\]
At zero use \(u(0)=1,\ Z(0)=1/e,\ H(0)=0\).
The function \(u\) decreases strictly from \(1\) to \(-\infty\),
since \(\sin y\cos y<y\). Both \(Z\) and \(H\) increase strictly
to infinity, with
\[
          y(\log Z)'=(1-u(y))^2+y^2=\pi H'(y).
\]
The same parametrization occurs in the
[Lambert circle count for growing thresholds](ordinary-transition-inner.md#a-circle-with-an-exact-argument-count).
Here we prove that for fixed weights and threshold,
\[
 \frac1{U_0}\#\{i:z_{n,i}\le Z(y)\}\longrightarrow H(y)
                          \qquad(0\le y<\pi).                    \tag{5}
\]

For fixed \(w>0\) put \(t=wd_n\) and solve
\(D(A+tB)(r)=n\). Uniformly for bounded real \(s\),
\[
 \frac{D(A+tB)(a-s)-n}{a U_0}=-s+w e^{-s}+o(1).
\]
Monotonicity therefore gives \(a-r\to W(w)\), where
\(W(w)e^{W(w)}=w\) on the principal branch. In particular
\(t B(r)/U_0\to W(w)\).

To pass from the saddle to the logarithmic derivative, let \(S\)
be the sum of independent Poisson jumps of sizes \(k\ge1\) with
intensities \(r^k[z^k](A+tB)\). Let \(J\) be an independent
Poisson variable of mean \(r\) conditioned to exceed \(p\).
Coefficient extraction gives
\[
 \frac{t\dot C_n(t)}{C_n(t)}
   = tB(r)\frac{\Pr(S+J=n)}{\Pr(S=n)}.                           \tag{6}
\]
The mean of \(S\) is \(n\), its variance \(V=D^2(A+tB)(r)\)
is comparable to \(a^2U_0\), and the third jump moment sum is
\(D^3(A+tB)(r)=O(a^3U_0)=o(V^{3/2})\).
On \(|\theta|\le\pi/p\) the size-\(p\) term bounds the modulus
of the characteristic function by \(\exp(-c_1 V\theta^2)\).
On the rest of \([-\pi,\pi]\) the coprime jumps \(p,p-1\)
give the bound \(\exp(-c_2 a^{p-1})\), with \(c_1,c_2>0\).
On \(|v|\le\pi\sqrt V\) take the characteristic function of
\((S-n)/\sqrt V\) at \(v\), extending it by zero outside this interval.
Taylor expansion and these bounds give convergence in \(L^1(\mathbb R)\)
to \(e^{-v^2/2}\). Fourier inversion gives, uniformly in integers \(l\),
\[
 \sqrt{2\pi V}\Pr(S=n-l)=e^{-l^2/(2V)}+o(1).
\]
Since \(J/\sqrt V\to0\) in probability, the ratio in (6) tends to one.
Factoring \(C_n\) now gives
\[
 \frac1{U_0}\sum_i\frac1{w+z_{n,i}}
     =\frac{d_n\dot C_n(wd_n)}{U_0 C_n(wd_n)}
     \longrightarrow \frac{W(w)}{w}.                            \tag{7}
\]

By the Stieltjes representation in Kalugin, Jeffrey, Corless and Borwein,
[equations (2.3)–(2.4) and Remark 2 crediting Pakes](https://www.uwo.ca/apmaths/faculty/jeffrey/pdfs/StieltjesLamW.pdf#page=6),
\[
 \frac{W(w)}{w}=\int_{1/e}^{\infty}
              \frac{\Im W(-z+i0)}{\pi z}\,\frac{dz}{z+w}.
\]
For \(0<y<\pi\) the upper boundary value is
\(W(-Z(y)+i0)=-u(y)+iy\).
Indeed the imaginary part is in \((0,\pi)\), and substituting
in \(We^W=-Z(y)\) gives the displayed parametrization.
Thus the measure in (7) has limiting density \(y/(\pi z)\) at
\(z=Z(y)>1/e\), zero below \(1/e\). Its integral up to \(Z(y)\)
is \(H(y)\) by the derivative identity above. Applying (4) with
\(k=1\) proves (5).

## Which ranks violate the sign?

At a root of magnitude \(x\) let \(Re^{i\theta}\) be the
[first saddle](ordinary-contact.md#the-first-saddle) for \(A-xB\).
Set \(Y=R\theta,\ U=D^2 A(R)/R^2,\ \Lambda=xe^R\).
We first relate the radius to the scale in (5). Along every
sequence with \(x/d_n\) bounded the positive saddle \(r\) for
\(A+xB\) satisfies \(r=a+O(1)\) by the positive comparison
above and \(r\le a\). The [radius comparison](ordinary-root-margin.md#comparing-the-two-radii)
gives \(R=a+O(1)\). Extract limits \(R-a\to s,\ Y\to y\),
\(x/d_n\to z\). Then \(\Lambda/U\to\lambda=z e^s\).
By the [outermost-radius calculation](ordinary-margin-second.md#the-outermost-radius),
\(\lambda\ge1\), \(s=\lambda\cos y\), and either
\(\lambda=1,\ y=0\), or \(0<y<\pi,\ \lambda=y/\sin y\).
Consequently \(s=u(y)\), \(z=Z(y)\). Strict increase of \(Z\)
identifies the limit \(y\) whenever \(z\) is prescribed.

For \(R\to\infty\), [equation (10) of the two-term proof](ordinary-margin-second.md#thresholds-four-and-higher)
gives
\[
 M_{n,i}=m(R)+o(1/R),\qquad
 m(R)=\frac{n+1}{n+1+R^2 A''(R)} .                               \tag{8}
\]
Replacing \(n\) by \(n+1\) here costs \(O(1/n)\), and \(R\le a+1+o(1)\).
For \(R=a+O(1)\), expansion of the two highest powers yields
\[
 \frac{R^2 A''(R)}n
     =p-1+\frac{p(p-1)}{a}(R-a-q)+O(a^{-2}).
\]
Hence, along every sequence \(z_{n,i}\to Z(y)\),
\[
          a(M_{n,i}-1/p)\longrightarrow
                   \frac{p-1}{p}(q-u(y)).                       \tag{9}
\]
In particular, if \(i/U_0\to h\in(0,\infty)\), take the unique
\(y\) with \(H(y)=h\). Applying (5) on either side of \(y\) shows
that \(z_{n,i}\to Z(y)\), so (9) also gives the margin at that rank.

It remains to exclude violations at unbounded \(z_{n,i}\).
Suppose \(M_{n,i}\le 1/p+O(1/a)\) along any sequence.
The [uniform lower bound and bounded-radius estimate](ordinary-root-margin.md)
give \(M_{n,i}\to1/p\) and \(R\to\infty\). Equation (8) first
forces \(R/a\to1\). Throughout this range
\(m'(R)\sim-(p-1)/(pa)\), and \(m(a)=1/p+O(1/a)\).
Thus \(R\ge a-O(1)\) by (8), whence \(R=a+O(1)\).
If \(\Lambda/U\) were unbounded, a subsequence with
\(\Lambda/U\to\infty\) would have \(a-R\to\infty\) by the
outermost-radius calculation. It follows that \(\Lambda/U\)
and \(z_{n,i}\) are bounded.

For \(c<1\) fix \(0<y_-<y_c<y_+<\pi\).
Eventually every root with \(z_{n,i}\le Z(y_-)\) has
\(M_{n,i}<T_n(c)\), and every root with \(M_{n,i}\le T_n(c)\)
has \(z_{n,i}< Z(y_+)\). Indeed a counterexample to either
inclusion has a subsequence to which (9) applies, contradicting
strict decrease of \(u\). Since the roots are ordered by magnitude,
(5) gives the rank bounds of Theorem 1 on letting \(y_\pm\to y_c\).
For \(c=1\) the upper inclusion holds for every \(y_+>0\) below
\(\pi\). For \(c>1\) the upper restriction \(u(y)\le1\) precludes
even a single violating sequence. Taking \(c=q\) proves (1).

## A shrinking interval at the fold

The \(o(U_0)\) error in (5) does not resolve ranks \(i=o(U_f)\).
We evaluate the same logarithmic derivative on the real side of
the fold. Take \(\eta\) as in (3) and fix \(s>0\). Write
\[
 x_s=x_f(1-\eta s),\qquad F_s=A-x_s B,\qquad G_s(R)=DF_s(R)-n .
\]
The smaller positive solution \(R_s\) of \(G_s(R)=0\) satisfies
\[
 R_s=R_f-\sqrt{2\eta s}\,(1+o(1)),\qquad
 K_s=\frac{D^2F_s(R_s)}{R_s^2}\sim U_f\sqrt{2\eta s}.             \tag{10}
\]
Indeed \(G_s(R_f)=\eta s x_f DB(R_f)\sim\eta s R_f U_f\)
and \(G_s'(R_f)=\eta s R_f U_f\). Also
\[
 G_s''(R_f)=\frac{D^3F_s(R_f)-D^2F_s(R_f)}{R_f^2}
           \sim -R_f U_f,\qquad
 G_s'''(R)=O(R_f U_f)\quad (|R-R_f|\le1).
\]
These estimates use \(D^k B(R)\sim R^k e^R\) for fixed \(k\)
and the two exact fold equations. For bounded real \(v\) this gives
\[
 \frac{G_s(R_f+v\sqrt\eta)}{R_f U_f\eta}
           \longrightarrow s-v^2/2
\]
with its first \(v\)-derivative. The negative limiting zero has
positive derivative and selects the smaller branch since
\(D^2 A/D^2 B\) decreases strictly. Now \(K_s=G_s'(R_s)/R_s\),
proving (10).

By the [first-root estimate](ordinary-margin-airy.md#the-nonreal-branch-near-the-fold)
all \(\Delta_{n,i}>0\) eventually. In particular \(0<x_s<x_f<x_{n,1}\)
for large \(n\). Let \(Q_n(s)=x_f\dot C_n(-x_s)/C_n(-x_s)\).
We claim
\[
 Q_n(s)=x_f B(R_f)-U_f\sqrt{2\eta s}+o(U_f\sqrt\eta).             \tag{11}
\]
On the circle \(z=R_se^{iu/R_s}\), put
\(\phi(u)=F_s(z)-F_s(R_s)-inu/R_s\).
Here \(x_s e^{R_s}/U_f\to1\) and
\(K_s/U_f^{2/3}\to\infty\) by \(U_f\eta^{3/2}\to\infty\).
The [real Gaussian estimate](ordinary-contact.md#local-integrals-and-the-fold)
gives
\[
 \int_{-\pi R_s}^{\pi R_s}e^{\phi(u)}\,du\sim\sqrt{2\pi/K_s}.
\]
In detail the local real part is at most
\(-K_su^2/2-c_3 U_f u^4\) for a fixed \(c_3>0\). The cubic
error on bounded multiples of \(K_s^{-1/2}\) is
\(O(U_f/K_s^{3/2})=o(1)\). The
[separated arcs](ordinary-contact.md#large-radii) lose at least
\(c_4 U_f\) for some \(c_4>0\).
In the integral for \(Q_n(s)-x_fB(R_s)\) the numerator has
the extra factor
\[
 |x_f(B(z)-B(R_s))|
       \le x_f B'(R_s)|u|=O(U_f|u|)
\]
by the nonnegative coefficients. Thus the centered numerator is
\(O(U_f/K_s)\), and division gives
\(O(U_f/\sqrt{K_s})=o(U_f\sqrt\eta)\) since
\(K_s\eta\to\infty\). Finally \(x_f B'(R)\sim U_f\) throughout
\([R_s,R_f]\), so (10) gives (11). Keeping \(x_f B(R_f)\)
exact permits subtraction at two different values of \(s\).

Put \(v_i=\Delta_{n,i}/\eta\). Factoring at the negative mark gives
\[
 Q_n(s)=\sum_i\frac1{\Delta_{n,i}+\eta s}.
\]
For \(s>0,\ s\ne1\), subtraction in (11) yields
\[
 \frac{1}{U_f\eta^{3/2}}\sum_i\frac1{(v_i+s)(v_i+1)}
 =\frac{Q_n(s)-Q_n(1)}{(1-s)U_f\sqrt\eta}
 \longrightarrow\frac{\sqrt2}{1+\sqrt s}.
\]
The limit equals
\[
 \int_0^\infty\frac{\sqrt{2v}}{\pi(v+s)(v+1)}\,dv
\]
by substituting \(v=t^2\) and taking partial fractions.
Equation (4) with \(k=2\) therefore gives, for every fixed \(Z>0\),
\[
 \frac{\#\{i:\Delta_{n,i}\le\eta Z\}}{U_f\eta^{3/2}}
        \longrightarrow \frac{2\sqrt{2}}{3\pi}Z^{3/2}.            \tag{12}
\]
The same limit holds with \(<\). For \(i\to\infty,\ i=o(U_f)\)
take \(\eta=(i/U_f)^{2/3}\). The denominator in (12) equals \(i\).
Taking \(Z\) on either side of \((3\pi/(2\sqrt2))^{2/3}\)
brackets the \(i\)-th magnitude and proves the first part of (2).
The constant agrees with the small-\(y\) expansions of (5),
\(H(y)\sim y^3/(3\pi)\) and \(e Z(y)-1\sim y^2/2\).

## Passing to the margins

Along any sequence with \(\Delta_{n,i}\to0\), we have
\(z_{n,i}\to1/e\), so \(R=a+1+o(1)\) by the saddle comparison
preceding (9). The [saddle expansion (7)](ordinary-margin-airy.md#the-nonreal-branch-near-the-fold)
and [margin expansion (11)](ordinary-margin-airy.md#resolving-the-minimum)
give
\[
  \Delta_{n,i}\sim Y^2/2,\qquad
  M_{n,i}-m_f\sim\frac{p-1}{3pa}Y^2
               \sim \frac{b_p}{a}\Delta_{n,i}.                  \tag{13}
\]
This proves the second part of (2). Conversely,
\(M_{n,i}\le m_f+o(1/a)\) forces bounded \(z_{n,i}\) by the
all-rank exclusion above. As
\(a(m_f-1/p)\to(p-1)(q-1)/p\), every limiting \(y\) in (9)
must have \(u(y)\ge1\). Thus \(y=0\) and \(\Delta_{n,i}\to0\).
For each \(0<\epsilon<1\), put \(T=m_f+b_p\eta/a\).
By (13) we eventually have
\[
 \{\Delta_{n,i}\le(1-\epsilon)\eta\}
 \subseteq\{M_{n,i}<T\}
 \subseteq\{M_{n,i}\le T\}
 \subseteq\{\Delta_{n,i}<(1+\epsilon)\eta\}.
\]
Apply (12) and let \(\epsilon\downarrow0\) to obtain (3).
The inclusions use the order of the magnitudes throughout.
They require no monotonicity of the finite list of margins.

In particular, at \(q=1\) take
\(\eta_n=a(1/p-m_f)/b_p=o(1)\).
Equation (3) counts the failures whenever
\(U_f^{2/3}\eta_n\to+\infty\).
If \(U_f^{2/3}\eta_n\to l\) is finite, the
[fixed-rank theorem and its exclusion of diverging ranks](ordinary-margin-airy.md)
give eventual failure at exactly the ranks with \(\alpha_i<l\),
apart from a possible equality \(\alpha_i=l\), where the leading
terms leave that rank undecided. Here \(-\alpha_i\) are the zeros
of the translated cubic integral in that theorem.
For \(U_f^{2/3}\eta_n\to-\infty\) the minimum exceeds \(1/p\)
eventually.

For example, when \(q=1\) the [fold expansion](ordinary-margin-airy.md#the-fold-and-the-common-reference-value)
reduces to
\[
 m_f=\frac1p+\frac{E}{a^2}+O(a^{-3}),\qquad
 E=(p-1)(p-2)\left(\frac{2a_{p-2}}{p^2a_p}-1\right).
\]
At \(q=1,p=3\) we have \(U_f^{2/3}\eta_n\to0\), hence no
failures eventually. For \(q=1,p\ge4\) and \(E<0\), both counts in
(1) are asymptotic to
\(\frac{2\sqrt2}{3\pi}U_f(-E/(b_p a))^{3/2}\), which diverges.
When \(q=1,E>0\) both eventually vanish.

## Resolving cancellations in the short weights

There is a direct rule using the short weights alone. Write
\[
 d_k=\frac{a_k}{(k-1)!},\quad
 \ell=\min\{1\le l\le p-1:l a_{p-l}\ne p a_{p-l+1}\},
 \qquad \beta=\frac{2p-1}{3}.
\]
Use \(\ell=p\) if the set is empty. Define
\[
 E_l=\frac{l a_{p-l}-p a_{p-l+1}}
                 {(p-l-1)!\,p^2 d_p}\quad (1\le l<p),
 \qquad E_p=\frac{p-1}{p^2d_p}.
\]
Then \(m_f-1/p\sim E_\ell a^{-\ell}\).
In particular the exceptional case with all equalities has
\(a_{p-l}=p^l a_p/l!\) and \(DA(z)=d_p z(z+p)^{p-1}\).

To see this let \(R=R_f\) and \(g=DA\). The numerator determining
the sign of \(m_f-1/p\) is
\[
 L=(p-1)(n+1)-(Dg(R)-g(R)),\qquad
 m_f-1/p=\frac{L}{p(n+1+Dg(R)-g(R))}.
\]
The exact fold equations give
\(n=g(R)-Dg(R)\, DB(R)/D^2B(R)\).
Since the omitted terms of the exponential have bounded degree,
\(DB(R)/D^2B(R)=1/(R+1)+O(R^p e^{-R})\).
It follows that
\[
 (R+1)L=p(R+1)g(R)-(R+p)Dg(R)+(p-1)(R+1)+o(1).
\]
The leading degree \(p+1\) cancels. The coefficient of
\(R^{p-l+1}\) for \(1\le l\le p-1\) is
\((l a_{p-l}-p a_{p-l+1})/(p-l-1)!\).
Both the linear and constant coefficients equal \(p-1\).
Now \(R\sim a\) and the denominator in the formula for \(m_f-1/p\)
is asymptotic to \(p^2d_pa^p\). This proves the rule.

If \(\ell=1\), Theorem 1 applies directly. For \(\ell\ge2\)
the following list covers every order of cancellation.

* If \(E_\ell>0\) or \(\ell>\beta\), eventually every margin
  is strictly above \(1/p\), by the positive minimum correction
  at the Airy scale.
* If \(E_\ell<0\) and \(\ell<\beta\), the two counts in (1)
  are asymptotic to
  \[
        \frac{2\sqrt2}{3\pi}U_f
            \left(\frac{-E_\ell}{b_p a^{\ell-1}}\right)^{3/2}.
  \]
  Indeed \(U_f\sim p d_p a^{p-2}\) makes this expression divergent,
  and (3) applies.
* If \(E_\ell<0\) and \(\ell=\beta\), put
  \(l_*=-E_\ell(p d_p)^{2/3}/b_p\). Exactly the fixed ranks
  with \(\alpha_i<l_*\) eventually violate the bound, up to
  the possible rank with \(\alpha_i=l_*\), which is left open.
  All higher ranks pass. This follows from the fixed-rank limit
  and the exclusion of diverging ranks. In particular this last
  ambiguity can occur only for \(p\equiv2\bmod3\).

All the leading equalities in the last case are attainable. When
\(p\equiv2\bmod3,\ p\ge5\), take \(a_{p-l}=p^l a_p/l!\)
for \(l<\beta\), and \(0<a_{p-\beta}<p a_{p-\beta+1}/\beta\).
Scaling the short weights together by \(\lambda>0\) leaves
\(E_\beta\) fixed and multiplies \(l_*\) by \(\lambda^{2/3}\).
This can place \(l_*\) at any prescribed Airy level.
