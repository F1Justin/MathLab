# Equality in the nonfield product-level bound

Let \(K\subseteq F\) be finite fields, \(k=|K|\), and let \(S\le F\) have dimension \(m\ge4\) over \(K\). Assume that \(S\) is no scalar multiple of a subfield. In the [product-level Cayley graph](two-dimensional-product-levels.md), distinct vertices are adjacent when their difference \((x,y)\) satisfies \(xy=0\) or \(xy\notin S\). Then

\[
\alpha(G_S)=k^{2m-2}
\quad\Longleftrightarrow\quad
cE\subseteq S\text{ for some }c\in F^\times,\quad
[E:K]=m-1,\quad [F:E]\text{ even}.
\tag{1}
\]

Here \(E\) is a subfield of \(F\) containing \(K\). When (1) holds, the line \(cE\) is unique. Write \(E_2\subseteq F\) for the quadratic extension of \(E\). Every maximum independent set is a translate of
\[
\{(a t,b t^{|E|}):t\in E_2\},\qquad a,b\in F^\times,\quad abE=cE.
\tag{2}
\]
In the equality case the chromatic number is \(|F|^2/k^{2m-2}\). Outside the cases in (1) the independence number is at most \(k^{2m-3}\). The dimension condition in (1) is sharp. For \(m=3\) the displayed exponent can be attained without a scaled quadratic subfield in \(S\).

## Product spans at equality

