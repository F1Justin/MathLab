# 3942 点高接触单位图恰需五色

固定 1943 点诱导图已核验的五染，在 4437 点候选全集中继续加入当前还有可用色的点。八种贪心次序分别得到 3935、3937、3932、3942、3932、3940、3939、3937 点。最大图有 27,689 条真实单位边，包括底图内 10,182 条、旧新之间 13,104 条和新点之间 4403 条。其整张五染逐边核对，保存的色号在原 1943 点上一致。 [起始1943点图](dense-induced-1943.md) · [真实点表与单位边](verification/dense-induced-3942/geometry.json.gz) · [五染证书](verification/dense-induced-3942/witness-5.txt)

在这份固定五染下，未加入的 495 个候选点各自已在当前单位邻点中遇到全部五色。此前未决的 1891、1935、1939 点批次完整包含于这份 3942 点图，因而已有普通五染。1931 点批次尚有两个位置在此点集之外。 [固定色阻断清单](verification/dense-induced-3942/saturation-result.json) · [原始守卫回执](verification/dense-induced-3942/dense-induced-saturation-kanako.log) · [1943增长中的批次坐标编号](verification/dense-induced-1943/growth-result.json)

以下入口重建全部单位边，逐边检查输入、输出两份五染，只使用 Python 标准库。

~~~sh
python3 -B -u saturate-dense-active-induced.py /path/to/input --source . \
  --geometry verification/dense-seed-4437 --initial verification/dense-induced-1943 \
  --work /tmp/dense-induced-3942 --starts 8
~~~
