# Label cancellation as Newton curvature of one activity polynomial

Let $r\ge2$, $n\ge e\ge2r$, and mark every block of size greater than $r$ and every $r$-block made entirely of eligible labels. Let $M_{n,e}(t)$ be the resulting row and write $P_n=P_{n,r+1}$ for the ordinary row. Define
\[
 J_e(x)=\sum_{k=0}^{\lfloor e/r\rfloor} c_{e,k}x^k,\qquad
 c_{e,k}=\frac{e!}{(e-rk)!(r!)^k k!},\qquad
 X(y;t)=\sum_k c_{e,k}P_{n-rk}(t)y^k .
\]
For a fixed ordinary mark $t$, $X$ is a polynomial in the activity of an additional eligible block. Marking sets of disjoint eligible blocks gives $M_{n,e}(t)=X(t-1;t)$. Every derivative of $X$ has an actual row interpretation:
\[
 \partial_y^h X(y;t)=\frac{e!}{(e-rh)!(r!)^h}
   \sum_k c_{e-rh,k}P_{n-rh-rk}(t)y^k.                         \tag{1}
\]
Select and order the $h$ distinguished blocks, then select $k$ more from the remaining labels.

In particular, put $U=M_{n,e}$, $L=M_{n-r,e-r}$, $D=M_{n-2r,e-2r}$,
$a=\binom{e-1}{r-1}$ and $b=\binom{e-r-1}{r-1}$. The exact cancellation curvature satisfies
\[
 (e-r)X_y^2-eXX_{yy}=
 \frac{e(e-r)}r\binom er\, [\,a L^2-bUD\,]\qquad (y=t-1).       \tag{2}
\]
Indeed $X_y=\binom er L$, $X_{yy}=\binom er\binom{e-r}r D$. Wherever $X\ne0$, the sign required by the sampled Turán criterion is exactly strict local concavity of $|X(y;t)|^{r/e}$ at $y=t-1$. The identity holds at every real mark, in particular at the required zeros of the updated lower row. Where $X=0,X_y\ne0$ the curvature on the left of (2) is positive directly.

Homogenize with $G(u,y)=u^e X(y/u^r;t)$, understood as a polynomial. Then $G_u(1,t-1)/e=M_{n,e-1}(t)$ and $G_{uy}(1,t-1)/[(e-r)\binom er]=M_{n-r,e-r-1}(t)$. Thus the actual sampling condition is a vanishing mixed derivative at a prescribed point of a single polynomial. The first equality follows from $c_{e,k}(e-rk)/e=c_{e-1,k}$, and the second also uses (1).

## Exact linear factors and a real-rootedness obstruction

For every $e\ge r$, $J_e$ has only simple negative roots. In each window of at most $r$ positions the later row strictly interlaces the earlier one, with the larger rightmost root. Indeed $J_e=J_{e-1}+\binom{e-1}{r-1}xJ_{e-r}$ by distinguishing the last eligible label. Summing these increments from $m+1$ through $m+h$, $1\le h\le r$, gives at a negative root $z$ of $J_m$ the sign $J_{m+h}(z)/J_m'(z)<0$. All terms divided by $zJ_m'(z)$ are positive by induction except the possible $J_m(z)=0$ term; the first term is strict. Degrees differ by zero or one, and the endpoint and leading coefficients are positive. Constant early rows initialize this argument. Consequently there are $\lambda_i>0$ such that
\[
 M_{n,e}(t)=\prod_{i=1}^{\lfloor e/r\rfloor}
       (I+\lambda_i(t-1)S^r)P_n(t),\qquad S^r P_n=P_{n-r}.
\]
This factorization is exact on the actual rows for $n\ge e$. Also $J'_e=\binom er J_{e-r}$, so its normalized derivative is the positive average of the products with one factor removed, with weights $\lambda_i/\binom er$.

If all zeros of $X(\cdot;t)$ are real then $(e-r)X_y^2-eXX_{yy}\ge0$ on the real line. Indeed a degree $h\le e/r$ real-rooted polynomial satisfies $XX_{yy}\le(1-1/h)X_y^2$ by Cauchy–Schwarz on the reciprocals of the root distances, with continuation at each root. This sufficient condition fails inside the physically relevant negative-mark region. At $r=3$, $n=e=9$, $t=-100$ the activity polynomial is
\[
 X(y)=3616444-296856y+4200y^2+280y^3 .
\]
Its cubic discriminant is strictly negative. Nevertheless $2X_y^2-3XX_{yy}>0$ for every $y\le0$. For $X=a_3y^3+a_2y^2+a_1y+a_0$ half this Newton difference has coefficients $a_1^2-3a_0a_2,\ a_1a_2-9a_0a_3,\ a_2^2-3a_1a_3$, respectively positive, negative, positive here. This genuine row therefore separates full activity real-rootedness from the precise one-sided curvature needed for cancellation. [Sturm checker for actual rows](check_label_activity.py)

The remaining goal is to propagate the weaker curvature at the zeros of $G_{uy}$, or on a larger explicit interval containing those zeros, as the eligible set changes.
