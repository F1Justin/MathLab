# 八个折叠组迫使模 81 类与模 9、27 同枝

设一族同余类覆盖全部整数，模数为两两不同且大于一的奇数，每个模数都不能被 \(45\) 整除，并且[三标签折叠](folded-no45-structure.md)恰有八组。则 **模 \(9,27,81\) 的三个类同在一条活三进枝，模 \(15\) 类在另一活枝**。

[有效模 \(81\) 的结论](no45-eight-group-ternary-depth.md)已知模 \(81\) 类实际出现且与模 \(3,9,27\) 类不交。若它在长枝，则长枝原始质量至多 \(26/81\)。全部纯三幂补集的原始质量至少 \(1/2\)，所以短枝条件质量 \(p\) 满足 \(p\ge29/81\)。短枝已经包含模 \(9,27\) 类，故 \(p\le10/27\)。

三进密度帽取二。按[分枝质量余量](no45-branch-mass-reserve.md)将第一尾概率降为 \(1-p\)，保留第二尾及以后。两个首层标签可能使用的活枝门槛都不超过新第一尾，且高于第二尾，因此沿用旧的首层标签扣减。新的所需补量下界关于 \(p\) 仿射，两个端点依次为 \(135530167/500000000\) 和 \(552006929/2000000000\)。

使用[有效模 \(81\) 证明中的同一核验器](no45-eight-group-ternary-depth.md#第二位禁用和根匹配)。首先对每种组数类型用固定根匹配分布比较两端点；其余十三型逐一枚举纯模 \(25,75\) 类的八种根位置关系。在每型的 \(306603\) 个普通标签位置代表上，所有带三标签配置均无同时满足九个根匹配费用约束的 \(p\) 区间。模 \(81\) 在长枝的情形因此被排除。

[端点程序](prepare_no45_eight_ternary_tail.py) · [整数核验器](verify_no45_eight_ternary_tail.cpp) · [Kanako 原始回执](verification/no45-eight-81-long-kanako.log)

```sh
python3 -B make_no45_suffix_moments.py > suffix_moments.txt
python3 -B tighten_no45_suffix_moments.py suffix_moments.txt > joint_suffix_moments.txt
python3 -B prepare_no45_eight_ternary_tail.py joint_suffix_moments.txt 81-long > 81-long.txt
g++ -O3 -std=c++20 -Wall -Wextra -Werror verify_no45_eight_ternary_tail.cpp -o verify_no45_eight_ternary_tail
./verify_no45_eight_ternary_tail < 81-long.txt
```
