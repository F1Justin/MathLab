# 任意三点扩张的旧长度二端点可同色也可异色

设 \(H\) 是 1693 点拼接。给 \(H\) 添加任意至多三个局部化模点。若指定的两个端点均在 \(H\) 且相距二，就存在一份普通五染使两端同色，也存在另一份使两端异色。

至多两新增点的两种关系已有证书。对于三点扩张，若有新增点总度至多四，删去它后先实现指定端点关系，再补色。其余构型的三个新增点均在 \(M_3\)。根据新增点之间的单位边，它们构成独立三点、单边加孤点、两边路径或三角形。原 802 份底模已覆盖 186587 条合格路径和 8460 个三角形上的全部 474 个旧端点关系，也覆盖两种断开构型的全部异色关系。 [至多两点](two-point-terminal-closure.md) · [连通三点](connected-triple-terminals.md) · [断开三点](disconnected-triple-terminals.md)

对断开构型逐批补充正向五染。每批之后用相同位集判据重建几何，完整核对各端点对是否能在该批底模中同色。缺口计数的对象是三点构型及其指定旧端点对。

| 底模数 | 独立三点同色缺口 | 单边加孤点同色缺口 |
| ---: | ---: | ---: |
| 802 | 248087 | 6483 |
| 825 | 79775 | 2657 |
| 874 | 5458 | 263 |
| 922 | 545 | 49 |
| 983 | 1 | 0 |
| 984 | 0 | 0 |

最后的独立构型指定旧端点 980 和 1006。合并两端的静态图染色公式给出了同色五染，10214 条真实单位边均通过核对。限制到 \(H\) 后得到第 984 份底模。最终核验从 984 份底图五染出发，逐边检查底图再检查断开构型的全部 474 种端点关系，未调用求解器。 [前三轮记录](shared-terminal-witnesses.md) · [第四轮求解](verification/disconnected-922-final-solves-kanako.log) · [最后一例](verification/disconnected-last-and-sqrt-three-base-kanako.log) · [全部关系最终回执](verification/disconnected-984-and-sqrt-three-kanako.log)

~~~sh
python3 -B verify-disconnected-triple-terminals.py /path/to/input \
    --more disconnected-extra-colourings.json.gz \
    --more disconnected-one-edge-colourings.json.gz \
    --more disconnected-third-colourings.json.gz \
    --more disconnected-fourth-colourings.json.gz --expect-closed
~~~

在这个扩张家族中，任何长度二的强制关系都必须用到三个 \(M_3\) 新增点，且至少一个终端为新增点。每个新增非终端的总度至少五。新增终端若总度至多一，先用任意两点扩张的端点异色定理把另一端与其唯一邻点分开，再补色即可实现同色。若新增终端总度二，两条边中至少一条须连到另一新增点。两端均新增时，三点诱导图若为路径，第三个新增点只能是两端的中点。 [第三分母层](reduced-terminal-distances.md) · [任意两点扩张的端点异色](old-pair-disconnected-double.md) · [度二终端](two-old-neighbour-wedges.md)
