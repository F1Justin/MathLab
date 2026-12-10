# 四删族的两个显式反例

令 $f=A_{31,\{1,2,3,4\}}$，$g=A_{31,\{28,29,30,31\}}$。$f+900g$ 与 $f+1400g$ 都恰有 55 个简单负根和一对共轭非实根。只使用非零正整权的两个极端删法即可见证[四删任意加权的首次失效](four-deletions.md)。

对两组权重，混合多项式的度数均为 57，系数全正。其 Sturm 序列在 $-\infty$ 和 $0$ 的变号数分别为 56、1，末项是非零常数。故负根有 55 个，所有根均简单。正系数排除非负实根，余下两个根互为共轭。

以下两项短检查已使用标准库精确整数运算复算，退出状态为 0。

~~~sh
python3 -B - <<'PY'
from verify import add, extremes, scale, sturm_counts

f, g = extremes(31, 4)
for weight in (900, 1400):
    polynomial = add(f, scale(g, weight))
    assert len(polynomial) == 58 and min(polynomial) > 0
    assert sturm_counts(polynomial) == (56, 1, 0)
PY
~~~
