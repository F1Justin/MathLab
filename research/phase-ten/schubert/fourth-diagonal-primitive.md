# Fourth-node signs for comparable heights

Let \(c=j_{1,4}\), \(d=g'(c)>0\) and \(g(t)=2J_1(t)/t\). In the fourth half-wave put \(Y=K\theta>3\pi\), \(z=c-Y\). Then \(0\le z<3.90\). The entire equal-cut Bessel triangle has an exact reduction to three integrals over this short final interval. Put \(Q_p(z)=\int_0^z g^{(p)}(c-b)g(b)\,db\). Define
\[
 S_d=4d+Q_0(z),\qquad T_d=-12d/c+Q_1(z),\qquad
 R_d=(48/c^2-3)d+Q_2(z).
\]
For the signed triangular integrals the two diagonal values satisfy
\[
 dE_0(Y,Y)=Y S_d+4T_d,\qquad
 dE_1(Y,Y)=dY^2/2+Y T_d+4R_d+S_d. \tag{1}
\]
In fact the double singles in the empty case give \(YS(Y)\), and in the marked case they give \(Y^2/2+YT(Y)\). Full integration of the two initial segments at each last mark \(t\) gives \(g*g=-4g'\) and \(g'*g=-4g''-g\), respectively, proving (1) with \(S_d=dS\), \(T_d=dT\) and \(R_d=-\int_0^Y g''(t)g(c-t)dt\). Their values at \(Y=c\) follow from those same convolutions and \(g''*g=-4g'''-g'\). The Bessel equation at \(c\) gives \(g''(c)=-3d/c\), \(g'''(c)=(12/c^2-1)d\). Subtracting the common terminal interval gives the three formulas for \(Q_p\).

The [one-dimensional rational checker](check_fourth_diagonal.py) certified \(dE_0(Y,Y)\ge0.604955\), \(dE_1(Y,Y)\ge1.182797\) by enclosing (1) on 63 panels of width \(1/16\). It selects \(c\in(13.323690,13.323700)\) by opposite signs of the forty-term series brackets and the [existing fourth-zero identification](fourth-wave-marked-pair.md). At rational midpoints \(g,g'\) have the same exact alternating bounds; \(g''=-g-3g'/x\) is used only on \(x>9\). The uncertainty in the root contributes at most half its bracket width to any long factor, since all semicircle derivatives have modulus at most one. The derivative of each \(Q_p'\) is bounded by two, its second derivative by four. Composite midpoint summation on \(k\) completed panels of width \(h\) therefore has error at most \(kh^3/6\). A partial panel of length at most \(h\) has its rate between the midpoint rate plus and minus \(h\). These are the only quadrature errors. The three scalar and independent determinant replays ran serially on Kanako with a combined peak of 13,881,344 bytes. [Worker receipt](../verification/fourth-node-and-covariance.log)

The remaining first-cut distance is quadratic. Write \(\delta=Y-X\) and suppose \(0\le\delta\le1.5\). The difference of \(dE_i(Y,Y)\) and \(dE_i(X,Y)\) is the integral over \(X<s<t<Y\). Throughout this corner \(s,t>7.9\). The Bessel energy bounds \(|g(v)|\le2v^{-3/2}\), \(|g'(v)|\le3v^{-3/2}\) and the equation give
\[
 |g(s)|,|g(t)|<.091,\quad |g'(s)|,|g'(t)|<.136,\quad
 \sup_{[s,t]}|g''|<.143.
\]
For \(b=t-s\), use \(|1-g(b)|\le b^2/8\) and telescope the difference \(g^{(i)}(t)-g^{(i)}(s)g(b)\) before taking magnitudes. The corner loss is at most
\[
 \begin{split}
 C_0(\delta)&=.091\delta^2/2+.136\delta^3/6+.091\delta^4/96,\\
 C_1(\delta)&=.170\delta^2/2+.143\delta^3/6+.136\delta^4/96 .
 \end{split}
\]
Here the linear and quadratic terms in \(b\) integrate to \(\delta^3/6\) and \(\delta^4/12\), and \(d<.034\) contributes to the marked constant. In particular \(C_0(1.5)<.185\) and \(C_1(1.5)<.280\).

Consequently every present actual mixed group has the required fourth-node sign for \(n\ge16000,\ K-H\le0.11n\), or for \(n\ge11000,\ K-H\le0.028n\), at every angular position. The [first three half-waves](true-third-wave.md) cover \(Y\le3\pi\). Above that angle, in the empty case use \(X=H\theta\), in each marked case \(X=(H-\max S)\theta\). Thus \(Y-X\le(.11n+2)13.36/n<1.5\) or \(Y-X\le(.028n+2)13.36/n<.38\), respectively. The [integer transfer](fourth-node-aggregate.md) costs \(490\theta\) and \(751\theta\). Its constants also hold throughout \(\theta\le13.36/11000<.001215\). The positive forward remainder is at most \(.282\theta^2\), the forward derivative shift costs at most \(.5625\theta\), and the combined forward bound stays below \(.563\theta\). In the first-mark estimate the residual corrections to \([1+13.36(.409)/2]\theta/4\) cost at most \(13.36(.522+1/6)\theta^2/4\), leaving the bound below \(0.94\theta\). The direct true-node derivative comparison costs \(0.008\theta+0.0041\theta+2\theta/(n+2)+.27(.035)\theta^2<.02\theta\), and \(3/[2(n-1)]+2\theta^2<.12\theta\) follows from \(n\theta>13\). Thus (1)–(3) in the transfer proof retain their constants. In the first range the total losses are at most \(.185+490(13.36/16000)<.595\) and \(.280+751(13.36/16000)<.908\). In the second use \(C_0(.38)<.008,\ C_1(.38)<.014\), giving losses less than \(.604\) and \(.927\).
