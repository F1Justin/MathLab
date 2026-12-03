# Reciprocal hard-rod gaps and a larger all-shape range

Let \(d=\lfloor n/j\rfloor\ge2,\ B=d+2\). Then

* if \(j\ge B^{40d^2}\), every \(0<\kappa\le1\) gives \(d\) simple negative roots;
* along every sequence with \(n\to\infty,\ d^3\log(d+2)=o(\log j)\), the same conclusion holds eventually for **every \(0<\kappa\le\infty\) simultaneously**.

The first range includes \(j=\lceil n/(\log n)^{1/3}\rceil\), and the second includes \(j=\lceil n/(\log n)^{1/4}\rceil\). We work directly with reciprocal roots, including the zero reciprocal root at an integer continuum length.

## A quantitative separation estimate

For \(a\ge0,\ d\le x\le d+1\), write the [continuum hard-rod polynomial](../../phase-nine/ordered/proportional-cutoffs.md) as
\[
    Y_a(x,s)=\prod_{i=1}^d(1+\lambda_i s),\qquad
    \lambda_1>\cdots>\lambda_d\ge0,
\]
where \(\lambda_d=0\) at \(x=d\). Put \(A_a=\max(1,a-1)\). We shall prove
\[
       \lambda_i-\lambda_{i+1}\ \ge\ B^{-(9d+3 A_a+2)}
                 \qquad(1\le i<d).                                  \tag{1}
\]
Since \([s^k]Y_a(y,s)\le y^k/k!\) for \(k\ge1,\ y>1\), we have \(0\le\lambda_i\le d+1\). At noninteger \(y>0\) define \(l=\lfloor y\rfloor\) and
\[
       P_l(y,v)=v^lY_a(y,-1/v).
\]
This is a monic polynomial. In each noninitial unit band its differential equation is the polynomial identity
\[
      \partial_y P_l(y,v)=-w_a(y)P_{l-1}(y-1,v),                    \tag{2}
\]
valid also at \(v=0\). In the initial band \(P_0=1\).

Let \(\gamma=\lambda_i-\lambda_{i+1}\) and \(v_0=\lambda_i\). Take \(I=z+[1/8,3/8]\) with \(z=d\) if \(x-d\ge1/2\), and \(I=z+[5/8,7/8]\) with \(z=d-1\) otherwise. Thus \(I\subset(x-1,x)\) has length \(1/4\). For every \(y\in I\), \(P_z(y,\cdot)\) has a root between \(\lambda_i\) and \(\lambda_{i+1}\), by continuum interlacing and monotonicity of the map \(s\mapsto-1/s\) on the negative axis. There is one point concerning \(\lambda_d=0\). In this case \(x=d\) and the polynomials at \(y\) and \(x\) both have degree \(d-1\) before reciprocation. Directed strict interlacing puts the earliest negative zero at \(y\) to the left of the earliest negative zero at \(x\), so its reciprocal lies in \((0,\lambda_{d-1})\) as required. The coefficient bound gives
\[
   |\partial_v P_z(y,v)|\le e d B^{d-1}\le B^{d+1}
                  \quad(0\le v\le d+1).
\]
It follows that \(|P_z(y,v_0)|\le\gamma B^{d+1}\) on \(I\).

## An integrated form of repeated root propagation

Set \(F_i(y)=P_{z-i}(y-i,v_0)\) for \(i=0,\ldots,z\) on \(I\). Then \(F_i'=-w_a(y-i)F_{i+1}\) and \(F_z=1\). Let \(I=[\ell,h]\) and set \(\psi(y)=[(y-\ell)(h-y)]^z\). Its integral is at least \(144^{-z}/12\) by restriction to the middle third. On the complex neighborhood \(\Omega=\{\operatorname{dist}(\zeta,I)<1/32\}\), \(|\psi|\le1\).

Write \(\chi_z=\psi\) and recursively \(\chi_i=(\chi_{i+1}/w_a(\cdot-i))'\) in decreasing order of \(i\). Each step lowers the endpoint vanishing order by at most one. Integration by parts in (2) therefore gives the exact identity
\[
                    \int_I \psi=\int_I F_0\chi_0 .
\]
The inverse weights are holomorphic on \(\Omega\), using the logarithms of \(\zeta-i\) and \(\zeta-i-1\) in the right half-plane. If \(m=z-i\ge1\), then \(\Re(\zeta-i)\ge m+3/32\). For \(a\ge1\), from
\[
 \frac{1}{w_a(Y)}
 =\frac{Y}{Y+a-1}\left(\frac{Y}{Y-1}\right)^{a-1}
\]
the first modulus is at most one. The second is bounded by \(((m+3/32)/(m-1+3/32))^{a-1}\). For \(0\le a\le1\) that power has modulus at most one, while the first modulus is at most \((m+3/32)/(m-1+3/32)\). Multiplication over all levels yields the telescoping bound
\[
 \prod_{i=0}^{z-1}\sup_{\Omega}|1/w_a(\zeta-i)|
   \le\left(\frac{z+3/32}{3/32}\right)^{A_a}
   \le (12B)^{A_a}.
\]
Cauchy's derivative estimate on nested neighborhoods of \(I\) costs at most \(64(z+1)\) per derivative. For instance, take the \(i\)-th radius \(i/[32(z+1)]\) and use circles of half the clearance to the next neighborhood. Consequently
\[
  \sup_I|\chi_0|\le[64(z+1)]^z(12B)^{A_a},
  \qquad
  \sup_I|F_0|\ge\frac{1}{3[9216(z+1)]^z(12B)^{A_a}}
                 \ge B^{-(8d+3A_a+1)} .
\]
Here \(B\ge4,\ 9216(z+1)\le B^8,\ 12B\le B^3\). Combining the last inequality with the interlacing upper bound on \(F_0\) proves (1).

## Finite rows

For \(a\le1\), (1) gives gaps at least \(B^{-12d}\). The monic degree-\(d\) reciprocal polynomial at \(x\) therefore has magnitude at least \(B^{-13d^2}\) at every midpoint of consecutive reciprocal roots. The [finite transfer estimate](quantitative-rod-gaps.md) bounds the reciprocal polynomial's error at all these midpoints by \(B^{38d}/j\). Under \(j\ge B^{40d^2}\) all \(d-1\) midpoint signs persist. The two signs at infinity give \(d\) simple roots of the reciprocal polynomial. Its nonzero constant term permits reciprocation, and the original mark coefficients are positive, giving simple negative roots of the Gamma row.

For \(1\le a\le C d^2\), (1) gives gaps at least \(B^{-O_C(d^2)}\) and the midpoint margins are at least \(B^{-O_C(d^3)}\). The [moderate-shape coefficient transfer](all-shapes-growing-degrees.md) gives an error at most \(B^{O_C(d^2)}/j\). Thus \(d^3\log B=o(\log j)\) suffices for every fixed \(C\). In any hypothetical counterexample sequence, bounded degrees are already excluded by the [all-shapes proportional theorem](all-shapes-proportional.md). Take \(d\to\infty\). If \(\kappa/d^2\) is bounded the preceding two estimates apply. Otherwise extract a subsequence with this ratio tending to infinity. Now \(n/(j\sqrt\kappa)\to0\) and \(j/\sqrt{n\log(2n)}\to\infty\), so the [negative-binomial concentration proof](growing-degrees.md) excludes that subsequence. The same reference covers the ordinary endpoint.
