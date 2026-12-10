# 无四十五倍模数时至少有八个折叠组

设一族同余类覆盖全部整数，模数为两两不同且大于一的奇数，并且每个模数都不能被 \(45\) 整除。对 \(d>1\)、\((d,30)=1\)、\(P^+(d)\le10^7\)、\(j\ge1\)，将候选模数 \(3^jd,5^jd,3\cdot5^jd\) 视为一组。则至少有 **八组**含两个或以上实际模数。

[七组下界](no45-final-deep-case.md)与[七组的深层结构](no45-seven-group-saturated-deep.md)把恰七组的可能性缩到三个类型。首层素数、首层合数与深层组的个数分别为 \((4,0,3),(4,1,2),(5,0,2)\)。短枝含互不相交的模 \(9,27,81\) 类，故原始短枝质量至多为 \(1/3-1/9-1/27-1/81=14/81\)。避开全部纯三幂类的原始质量至少为 \(1/2\)。短枝的三进条件质量于是满足 \(1/3\le p\le28/81\)。

## 在同一第二层位置联合禁用深层标签

固定九个合法根匹配之一，再选一个最大有效权重的深层组。由七组的深层结构，其两个五进标签共用一个五进首位 \(y_*\)。纯模 \(25,75\) 类也使用 \(y_*\)，它们的五进第二位不同。最重深层组的两个标签避开这两位，其中带三标签与模 \(75\) 类使用同一条活三进枝。因此在 \(y_*\) 配给该枝时，必禁的第二位来自纯模 \(25,75\) 类。在 \(y_*\) 配给另一枝时，必禁纯模 \(25\) 类及最重深层组普通标签的指定第二位。后一枝与带三标签不相交。两种情形都还剩三个第二位，其它根位置有五个第二位可用。

在剔除纯三幂类后的三进域上构造嵌入。任何给定的五进前缀逆像仍为空或为一个三进前缀与该域的交。短枝由于模 \(9\) 类已去掉一个孩子，最多需要给两个活孩子指派像。长枝最多需要三个。分别记为 \(a=2,3\)。设一个匹配位置有 \(A\in\{3,5\}\) 个可用第二位，将该位置上暂删深层标签的有效权重降序记为 \(u_1,\ldots,u_m\)。深度 \(j\) 的一条标签在未加禁位的加性上界中用 \(u=w(d)/3^{j-1}\) 计权，其中 \(w(d)=d^{-1}\prod_{r\mid d}c_r\)。这里根匹配已固定，所以不计首位的命中概率。

对任意 \(0\le k\le\min(m,A-a)\)，可以把前 \(k\) 条标签指定的第二位都排除，再任意补足至 \(k\) 个禁位。相同次位的标签可以共用一个禁位。缺失或已经失效的标签允许占用虚拟位置，补足禁位仍有足够选择。然后在余下 \(A-k\) 个次位中对活三进孩子作均匀随机单射。对任一固定三进输入，较深一层的命中概率仍至多为 \(1/3\)。因此，这一位置在其三进枝条件下的全部深层补量至多为
\[
\min_{0\le k\le\min(m,A-a)}\frac{3}{A-k}\sum_{i>k}u_i.
\]
排序和最小值都可直接针对各标签的权重上界计算。给定 \(k\) 时，选择所计最重的 \(k\) 项即可实现相应估计。分处不同根位置的两个像可分别作此选择。首层标签的贡献只由固定根匹配决定，未受第二位选择影响。

## 首层素数的后缀扣减

