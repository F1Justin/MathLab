# 真实单位边拼接已扩到 1943 点五色图

从已验证的 1747 点高接触图继续加点。每一轮用上一份真五染计算候选位置当前的颜色冲突，优先加入需要改色且与已加入新点接触较多的位置。每批先试至多九点，求解器未决时试该批较短前缀。求解相位来自已核验五染，所有底图和新增点的颜色均可改变。每轮重建全部实际单位边并逐边核验返回的配色。 [初始1747点图](dense-active-1747.md) · [增长程序](grow-dense-active-induced.py)

24 个连续成功的批次加入 196 个新点，总计 1943 点、12,468 条单位边。该图有 10,182 条底图边、1811 条旧新边、475 条新点间边。真五染覆盖每条边，且图包含已证五色底图。另有四个完整九点批次在当次时限返回 `UNKNOWN`，相应点集及所有求解记录一并保存。 [最终坐标和边](verification/dense-induced-1943/geometry.json.gz) · [真五染见证](verification/dense-induced-1943/witness-5.txt) · [原始回执](verification/dense-induced-1943/dense-induced-growth-kanako.log) · [逐批位置与结果](verification/dense-induced-1943/growth-result.json)

~~~sh
python3 -B -u grow-dense-active-induced.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --initial verification/dense-active-1747 \
  --work /tmp/dense-induced-growth --seconds 95 --stage-seconds 8 \
  --steps 24 --batch 9 --drat-trim /path/to/drat-trim
~~~
