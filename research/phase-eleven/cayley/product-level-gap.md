# A sharp gap below the product-level independence maximum

Let \(K\subseteq F\) be finite fields, \(k=|K|\), \(q=|F|\), and let \(S\le F\) be a \(K\)-linear space of dimension \(m\ge2\). In the [product-level Cayley graph](two-dimensional-product-levels.md), differences \((x,y)\ne(0,0)\) are edges when \(xy=0\) or \(xy\notin S\).

If \(S\) is no scalar multiple of a subfield, then
\[
             \alpha(G_S)\le k^{2m-2},
             \qquad
             \chi(G_S)\ge q^2/k^{2m-2}.                    \tag{1}
\]
The exponent \(2m-2\) is attained over every finite base field and for every \(m\ge2\). For arbitrary such \(S\), including scaled subfields, the independence number never equals \(k^{2m-1}\).

## The two projection dimensions

Use the [independent-subspace formula](product-level-colouring.md#加法水平集的精确染色公式) over \(K\). Thus \(\alpha(G_S)=k^{r(S)}\) and \(\chi(G_S)=q^2/k^{r(S)}\), where \(r(S)\) is the largest dimension of a \(K\)-space \(U\le F^2\) with injective coordinate projections and \(xy\in S\) on \(U\). The [two-dimensional classification](two-dimensional-product-levels.md) supplies (1) for \(m=2\), so assume \(m\ge3\).

Suppose \(\dim_K U\ge2m-1\). Scale the two coordinates by a nonzero vector of \(U\) so that \((1,1)\in U\), also scaling \(S\) by the inverse product. In particular \(1\in S\). Polarizing with \((1,1)\) gives
\[
 A:=\{x+y:(x,y)\in U\}\subseteq S.
\]
The kernel of this sum projection is described by \(T=\{t:(t,-t)\in U\}\). One has \(\dim U=\dim A+\dim T\). In odd characteristic, polarizing inside the kernel gives \(TT\subseteq S\), hence \(\dim T\le m\). In characteristic two, \(T^2\subseteq S\) gives the same bound by bijectivity of the square map. Since also \(\dim A\le m\), either \(\dim T=m\) or \(\dim A=m\) and \(\dim T=m-1\).

For any nonzero \(K\)-space \(W\le F\), define
\[
 E(W)=\{a\in F:aW\subseteq W\}.
\]
This is a subfield containing \(K\): multiplication by a nonzero \(a\in E(W)\) preserves dimension and hence maps \(W\) onto \(W\), so \(a^{-1}\in E(W)\). The degree \([E(W):K]\) divides \(\dim_K W\). When \(\dim_K W=m\ge3\), a stabilizer of dimension at least \(m-1\) consequently has dimension \(m\), and \(W\) is a one-dimensional space over that subfield.

**Odd characteristic.** If \(\dim T=m\), choose \(t_0\in T^\times\). Then \(S=t_0T\) by \(TT\subseteq S\), so \(T/t_0\subseteq E(S)\). This makes \(S\) a scalar multiple of a subfield.

Otherwise \(\dim T=m-1\) and \(A=S\). Consider \(D=\{v\in F:Tv\subseteq S\}\). It contains \(T\) and is contained in \(t_0^{-1}S\) for any \(t_0\in T^\times\). If \(\dim D=m\), equality \(D=t_0^{-1}S\) again implies \(T/t_0\subseteq E(S)\). Its dimension \(m-1\) suffices to force \(S\) to be a scaled subfield. In the remaining case \(D=T\). Polarizing any \((x,y)\in U\) with the kernel yields \(x-y\in D=T\), so \((x-y)^2\in S\). Then
\[
 (x+y)^2=4xy+(x-y)^2\in S.
\]
Since \(A=S\), this makes \(S\) closed under squares. As \(2\) is invertible, polarization makes it closed under multiplication. It contains \(1\), and any nonzero element acts on it injectively, so \(S\) is a subfield.

**Characteristic two.** Polarization with \((t,t)\in U\) gives \(AT\subseteq S\). If \(A=S\), this puts \(T\subseteq E(S)\), and \(\dim T\ge m-1\) forces \(S\) to be a scaled subfield. In the other case \(\dim T=m\) and \(\dim A\ge m-1\). For any \(a_0\in A^\times\), \(S=a_0 T\), so \(A/a_0\subseteq E(T)\). Then \(T\) is a scalar multiple of a subfield and so is \(S\).

Both cases show that \(\dim U\ge2m-1\) forces a scaled subfield, proving (1). A scaled subfield of dimension \(m\) has independence number \(k^m\) or \(k^{2m}\) by the [subfield computation](product-level-colouring.md#子域乘积水平集), so \(k^{2m-1}\) is absent for \(m\ge2\).

## Equality for nonfield levels

Let \(m\ge3\), take a subfield \(E\) with \([E:K]=m-1\), and choose \(F/E\) of even degree. For \(z\in F\setminus E\) put \(S=E+Kz\). This is no scaled subfield: since \(1\in S\), a scaled subfield representation would make \(S\) a field, and then \(m-1\) would divide \(m\).

Let \(E_2\subseteq F\) be the quadratic extension of \(E\). The space
\[
 U=\{(t,t^{|E|}):t\in E_2\}
\]
has dimension \(2m-2\) over \(K\), its projections are injective, and its coordinate product is the norm \(N_{E_2/E}(t)\in E\subseteq S\). Thus \(\alpha(G_S)=k^{2m-2}\) and \(\chi(G_S)=q^2/k^{2m-2}\). For \(m=2\), take \(F/K\) of degree at least three and choose \(S=K+Kz\) where \(z\) has degree at least three. The two-dimensional classification gives equality there.