Use the [independent-subspace formula](product-level-colouring.md#加法水平集的精确染色公式) and [sharp upper bound](product-level-gap.md). If equality holds, take an independent \(K\)-space \(U\) of dimension \(2m-2\). Scaling both coordinates by a nonzero vector of \(U\), along with the corresponding product scaling of \(S\), makes \((1,1)\in U\). Set
\[
A=\{x+y:(x,y)\in U\},\qquad T=\{t:(t,-t)\in U\}.
\]
From the sum and kernel bounds in the sharp upper bound proof, \(A\subseteq S\), \(\dim T\le m\) and \(\dim A+\dim T=2m-2\). We use \(H(V)=\{z:zV\subseteq V\}\) for a nonzero space \(V\). Its degree over \(K\) divides \(\dim_K V\), since \(V\) is a vector space over \(H(V)\).

In this equality regime, \(\dim_K H(S)<m-2\). For \(m\ge5\), a divisor of \(m\) of size at least \(m-2\) is \(m\), which would make \(S\) a scaled subfield. For \(m=4\), the additional possibility \([H(S):K]=2\) makes \(S\) two-dimensional over \(H(S)\). Its independence number is then \(k^4\) by the [two-dimensional classification over that base field](two-dimensional-product-levels.md), contradicting equality at \(k^6\).

If two spaces \(P,Q\) both have dimension \(m-1\) and \(V=\langle PQ\rangle_K\subseteq S\), then \(V\) and both factors are scalar multiples of the same degree-\((m-1)\) subfield. Indeed \(m-1\le\dim_K V\le m\). The linear Kneser inequality gives \(\dim_K H(V)\ge2m-2-\dim_K V\ge m-2\). Hence \(V=S\) is impossible. In dimension \(m-1\) the stabilizer must have degree \(m-1\), so \(V\) is a line over that subfield. Fixing either factor at a nonzero element shows that a scalar multiple of the other factor equals \(V\). Finite fields meet the separability hypothesis of linear Kneser. [Hou, Leung and Xiang, Theorem 2.4](https://doi.org/10.1006/jnth.2002.2793)

## Odd characteristic

Here \(TT\subseteq S\) by polarization. Set \(D=\{v:vT\subseteq S\}\). Then \(T\subseteq D\subseteq t_0^{-1}S\) for every \(t_0\in T^\times\), and \(x-y\in D\) for every \((x,y)\in U\) by polarization with \((t,-t)\). If \(\dim T=m\), then \(S=t_0T\) and \(T/t_0\subseteq H(S)\), contradicting the stabilizer bound.

If \(\dim T=m-2\), then \(A=S\). Equality \(D=t_0^{-1}S\) would give \(T/t_0\subseteq H(S)\), so \(\dim(D/T)\le1\). As \(x+y=s\) ranges over \(S\), the class of \(x-y\) in \(D/T\) depends \(K\)-linearly on \(s\). Write it as \(\ell(s)v+T\) with \(\ell:S\to K\) linear and \(v\in D\), using \(\ell=0\) for a zero quotient. The relation \((x+y)^2-(x-y)^2=4xy\in S\) gives
\[
s^2-\ell(s)^2v^2\in S.
\]
The cross terms with \(T\) lie in \(S\). Polarization now puts \(\ker\ell\) in \(H(S)\), again a contradiction since \(\dim_K\ker\ell\ge m-1\).

Thus both \(T\) and \(A\) have dimension \(m-1\). Apply the product-span argument to \(T,T\). It yields \(T=t_0E\) and \(t_0^2E\subseteq S\), with \([E:K]=m-1\). If \(v\in D\setminus T\), then \(vT\) is a second \(E\)-line in \(S\), disjoint from \(t_0^2E\) away from zero. Their dimensions sum to more than \(m\). Hence \(D=T\). In sum and difference coordinates, \(U\) is therefore all of \(A\times T\), by dimension. In particular the original coordinate projections being injective imply \(A\cap T=0\), and \((a/2,a/2)\in U\) for every \(a\in A\). Thus \(AA\subseteq S\) by polarization.

The product-span argument for \(A,A\) uses the same subfield \(E\), since finite fields have at most one subfield of each degree. The sum \(2\) arising from \((1,1)\) belongs to \(A\), so \(A=E\). The two \(E\)-lines \(E,t_0^2E\) in \(S\) coincide by dimension. Consequently \(t_0^2\in E\), and \(t_0\notin E\) by \(A\cap T=0\). The element \(t_0\) has degree two over \(E\) and conjugate \(-t_0\). Taking all sums in \(E\) and all differences in \(t_0E\) gives exactly \(U=\{(x,x^{|E|}):x\in E_2\}\).

## Characteristic two

Now \(1\in T\), \(T^2=\{t^2:t\in T\}\subseteq S\), and \(AT\subseteq S\) by polarization. If \(A=S\), then \(T\subseteq H(S)\), contrary to the stabilizer bound. If \(\dim T=m\), take \(a_0\in A^\times\). Then \(S=a_0T\) and \(A/a_0\subseteq H(T)=H(S)\), also a contradiction. Thus both dimensions are \(m-1\).

Use the product-span argument on \(A,T\). Since \(1\in T\), the span of \(AT\) contains \(A\), and their dimensions coincide. Therefore \(A\) is one \(E\)-line and \(T\subseteq H(A)=E\). Dimensions give \(T=E\), whence \(S\supseteq T^2=E\). Again dimensional uniqueness of the \(E\)-line gives \(A=E\).

Choose a \(K\)-linear lift \(f:E\to F\) so that the pairs in \(U\) are \((f(a)+t,f(a)+a+t)\), with \(t,a\in E\). Write \(S=E+Kz\) and \(w=f(1)\). The polar expression between the lifts at \(a,1\) gives \(f(a)+aw\in S\). In \(F/E\) we can consequently write \(\overline{f(a)}=a\bar w+\ell(a)\bar z\) with \(\ell:E\to K\) linear. Polarizing arbitrary lifts gives
\[
a\ell(b)+b\ell(a)\in K\qquad(a,b\in E).
\]
If \(\ell\ne0\), taking \(b\) with \(\ell(b)\ne0\) puts \(\ker\ell\) inside \(K\). Its dimension is \(m-2\ge2\), so \(\ell=0\). We may now take \(f(a)=aw\). The product condition gives \(a^2(w^2+w)\in S\) for every \(a\in E\). In \(F/E\) these values span either zero or an \(E\)-line, and \(S/E\) has dimension one over \(K\). Hence \(w^2+w\in E\). Also \(w\notin E\), since otherwise the pair at \(a=1,t=w\) has first coordinate zero. The two conjugates are \(w,w+1\), and \(U\) is again the quadratic conjugation graph over \(E\).

## Maximum sets and the three-dimensional exception

Undoing normalization gives (2) for spaces. Conversely any (2) is an independent subspace, since its product is \(ab\) times a norm from \(E_2\) to \(E\). The image of the norm is all of \(E\), with zero included. This proves (1) and identifies the common product line of every maximum independent subspace. Denote that unique line by \(L\).

Let \(C\) be any maximum independent set, translated to contain zero, and put \(W=\langle C\rangle_K\). Polarization of pairs in \(C\) gives \(xy\in S\) on \(W\). Let \(X,Y\subseteq W\) be its intersections with the two axes. The complement argument in the independent-subspace formula constructs a maximum independent subspace of dimension \(\dim W-\max(\dim X,\dim Y)=2m-2\). Every \(v\in W\) with both coordinates nonzero can be included in such a space. For \(v\notin X+Y\), choose the complement of \(X+Y\) to contain \(v\). For \(v\in X+Y\), both axis components are nonzero, so choose the injective pairing between the two axes to match those components. It follows that the product of every vector of \(W\) belongs to \(L\), including the zero products on the axes.

If \(W\) contains \((a,0)\) with \(a\ne0\), polarization with a maximum independent subspace in \(W\) puts \(a\) times its second projection into \(L\), contradicting the dimensions \(2m-2>m-1\). The other axis is excluded by the same argument with coordinates exchanged. Therefore \(W\) is itself independent, and its size forces \(C=W\). This proves the assertion for all maximum sets.

For the exception at \(m=3\), take \([F:K]=6\), let \([E:K]=2\), choose a degree-six \(z\) over \(K\), and put \(V=K+Kz\), \(S=K+Kz+Kz^2\). Choose \(w\in E\setminus K\) and write \(w'=w^{|K|}\). The pairs \((a+bw,a+bw')\), \(a,b\in V\), form a four-dimensional space with injective projections, by the independence of \(1,z\) over \(E\). Their product lies in \(S\) by the trace and norm formulas for \(w\). The space \(S\) contains \(1,z\), hence is no scaled subfield. Nor can it contain an \(E\)-line. Two nonzero elements of \(S\) with ratio in \(E\setminus K\) would give a nontrivial relation of degree at most two in \(z\) over \(E\), but \([E(z):E]=3\). The sharp upper bound gives equality at \(k^4\).
