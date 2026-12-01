# One rational witness per ordinary root for the entire sampled pencil

For \(n\ge7\) let \(A=P_{n,4}\), \(B=P_{n-3,4}\), \(C=P_{n-6,4}\) and \(F_d=B-d(1-t)C\). The ordinary fourth-threshold theorem supplies \(C\prec B\prec A\). Write \(m=\deg A\) and give each row its positive leading coefficient. Fix a strength \(D>0\) with \(F_D(0)>0\).

Here is a finite certificate using exactly \(m\) rational numbers. Choose \(q_1<\cdots<q_m<0\) and for \(i=1,\ldots,m\) verify, with \(s_i=(-1)^{m-i}\),
\[
                -s_i A(q_i)>0,\qquad s_i B(q_i)>0,\qquad
                         s_i F_D(q_i)>0.                               \tag{1}
\]
Then, simultaneously for \(0<d\le D\), every root \(z\) of \(F_d\) is simple and negative and \(A(z)C(z)<0\). Conversely if the stronger strict sign holds at all roots for \(0<d\le D\), such dyadic \(q_i\) exist. Thus for \(D=1\) this gives a single-ordinary-row certificate of the stronger genuine threshold-four, \(p=7\) inequality at every rank. It never requires a list of approximate moving roots. The exact data are the dyadic witnesses and the integer recurrence, so a separate replay can discard all predictions.

## The signs on the left of the ordinary roots

Let \(a_1<\cdots<a_m<0\) be the zeros of \(A\). The first test in (1), their exact count, and \(A(0)>0\) force a zero in each of \((q_i,q_{i+1})\) and \((q_m,0)\); all are thereby exhausted. Thus \(a_{i-1}<q_i<a_i\) with the leftmost predecessor understood as \(-\infty\). Directed interlacing gives \(B(a_i)A'(a_i)>0\). There is at most one \(B\)-zero between \(q_i\) and \(a_i\), including the leftmost case. Since their \(B\)-values have the same nonzero sign by (1), there are none.

On every interval with \(B\ne0\),
\[
               L(t)=\frac{(1-t)C(t)}{B(t)}
\]
is strictly decreasing. In fact \(H=B/[(1-t)C]\) has negative residues at the \(C\)-roots and at \(1\), and constant polynomial part, implying \(H'>0\). Its inverse \(1/H\) has negative derivative where it is nonzero; across the simple \(C\)-roots this extends continuously and strictly. It follows that \(L(a_i)< L(q_i)<1/D\); the last inequality is the last two tests in (1). Consequently no \(F_d\), \(0<d\le D\), can vanish at an \(A\)-zero. The \(H=d\) branches are simple and strictly increasing. By \(F_D(0)>0\) all remain negative. Ordinary interlacing gives \(AC<0\) at each \(B\)-zero, and the only possible extra branch starts at \(-\infty\) when \(\deg B=\deg C\). In this case \(\deg A=\deg B+1\), so \(AC<0\) by its leading coefficient sufficiently far left. The sign persists by continuity and the absence of a crossing of \(A\) or \(C\). The converse follows by the same branch description: \(L(a_i)\ge1/D\) would furnish a common root at \(d=1/L(a_i)\), so points just left of every \(a_i\) satisfy (1). Density of the dyadics completes the equivalence. For \(D=1\), \(F_1(0)>0\) follows already by putting the distinguished label into a block of size three, which gives \(B(0)\ge\binom{n-4}{2}C(0)>C(0)\).

## Replay and a purely integral alternative

[The verifier](check_turan_separators.py) propagates seven ordinary rows by the integer recurrence, obtains candidate left separators from [the ordinary sign-bracket generator](../../../snapshot/research/partitions/bracket_interlacing.py), and rechecks all three strict signs using outward-rounded Arb on the exact binary dyadics. In replay mode only the ordered hexadecimal dyadics are read. Each of the three signs also has a direct integer interpretation: for \(q=-p/2^b\) evaluate \(2^{b\deg P}P(-p/2^b)\) by homogeneous Horner recursion. The exact degree, positivity at zero, and (1) are the entire finite obligation.

The first Kanako run generated and independently replayed the \(32\,637\) left separators in rows 7 through 512, at \(D=1\). A resumed generation accepts the last eight rows of an earlier gzip file as prediction inputs. Each new row undergoes all three strict sign tests. The checkpoint directory receives complete compressed row segments by atomic rename; a segment is independently replayable from its endpoints without trusting its prediction seeds. Strength-ten replay subsequently covered \(501\,994\) separators in rows 10 through 2005. The [all-row transfer theorem](all-rows.md) joins the two finite runs, the exact small rows and the analytic range \(n\ge2006\).

A coefficient version requires no numerical root finder. The monic-normalized resultant in a new variable \(s\) is
\[
 \frac{\operatorname{Res}_t(A,B+sF_D)}{\operatorname{Res}_t(A,B)}
     =\prod_{i=1}^m (1+s[1-DL(a_i)]) .                                \tag{2}
\]
Here the resultant ratio means the product of values on the roots of the *monic* \(A\), equivalently the determinant of multiplication in \(\mathbb Q[t]/(A)\); this avoids a possible degree-drop convention or extraneous leading coefficient. It equals one at \(s=0\). All slopes are real. Thus strict positivity of every coefficient through degree \(m\) is equivalent to \(1-D L(a_i)>0\) for all \(i\): a nonpositive slope would lower the degree or give a positive root, impossible for a degree-\(m\) polynomial with positive coefficients. The two tests express a signed-root condition as either \(m\) rational left witnesses or coefficient positivity of one exact determinant. Neither identity alone supplies a uniform upper bound on the first failing row.
