# 一条单位边和一个长度二终端的锐利分母界

设 \(w,z\in M_b\)、\(x\in O[1/7]\)，且 \(|x-w|=1\)、\(|x-z|=2\)。若长度二步 \(x-z\) 属于 \(2\delta^j U\)，则 \(x\in M_{b+6}\)。若它属于 \(\eta^2\delta^j U\) 或 \(\bar\eta^2\delta^j U\)，则 \(x\in M_{b+3}\)。这里 \(U=\langle\xi\rangle\)、\(\eta=\zeta+\zeta^2+\zeta^4\)，两种分母界对每个整数 \(b\ge0\) 都可取到。[长度二方向](length-two-directions.md) · [坐标复验](verify-mixed-distance-layer.py)

## 七进估值

记 \(q,\bar q\) 为 \(7\) 上方的两个素理想，估值以 \(1-\zeta\) 为一步，故 \(v_q(7)=6\)。对任一个 \(q\)，在六次单位根中恰有一个 \(\lambda\equiv2\bmod q\)。它是三次本原单位根，且

\[
(\lambda-2)(\bar\lambda-2)=7,\qquad
v_q(\lambda-2)=6.
\]

后式用到 \(\bar\lambda\equiv4\bmod q\)。另一方面，\(\eta+\bar\eta=-1\)、\(\eta\bar\eta=2\)，故 \((\eta-\bar\eta)^2=-7\)。由

\[
\eta^2-2=\frac{-7-(\eta-\bar\eta)}2
\]

得 \(v_q(\eta^2-2)=3\)，对共轭平方同样成立。三个长度二乘子 \(a\in\{2,\eta^2,\bar\eta^2\}\) 在 \(q\) 的剩余域中都为 \(2\)。

把 \(u\in U\) 唯一写成六次单位根与七次单位根的乘积。若 \(u\not\equiv2\bmod q\)，则 \(v_q(u-a)=0\)。否则 \(u=\lambda\zeta^r\)。当 \(r\ne0\bmod7\) 时，\(\lambda(\zeta^r-1)\) 有估值一，而 \(\lambda-a\) 的估值为六或三，故 \(v_q(u-a)=1\)。当 \(r=0\) 时估值分别达到六或三。这给出 \(v_q(u-av)\le c(a)\) 对任意 \(u,v\in U\) 的精确上界，其中 \(c(2)=6\)，其余两个 \(c(a)=3\)。[素理想与单位方向](../../phase-three/heptagon.md)

写 \(x-w=s=\delta^k u\)、\(x-z=t=a\delta^\ell v\)。若 \(|k|\le b\)，则 \(w+s\in M_b\)。若 \(|k|>b\)，在 \(s\) 估值为 \(-|k|\) 的素理想 \(q\) 上，因 \(s-t=z-w\in M_b\)，两步必须有相同的负估值。乘子 \(a\) 在该处为单位，故 \(\ell=k\)。比较差得到

\[
-b\le v_q(z-w)=-|k|+v_q(u-av)\le -|k|+c(a).
\]

因此 \(x\in M_{b+c(a)}\)。取令 \(v_q(\delta^k)=-|k|\) 的符号及 \(|k|=b+c(a)\)，令 \(w=0\)、\(x=\delta^k\lambda\)、\(z=\delta^k(\lambda-a)\)。在 \(q\) 上 \(z\) 的估值恰为 \(-b\)，在其它素理想处满足 \(M_b\) 的整性条件。两个指定距离分别为一和二，且 \(x\notin M_{b+c(a)-1}\)。

## 两点扩张中的终端范围

取 1693 点拼接 \(H\subset M_2\)。若在某个 \(H\cup\{x,y\}\) 的图中，有一对相距二的点在所有五染中只能同色或只能异色，则新增的 \(x,y\) 都在 \(M_9\) 内。若两个端点均为旧点，两处新增点都已须在 \(M_3\) 内。

- 新增点若在 \(M_3\) 外且不作端点，则在 \(H\) 中至多一个单位邻点，总度至多二。删去它之后，剩下的单位图有长度二端点的两种关系。两份真染都能补回该点。
- 若仅 \(x\) 作新增端点，则另一点 \(y\in M_3\)。若 \(x\) 没有单位邻点，可自由着色。否则它有一个在 \(H\cup\{y\}\subset M_3\) 内的单位邻点，而另一终端也在 \(M_3\)，故 \(x\in M_9\)。若这个单位邻点是 \(H\) 的点，可缩到 \(M_8\)。
- 若 \(x,y\) 都作端点，它们相距二，互无单位边。若都在 \(M_3\) 外，则每点在每份 \(H\) 五染下都有至少四个允许色，两种关系都可扩张。否则设 \(y\in M_3\)。若 \(x\) 没有旧单位邻点，它仍可自由着色。若有，从 \(x\) 的一个旧单位邻点及终端 \(y\) 得 \(x\in M_9\)。

这里用到单点扩张的两种终端关系均已验证，以及局部化模内任意两点扩张的五染已知。[单点终端定理](one-point-terminal-closure.md) · [两点扩张定理](two-point-extension-closure.md)

~~~sh
python3 verify-mixed-distance-layer.py
~~~