沿用[后缀正矩比较](no45-seven-group-saturated-deep.md#直接上界低素数的后缀矩)。在素数 \(q\) 处，正尾和上界中还可扣除 \(h(x)/q\) 的下界，其中 \(h\) 是同一未加入额外标签的后缀比较函数。令 \(r_1\) 为下一个素数。原递推每步至少为 \(g_r+K_1\)，且均匀核的乘子至少为一。因此
\[
h(x)\ge g_{r_1}(x)+\sum_{r_1<r\le997}\mathbb E_1 g_r(xD_{r_1}).
\]
对 \(g_r(z)=c_r(z-t_r)_+/(r-1)\)，取 \(d_0=\lfloor t_r/x\rfloor+1\)，有
\[
\mathbb E_1(xD_{r_1}-t_r)_+
=r_1^{1-d_0}\left(x\bigl(d_0+1/(r_1-1)\bigr)-t_r\right).
\]
这是帽一几何分布的尾条件均值。权重程序以此精确计算扣减，再向上舍入。空点余量仍以 \(261175342/10^9\) 为下界。

## 根位置穷举

对各类型，普通标签在三个共同位置的重命名下取代表，带三标签在七个可用位置内枚举。最重深层组用同格的双标签表示，分别考查其所在短枝和长枝。首层素数采用直接并界及阶段扣减两套上界，首层合数保留加性上界。深层项换用联合禁位后的补量。在部分枚举中，未置标签的权重和若为 \(z\)，可给每个固定根匹配额外加 \((1-p)z\)。确立最重双标签所在位置后，复用已置标签优化出的禁位。长枝仍有至少三个可用次位，待放标签最多按原权重增加。短枝至少两个可用次位，待放标签最多按原权重的一倍半增加，而 \(3p/2\le1-p\)。最重双标签尚未置位时使用原有双标签加性上界。

深层公式在固定根位置独立于 \(p\)。采用由两端点确定的仿射费用，逐匹配将两种补量与空点余量比较。端点费用向上舍入到 \(10^{-8}\)，被减掉的节省量向下舍入。核验以整数交叉相乘求九个匹配对 \(p\) 的共同可行区间。六个分支均无可行区间，每个分支穷尽 \(715\) 个普通位置代表。去掉两条根匹配平均剪枝后复放同一逐位置条件，六个分支仍全部排除。

只在最重双标签落于短枝时多禁一位的早期程序，在三个类型各找到一个必要包络并返回一，三个首次发现的位置均在长枝。它保留了其它深层标签的原加性费用。联合禁位程序才排除全部类型。

[后缀扣减](tighten_no45_suffix_moments.py) · [端点表](prepare_no45_pruned_seven_roots.py) · [联合位置核验器](verify_no45_joint_seven_roots.cpp) · [精确回执](verification/no45-eight-folded-groups-kanako.log) · [仅逐匹配复算](verification/no45-joint-seven-no-average-kanako.log) · [早期程序](verify_no45_pruned_seven_roots.cpp) · [其原始回执](verification/no45-pruned-seven-roots-kanako.log)

```sh
python3 -B make_no45_suffix_moments.py > suffix_moments.txt
python3 -B tighten_no45_suffix_moments.py suffix_moments.txt > joint_suffix_moments.txt
python3 -B prepare_no45_pruned_seven_roots.py joint_suffix_moments.txt > joint_root.txt
g++ -O3 -std=c++20 -Wall -Wextra -Werror verify_no45_joint_seven_roots.cpp -o verify_no45_joint_seven_roots
./verify_no45_joint_seven_roots < joint_root.txt
```

第二份回放在主程序中只去掉两条根匹配平均剪枝。下列替换生成回执所记录的精确核验器。

```sh
sed -e '/const I64 sum_s =/d' -e '/if (!interval.require(mix(sum_s/d' \
    -e '/if (!interval.require(mix(13\*sum_s/d' verify_no45_joint_seven_roots.cpp \
    > verify_no45_joint_seven_roots_no_average.cpp
g++ -O3 -std=c++20 -Wall -Wextra -Werror verify_no45_joint_seven_roots_no_average.cpp \
    -o verify_no45_joint_seven_roots_no_average
./verify_no45_joint_seven_roots_no_average < joint_root.txt
```
