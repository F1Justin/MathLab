# Correlations between the endpoints of large blocks

Fix integers \(n\ge0,\ j\ge2\) and real \(\kappa>0\), with \(F_0=1\). For an ordered set partition with block
sizes \(m_1,\ldots,m_b\), the endpoint of block \(r\) is the cumulative
size \(s_r=m_1+\cdots+m_r\). Write \(I_i=1\) if a block of size at least
\(j\) ends at \(i\), and \(I_i=0\) otherwise. The endpoint refinement is
\[
 F_n(\mathbf t)=\sum_{m_1+\cdots+m_b=n,\ m_r\ge1}
      \frac{(\kappa)_b}{b!\,\kappa^b}
      \prod_{r=1}^b\frac{t_{s_r}^{[m_r\ge j]}}{m_r!}.
\]
Here \(b\) varies and \((\kappa)_b\) is rising. The multinomial count of
label assignments gives \(n!F_n(t,\ldots,t)=R_{n,j}^{(\kappa)}(t)\)
in the [Gamma family](https://hexagonmath.org/2612.00306v1).
Probabilities refer to the weights at \(\mathbf t=\mathbf1\), divided
by \(F_n(\mathbf1)\).

[ProgramComputer](https://github.com/ProgramComputer/open-math-research/issues/1#issuecomment-7205558087)
proved positive covariance and the corresponding obstruction to stability
for ordered block starts at \(0,j\) when \(n=2j\). Reversing the composition
identifies these with the endpoints \(2j,j\) here. The ordered covariance
below covers every admissible location and every length, and the stability
classification allows every positive shape.

**Theorem.** The endpoint polynomial is real stable exactly when
\(n<2j\). For the ordered model \(\kappa=1\), every pair at the first
possible separation has strictly positive covariance,
\[
 \operatorname{Cov}(I_i,I_{i+j})>0 \qquad (j\le i\le n-j).
\]
For fixed \(0<\kappa\le1\) the same strict sign holds in the interior
limit \(i,n-i\to\infty\). For every fixed \(\kappa>0\) that limiting
covariance takes both signs infinitely often as the separation varies.

These statements concern the actual block endpoints. Whether the
[univariate ordered rows](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)
have only real zeros and interlace at every order remains a separate
question. The [total-block refinement](../../../phase-eight/ordered/refinement-obstruction.md)
uses different variables.

## Exact stability threshold

If \(n<2j\), \(F_n\) is constant or affine with positive constant and
nonnegative linear coefficients. Now take \(n\ge2j\) and
\(i=j,\ k=2j,\ \ell=j+1\). Both endpoints \(i,k\) occur together in
the composition beginning with two blocks of size \(j\). Each precludes
the endpoint \(\ell\), which can occur on its own. Set \(t_\ell=u\)
and every other variable to one. The Rayleigh difference
\[
 \Delta_{ik}=\partial_i F_n\,\partial_k F_n-F_n\,\partial_{ik}F_n
\]
is affine in \(u\) with slope
\(-\partial_\ell F_n(\mathbf1)\partial_{ik}F_n(\mathbf1)<0\).
It is negative for sufficiently large positive \(u\), contradicting
the necessary inequality for real stability of a multiaffine polynomial
([Brändén, Theorem 5.6](https://arxiv.org/pdf/math/0605678#page=9)).
This argument works for any strictly positive weights on compositions.
The stability cutoff is also immediate from the support obstruction in
[Brändén, Corollary 3.3](https://arxiv.org/pdf/math/0605678#page=4).
Compare the induced three-vertex path in
[Leake and Ryder, Proposition 3.7](https://www.numdam.org/item/ALCO_2019__2_5_781_0.pdf#page=12).

## The renewal kernel

First use the auxiliary law with composition weights
\(\kappa^{-b}\prod_r1/m_r!\). This is the ordered law at \(\kappa=1\).
Write \(Y(z)=\sum_{h\ge j}z^h/h!\) and put
\[
 A(z)=\frac{\kappa}{1+\kappa-e^z},\qquad
 B(z)=\frac{Y(z)}{1+\kappa-e^z},\qquad
 A_m=[z^m]A(z),\quad B_m=[z^m]B(z),
\]
with \(B_m=0\) for \(m\le0\). The unrestricted composition series is
\(A\), and the series for a composition ending with a large block is
\(B=A Y/\kappa\). Cutting at specified endpoints \(i_1<\cdots<i_r\)
gives the joint inclusion probability
\[
  B_{i_1}B_{i_2-i_1}\cdots B_{i_r-i_{r-1}} A_{n-i_r}/A_n.       \tag{1}
\]
In particular, for \(j\le i<k\le n\) the covariance has the sign of
\[
                  A_n B_{k-i}-A_{n-i}B_k.                     \tag{2}
\]

For the auxiliary law there is an exact determinantal representation
\[
 \mathbb E \prod_{i=j}^n t_i^{I_i}
   =\det\big(I+\operatorname{diag}(t_i-1)K\big),\qquad
 K_{ik}=\frac{A_{n-i}B_k}{A_n}-B_{k-i}.                         \tag{3}
\]
Indeed each principal determinant is (1). In its multilinear row
expansion the last row must use the rank-one part, hence every earlier
row must use the strictly upper triangular part. Only the cyclic
permutation remains and its sign cancels all the minus signs. This
is the rank-one plus triangular construction for loop-free chains
([Borodin, Theorem 1.1 and Lemma 1.2](https://arxiv.org/pdf/math/0605168#page=2)).

In any representation of the form (3), the two-point covariance is
\(-K_{ik}K_{ki}\). Strict positivity precludes a Hermitian or entrywise
nonnegative kernel, even after diagonal similarity. A general similarity need not preserve individual principal minors.
In fact for \(n\ge 2j+1\) this particular \(K\) cannot even be similar to a
Hermitian matrix. With \(N=n-j+1\), its triangular part has rank \(N-j\)
since its first nonzero superdiagonal is the \(j\)-th. Its final row
and initial column vanish. The outer product in (3) has both the last
coordinate of its column factor and the first coordinate of its row
factor nonzero. Its addition therefore raises the rank by one (use
the first column to clear the other added columns). Hence
\(\operatorname{rank}K=n-2j+2>\lfloor n/j\rfloor\). The right side
counts all nonzero eigenvalues with algebraic multiplicity by the
degree of \(\det(I+(t-1)K)\). Thus zero has a nontrivial Jordan block.

## The ordered model at every length

Take \(\kappa=1,\ \rho=\log2,\ a_m=\rho^m A_m,\ w_h=\rho^h/h!\).
We use the uniform bounds
\[
     0.69<a_m<0.73\qquad(m\ge1).                               \tag{4}
\]
In fact \(a_0=1,\ a_m=\sum_{h=1}^m w_h a_{m-h}\), and
\(\sum_{h\ge1} w_h=1\). Since
\(\sum_{h\ge m}w_h/w_m\le\sum_{h\ge1} w_h/w_1=1/\rho\),
induction gives \(a_m\ge\rho\). The series
\(\rho=2\sum_{r\ge0}3^{-2r-1}/(2r+1)\) gives
\(0.69<\rho<0.694\) using two terms and a geometric tail.
Thus \(a_1=\rho,\ a_2=3\rho^2/2,\ a_3=13\rho^3/6\) are below
\(0.725\), and \(\sum_{h\ge4}w_h<0.018\). If the preceding positive
indices are bounded by \(M\le1\), the next term \(a_m\) is at most
\(M+(1-M)w_m\). Starting at \(M=0.725\), each increment of this
bound is at most \(0.275w_m\). Their sum proves (4).

Set \(u_s=j!\rho^s/(j+s)!\) and \(U_j(\rho)=\sum_{s\ge0}u_s\).
For \(j\ge2\),
\[
 U_j(\rho)\le U_2(\rho)
    \le1+\frac{\rho}{3}+\frac{\rho^2}{12(1-\rho/5)}<1.279,
 \qquad u_i\le\rho^2/12<0.041\quad(i\ge j).
\]
As \(B_j=1/j!\), for every \(j\le i\le n-j\) we obtain
\[
 \frac{\rho^i B_{i+j}}{B_j}
 =\sum_{s=0}^i u_s a_{i-s}
 \le0.73\,U_j(\rho)+0.27\,u_i
 <0.94474<\frac{0.69}{0.73}<\frac{a_n}{a_{n-i}}.
\]
This is precisely the strict positive sign in (2) for \(k=i+j\).
For example, \(n=4,\ j=2\) gives
\(\Delta_{24}(\mathbf1)=(3/4)(23/24)-(75/24)(1/4)=-1/16\).

## The Gamma tilt and the interior limit

Return to fixed \(\kappa>0\) and put \(\rho=\log(1+\kappa)\).
The original law is the auxiliary law tilted by
\(W_b=(\kappa)_b/b!\). Under the auxiliary law, for real \(s\) near
zero the moment generating function of \(b\) is
\[
 \frac{[z^n]\big(1-e^s(e^z-1)/\kappa\big)^{-1}}{A_n}.
\]
The unique nearest pole of the numerator series is the simple positive
pole \(\rho_s=\log(1+\kappa e^{-s})\). Subtracting its principal
part leaves a series analytic in a larger disk. The logarithm of the
display divided by \(n\) therefore converges to
\(\Lambda(s)=\log(\rho/\rho_s)\), with
\(\mu=\Lambda'(0)=\kappa/((1+\kappa)\rho)\). For each \(\delta>0\),
choose small \(s>0\) with
\(\Lambda(s)<s(\mu+\delta)\) and small \(s<0\) with
\(\Lambda(s)<s(\mu-\delta)\). Exponential Markov bounds then give
\(\Pr(|b/n-\mu|>\delta)=O(e^{-c_\delta n})\).

Stirling's formula gives
\(W_b\sim b^{\kappa-1}/\Gamma(\kappa)\).
On \(|b/n-\mu|\le\mu/2\), the ratio
\(\Gamma(\kappa)W_b/(\mu n)^{\kappa-1}\) is bounded and tends to
one in probability. Outside this event the same ratio grows at most
polynomially in \(n\), since \(1\le b\le n\). The exponential tail
proves convergence in \(L^1\). Dividing by its expectation gives
\(\mathbb E|W_b/\mathbb EW_b-1|\to0\), so the two laws have vanishing
total variation distance.

The pole at \(\rho\) gives
\[
 \rho^m A_m\longrightarrow\mu,\qquad
 \rho^m B_m\longrightarrow p=\frac{Y(\rho)}{(1+\kappa)\rho}.
\]
Applying (1) and the tilt estimate, for fixed \(h\ge1\) we find
\[
 \lim_{i,n-i\to\infty}\operatorname{Cov}(I_i,I_{i+h})
          =p\,(\rho^h B_h-p).                                  \tag{5}
\]
For \(h<j\) this is \(-p^2\). At \(h=j\), \(B_j=1/(\kappa j!)\).
For \(0<\kappa\le1\),
\[
 \frac{p}{\rho^j B_j}
   =\frac{1-e^{-\rho}}{\rho} U_j(\rho)
   \le\frac{2(1-e^{-\rho})(e^\rho-1-\rho)}{\rho^3}<1.
\]
Indeed
\[
 (1-e^{-x})(e^x-1-x)=\frac{x^3}{2}
       +\sum_{\substack{m\ge4\\m\text{ even}}}
             (2-m+x)\frac{x^m}{m!},
\]
and every term after \(x^3/2\) is strictly negative for \(0<x<2\).

**Corollary.** For each \(j\ge2\) the limiting covariance at distance \(j\)
changes sign precisely once as the shape increases. It has the sign of
\(\beta_j-\rho\), where \(\beta_j\) is the unique positive solution of
\[
              f_j(x)=\frac{1-e^{-x}}x U_j(x)=1.
\]
The numbers \(\beta_j\) increase strictly to infinity and \(\beta_2>2\).

For independent \(T\) of density \(j(1-t)^{j-1}\) and \(V\) uniform
on \([0,1]\), the beta integral gives \(U_j(x)=\mathbb E e^{xT}\).
Thus \(f_j(x)=\mathbb E e^{x(T-V)}\) is strictly convex, starts at one
with slope \(1/(j+1)-1/2<0\), and tends to infinity since \(T-V\)
takes strictly positive values with positive probability. This proves
the sign rule by (5). The paired series above is still strictly
negative after the leading term at \(x=2\), using \(m=6\).
At fixed \(x>0\), \(U_j(x)\) decreases strictly to one by the series
and dominated convergence, so the crossings increase without bound.

Finally \(B(z)-p/(1-z/\rho)\) is analytic along the positive real
axis. It has finite radius of convergence since at \(z=\rho+2\pi i m\)
its numerator before pole subtraction is
\(1+\kappa-\sum_{h<j}z^h/h!\), a nonconstant polynomial on this
sequence, so only finitely many of the nonreal poles can cancel.
If the Taylor coefficients were eventually of either weak sign,
subtracting a polynomial and possibly changing sign would contradict
[Pringsheim's theorem, Flajolet–Sedgewick IV.6](https://algo.inria.fr/flajolet/Publications/book.pdf).
This proves both signs occur infinitely often in (5).

The [exact arithmetic check](check_endpoint_correlation.py) enumerates
small compositions, compares the Gamma diagonal with the block recurrence,
checks the principal minors for the auxiliary law and verifies the rational
bounds used in (4). The general conclusions follow from the proofs above.
