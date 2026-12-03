# The exact least hook activity that defeats the ordinary critical interlacer

Consider the [one-third small-activity theorem](one-third-cell-activity.md). No universal sufficient activity constant **strictly larger than one** can hold for its specified interlacer. A single full-height column and a single height-one column already furnish witnesses with total cell activity arbitrarily close to one. All the resulting hook polynomials have simple negative zeros by the independent full-hook theorem.

More precisely, let \(n\ge9\), \(u_n=1-r_n^2\) for the largest critical point of \(A_n\), \(L=n-1\), \(q=n(n+1)/(n+4)\), and \(a=3n/(n+4)-Lu_n\). When \(a\le0\), all nonnegative hook weights pass the interlacing test. When \(a>0\), the infimum of the total cell activity among all hooks failing strict interlacing is
\[
       1+\frac{L u_n}{a+u_n}.
\]
It is approached by finite weights and is not attained. Since \(n^2u_n\to j_{2,1}^2\), with \(j_{2,1}\) the first positive zero of \(J_2\), the infimum equals \(1+j_{2,1}^2/(3n)+o(1/n)\).

In fact, if the tall weight is \(w\) and the sum of all height-one column weights is \(c\), the [sharp hook criterion](../../priority-frontier/schubert/hook_extrema.md) gives failure exactly when \(1+qw+c(u_n-aw)\le0\). Thus \(a>0,\ w>u_n/a\) are necessary and the least failing \(c\) at this \(w\) is \((1+qw)/(aw-u_n)\). The minimum short-cell activity with total weight \(c\) is \(c/(1+c)\), attained with a single short column, since \(t/(1+t)\) is subadditive on nonnegative inputs. The resulting total cell activity at first failure is
\[
     f(w)=\frac{Lw}{1+w}+\frac{1+qw}{1-u_n+(q+a)w},\qquad
     f'(w)=\frac{L}{(1+w)^2}
          -\frac{a+q u_n}{(1-u_n+(q+a)w)^2}.
\]
For \(n\ge9\), \(a>0\) gives \(u_n<3n/[(n+4)(n-1)]<9/25\), while \(a+q u_n=3n/(n+4)+(q-L)u_n<3\) and \(q+a>1\). Since \(L(1-u_n)^2>8(16/25)^2>3\), \(f'(w)>0\). Taking \(w\downarrow u_n/a\) proves the infimum formula. Its large-rank expansion follows from the stated critical-point limit. In particular for every fixed activity cap above one there are physical hooks below the cap whose Jacobi critical points fail as an interlacer.
