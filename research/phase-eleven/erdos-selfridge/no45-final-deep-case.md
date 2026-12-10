# 无四十五倍模数时至少有七个折叠组

设奇数互异覆盖没有四十五倍模数。对 \(d>1\)、\((d,30)=1\)、\(P^+(d)\le10^7\)、\(j\ge1\)，把候选模数 \(3^jd,5^jd,3\cdot5^jd\) 看作一组。则至少有 **七组**各有两个或以上的候选模数实际出现。

[六组下界](no45-six-folded-groups.md)与[六组剩余结构](no45-six-group-shallow-deep-frontier.md)把待排除情形压到五个首层素数组和一个较深组。较深组的两个暂删标签只可能在同一活三进分支与五进首位组成的位置生效。以下加强[首层标签扭曲增加界](no45-six-group-fifteen-long-branch.md#将首层素数余因子标签计入自身的扭曲阶段)中使用的 \(B_h(2)\)。

对首层余因子素数 \(q\)，令 \(h\) 是 \(q\) 之后未加入额外标签的标量上界函数。设 \(D_3\) 取帽 \(2\)，令 \(7\le r\le q\) 的独立乘子 \(D_r\) 取帽 \(1\)，记 \(X=D_3\prod_{7\le r\le q}D_r\)。所有未加入额外标签的递推算子对非减函数逐点至少为 \(g_r+K_1\)。这是因为该算子的第一分支是 \(g_r+K_{\kappa(a)}\)，其中 \(\kappa(a)\ge1\)。因而在原联合损失上界内，除 \(\mathbb E h(X)\) 外，至少还包括每个 \(7\le r\le q\) 在相应前置均匀乘子下的 \(g_r\) 损失。所有乘子至少为一，可以在这些项中改用未乘前置素数的 \(D_3\)。写 \(t_r=(r-1)(1-1/c_r)\)，则
\[
 \mathbb E h(X)\le \frac{738582927}{10^9}
   -\sum_{7\le r\le q}\frac{c_r}{r-1}3^{1-t_r}.
\]
因为本表的 \(t_r\) 为正整数，\(\mathbb E(D_3-t_r)_+=\sum_{k>t_r}2/3^{k-1}=3^{1-t_r}\)。最先扣除的两项分别为 \(1/12\) 和 \(1/63\)。

令 \(P_0=\prod_{7\le r\le q}(1-1/r)\)。乘子积 \(Y=\prod_{7\le r\le q}D_r\) 取值为一、二、三的概率依次是 \(P_0,P_0\sum_r1/r,P_0\sum_r1/r^2\)。后二式来自只能有一个因子分别取二或三。由此
\[
 \Pr(X\ge4)=1-P_0\left(\frac{25}{27}+\frac13\sum_{7\le r\le q}(r^{-1}+r^{-2})\right).
\]
对 \(d\ge3\)，事件 \(D_3\ge d,\ Y\ge2\) 给出 \(\Pr(X\ge2d)\ge(2/3^{d-1})(1-P_0)\)。与 \(\Pr_1(D_q\ge d)=q^{1-d}\) 比较，两段尾比率的上界分别为 \(1/(q\Pr(X\ge4))\) 和 \((3/q)^2/(2(1-P_0))\)。取其较大值乘以上述 \(\mathbb E h(X)\) 的上界，可界定 \(\mathbb E_1[h(2D_q)\mathbf1_{D_q\ge2}]\)，进而上界 \(B_h(2)\)。

[加强权重程序](prepare_no45_final_deep_case.py)按这一加强界生成唯一残余模板。它以首层素数权重的前五项包络首层五组，深层权重用 \(w(7)/3=1/14\) 作上界。各首层素数的成本函数用排序之后的所有可能素数逐端点比较。深层组的通用联合禁位仍适用。这些上界与先前的根匹配核验器使用同一表格式。对所有位置方案，九个根匹配所要求的 \(p\in[1/3,10/27]\) 共同可行区间均为空。核验同时复算深层单普通标签和同位双标签，分别有 715 和 187 个普通位置代表。最后一个模板被排除。[Kanako 原始回执](verification/no45-final-deep-case-kanako.log)

```sh
python3 -B prepare_no45_final_deep_case.py > final_root_data.txt
g++ -O3 -std=c++20 -Wall -Wextra verify_no45_absorbed_roots.cpp -o verify_no45_absorbed_roots
./verify_no45_absorbed_roots < final_root_data.txt
```
