# 断开三点同色关系的共用底模

对原 802 份底图染色留下的候选，选取 43 对旧端点上的 120 个不同约束。让同一批新增点布局共用一个底图五染，各自拥有独立的新增点颜色变量。117 个约束取得逐单位边核验的同色五染，其中 61 个由本批已经取得的底模直接覆盖。其余三个限时查询尚未取得见证。

把每份新染色限制到 1693 点底图，保留 23 份不同的新投影。依照[原断开构型验证器](verify-disconnected-triple-terminals.py)完成无求解器全量复算。825 份底模把独立三点的同色缺口从 248087 减至 79775，把单边加孤点的同色缺口从 6483 减至 2657。缺口计数的对象是三点构型与旧端点对的组合。 [共享求解回执](verification/disconnected-shared-solve-kanako.log) · [无求解器回执](verification/disconnected-825-kanako.log) · [新增五染](disconnected-extra-colourings.json.gz)

~~~sh
python3 -B verify-disconnected-triple-terminals.py /path/to/input \
    --more disconnected-extra-colourings.json.gz
~~~
