# The sharp modulus of continuity at infinite Gamma shape

Fix \(j\ge6\). Write \(m=j-1\), \(X(w)=\sum_{\ell=1}^m w^\ell/\ell!\)
and use the reciprocal coordinate \(h=1/\eta\) for \(\kappa=X(\eta)\).
For the [limiting nonreal fraction](gamma-physical.md) put
\[
 Q(h)=F_j(X(1/h))\quad(h>0),\qquad Q(0)=0.
\]
The [analytic approximation](../../../phase-ten/ordered/finite-shape-nonreal-expansion.md#analytic-approximation-to-all-algebraic-orders)
gives every algebraic order of \(Q\) at zero. The
[two jumps per half-period](gamma-nonanalytic.md) determine the
largest change in \(Q'\) over a short interval anywhere near zero.

Let \(\varphi=2\pi/m\), \(s=\sin\varphi\), \(b=1-\cos\varphi\),
\(C=js/\pi\) and \(\tau=\pi/s\). Use \(v\in(0,\pi/2)\) with
\(v\cot v=b\) and define
\[
 A_0=be^{-b},\qquad B_0=(v/\sin v)e^{-b},\qquad
 E(y)=e^{-b(y+1)},\qquad W(y)=2(B_0-A_0)E(y)/y^2 .
\]

**Theorem.** On every sufficiently short fixed interval \([0,h_0]\),
\(Q\) is \(C^1\). Its derivative has a finite right derivative at zero
even though \(Q''\) is unbounded arbitrarily close to zero.
For \(x=\log(1/\delta)\), as \(\delta\downarrow0\),
\[
 \omega(\delta)=
 \sup_{\substack{h,t\in[0,h_0]\\ |h-t|\le\delta}}|Q'(h)-Q'(t)|
 =\frac{C\delta}{b^3}
       \bigl(x^3-6x^2\log x+O(x^2)\bigr).                         \tag{1}
\]
Thus \(Q'\) is Hölder continuous for every exponent \(0<\alpha<1\)
and fails to be Lipschitz on every such interval.

The next term oscillates. Let \(U>0\) solve \(W(U)=\delta\), and put
\[
 r=U+1-\tau\left\lfloor (U+1)/\tau\right\rfloor,\qquad
 R(\delta)=\frac{\omega(\delta)/(C\delta)-U^3}{U^2}.
\]
Uniformly for \(r\) in any compact subinterval of \((0,\tau)\),
\[
 R(\delta)=-1-3r+O(1/U).                                         \tag{2}
\]
Over all \(\delta\downarrow0\) the set of limit points of \(R\) is
exactly \([-1-3\tau,-1]\).

## Curvature on each short interval

Use \(f(\eta)=Q(1/\eta)\) and the notation of the
[jump theorem](gamma-nonanalytic.md). Its analytic approximation to
\(\Theta\), including the first \(\eta\)-derivative of the error,
and its bounds \(I,I'=O(E(\eta)/\eta)\) give an analytic germ
\(\mathcal A\) at zero with \(\mathcal A(0)=0\) and
\[
 Q(h)-\mathcal A(h)=O(e^{-c/h}),\qquad
 Q'(h)-\mathcal A'(h)=O(e^{-c/h})                                 \tag{3}
\]
for some \(c>0\). Here the factor \(\eta^2\) in changing derivatives
is absorbed by decreasing \(c\). The bounds hold also at the jumps
by continuity of the first derivative. Taking right difference
quotients gives \(Q'(0)=\mathcal A'(0)=jv/\pi\) and
\(\lim_{h\downarrow0}(Q'(h)-Q'(0))/h=\mathcal A''(0)\).

Write \(\eta_{-,k}<\eta_{+,k}\) for the two jump locations and
\(\sigma_k\) for the solution of \(\Gamma(\sigma_k)=k\pi\).
The intervals in the reciprocal coordinate are
\[
 \begin{aligned}
 J_k&=(1/\eta_{+,k},1/\eta_{-,k}),\qquad \sigma_k=k\tau-1+O(1/k),\\
 w_k&=|J_k|=W(\sigma_k)(1+O(1/\sigma_k)).
 \end{aligned}                                                    \tag{4}
\]
These follow from equation (1) of the jump theorem. The earlier
[stationary phase curves, equation (3)](../../../phase-ten/ordered/stationary-two-branch-folds.md#creation-of-stationary-phase-curves)
give the exponential scale on fixed interior marking intervals.
Here \(B_0-A_0\) uses both moving endpoints.

We need one extra term in the curvature. With
\(\zeta=e^{i\varphi}\), the [moving polynomial pair](../../../phase-ten/ordered/oscillating-polynomial-pair.md#the-moving-pair)
has \(p=(\eta+1)\zeta-1+O(\eta^{-1})\) and
\[
 \begin{aligned}
 T&=p\left(\frac{Y'(p)}{Y(p)}-\frac{X''(p)}{2X'(p)}\right)-\frac12
   =p-\frac m2+O(\eta^{-1}),\\
 \Im T&=s(\eta+1)+O(\eta^{-1}).
 \end{aligned}
\]
Indeed \(Y(w)=e^w-1-X(w)\) gives \(Y'(p)/Y(p)=1+O(e^{-c\eta})\)
and \(pX''(p)/X'(p)=m-1+O(\eta^{-1})\). Also
\[
 D=\frac{X'(\eta)e^{-\eta}Y(p)}{pX'(p)}
   =\frac{E(\eta)}{\eta}e^{is(\eta+1)}
               d(1/\eta)(1+O(e^{-c\eta})),\qquad d(0)=1 .
\]
The factor \(d\) is analytic at zero since it is the product of
\(\eta X'(\eta)/(pX'(p))\) and \(\exp(p-(\eta+1)\zeta+1)\).
The exponential error retains its order under differentiation on
the fixed complex disks of the jump theorem. Hence
\(\Gamma'=(\arg D)'=s+O(\eta^{-2})\).

When \(h\in J_k\) we have \(\Gamma-k\pi=O(E(\eta))\).
At the stationary point \(q\), equations (6)–(8) of the
jump theorem give, with \(E=E(\eta)\),
\[
 \begin{aligned}
 G_u&=2|D|\Im T+O(E^2),\qquad G_\eta=(-1)^k\Gamma'+O(E),\\
 2|D|\frac{G_\eta^2}{G_u}
    &=\frac{\Gamma'^2}{\Im T}+O(E/\eta)
    =s(\eta^{-1}-\eta^{-2})+O(\eta^{-3}).
 \end{aligned}
\]
All remaining terms of \(I''\) are \(O(E/\eta)\). Since
\(\Theta''=O(\eta^{-3})\), this gives
\(f''=-C(\eta^{-1}-\eta^{-2})+O(\eta^{-3})\) inside the interval.
Outside the closed intervals the leading terms of
\(\eta^4 f''+2\eta^3 f'\) cancel by equation (3) of the jump theorem.
Consequently
\[
 Q''(h)=\eta^4 f''(\eta)+2\eta^3 f'(\eta)=
 \begin{cases}
 -C\bigl(\sigma_k^3-\sigma_k^2+O(\sigma_k)\bigr),&h\in J_k,\\
 O(1),& h>0,\ h\notin\bigcup_k\overline{J_k}.
 \end{cases}                                                     \tag{5}
\]
The substitution of \(\sigma_k\) in the first line uses
\(|\eta-\sigma_k|=O(E(\sigma_k))\). All bounds are uniform on
the indicated open pieces.

## Which interval gives the largest change?

Take \(k_0\) large enough that all \(J_k\) for \(k\ge k_0\) lie
inside \([0,h_0]\). Any omitted intervals meeting this range are
finite in number and have bounded one-sided curvatures. We claim
\[
 \frac{\omega(\delta)}{C\delta}
 =\max_{k\ge k_0}
    (\sigma_k^3-\sigma_k^2)\min(1,w_k/\delta)+O(U).               \tag{6}
\]
For the lower bound take a subinterval of length
\(\min(\delta,w_k)\) in \(\overline{J_k}\) and use (5).
The error after division by \(C\delta\) is \(O(U)\) uniformly in
\(k\), since \(\sigma_k\min(1,w_k/\delta)=O(U)\) by (4) and
\(W(U)=\delta\). The maximum exists by exponential decay.

For the upper bound choose \(M>1\) with \(cM>b\). In
\([0,1/(MU)]\) the change of \(Q'\) over any distance at most
\(\delta\) is \(O(\delta)\) by (3), since \(e^{-cMU}=o(\delta)\).
On \([1/(MU),h_0]\) successive intervals are separated by at
least a constant times \(U^{-2}\), by (4) and the exponential
displacements in the jump theorem. Thus an interval of length
\(\delta\) meets at most one of them there. Apply (5) separately
to its intersection with that interval and to the remaining
pieces. Continuity of \(Q'\) joins the bounds, including when we
split at \(1/(MU)\). This proves (6).

For any fixed \(\epsilon>0\), terms with \(\sigma_k>U+\epsilon\)
in (6) are at most
\[
 U^2(\sigma_k+O(1))e^{-b(\sigma_k-U)}
 \le U^3\bigl(e^{-b\epsilon}+O(1/U)\bigr).
\]
The other terms are at most
\(U^3+(3\epsilon-1)U^2+O_\epsilon(U)\).
Taking \(k=\lfloor(U+1-\epsilon)/\tau\rfloor\) gives
\[
 U-\epsilon-\tau+O(1/U)\le\sigma_k\le U-\epsilon+O(1/U).
\]
Its interval has \(w_k>\delta\) for large \(U\), so this choice
gives at least \(U^3-(1+3\epsilon+3\tau)U^2+O_\epsilon(U)\).
Letting \(\epsilon\downarrow0\) confines all limit points of \(R\)
to the claimed closed interval.

When \(r\) stays away from both \(0\) and \(\tau\), choose
\(k=\lfloor(U+1)/\tau\rfloor\). Then
\(\sigma_k=U-r+O(1/U)\), \(w_k>\delta\), and
\(\sigma_{k+1}>U+\epsilon\) for some fixed \(\epsilon>0\).
This \(k\) maximizes (6), since the earlier cubic factors are
smaller and all later terms satisfy the exponential bound.
Expansion gives (2). Each fixed \(r\in(0,\tau)\) recurs along
\(U=k\tau-1+r\). Closure supplies the two extreme limit points.

Finally \(x=b(U+1)+2\log U-\log(2(B_0-A_0))\), whence
\(U=(x-2\log x)/b+O(1)\). Substitution into
\(\omega(\delta)=C\delta(U^3+O(U^2))\) proves (1). \(\square\)
