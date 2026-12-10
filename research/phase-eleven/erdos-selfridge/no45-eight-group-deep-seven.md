# 缺有效模 243 时迫使深组 \((7,2)\)

设一族同余类覆盖全部整数，模数为两两不同且大于一的奇数，每个模数都不能被 \(45\) 整除，并且[三标签折叠](folded-no45-structure.md)恰有八组。若模 \(243\) 类缺失或已由更浅纯三幂类覆盖，则 **\(63,175,525\) 中至少两个是实际模数**。

[缺有效模 \(243\) 的根结构](no45-eight-group-missing-243.md)已限制到五个组数类型，并强制纯模 \(25,75\) 类在同一个普通长格禁用两个不同次位。共同首位可重命名为零。交换其余两个普通首位依然保持根几何，所以每型有 \((4^8+2^8)/2=32896\) 个普通标签位置代表。

深组 \((d,j)\) 在固定根匹配后的有效权重为 \(w(d)/3^{j-1}\)。深组 \((7,2)\) 的权重为 \(1/14\)，严格大于其它深组的权重。若它没有计入八组，从深层重复组排名剔除此项，并用其后各名次上界补量。候选组 \((7,2)\) 的三个模数正是 \(63,175,525\)。

[端点和核验器生成程序](prepare_no45_eight_243_anchors.py)在这五型中换入剔除最高权重后的表，并把[原逐匹配核验器](verify_no45_eight_ternary_fast.cpp)的纯类根位置固定到已证同格。精确复算五型，共同可行区间均为空，每型全部穷尽 \(32896\) 个普通标签位置代表。[原始回执](verification/no45-eight-no-deep7-kanako.log)

```sh
python3 -B make_no45_suffix_moments.py > suffix_moments.txt
python3 -B tighten_no45_suffix_moments.py suffix_moments.txt > joint_suffix_moments.txt
python3 -B prepare_no45_eight_243_anchors.py checker verify_no45_eight_ternary_fast.cpp no-deep7 > no-deep7.cpp
python3 -B prepare_no45_eight_243_anchors.py data joint_suffix_moments.txt no-deep7 > no-deep7.txt
g++ -O3 -std=c++20 -Wall -Wextra -Werror no-deep7.cpp -o no-deep7
./no-deep7 < no-deep7.txt
```
