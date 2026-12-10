# Schubert 第九至第十二个正 Jacobi 节点

双长列 $1^p,2^q,H,K$ 在第九至第十二个正 Jacobi 节点，对每个相应节点存在的秩、全部合法列高和任意有限非负权，所有有效混合组都有严格外向符号。从最右侧起的前十二个正节点均已闭合。[定理与验证方法](schubert/enlarged-domain.md)

中央正节点 \(0<r\le1/2\) 的所有有效混合组在 \(n\ge1501\) 时均有严格外向符号，覆盖全部合法列高和非负权。Legendre 界证明了大高度情形，精确下界闭合了其余 1,116,270 个高度组合。[中央节点定理](schubert/central-prefix-legendre.md) · [有理数复核](verification/central-prefix-legendre.log) · [逐高度回执](verification/central-transfer-by-height-kanako.log)

- [第九节点连续回执](verification/node-9-continuum.log) · [有限秩回执](verification/node-9-finite.log)
- [第十节点连续回执](verification/node-10-continuum.log) · [有限秩回执](verification/node-10-finite.log)
- [第十一节点连续回执](verification/node-11-continuum.log) · [有限秩回执](verification/node-11-finite.log)
- [第十二节点连续回执](verification/node-12-continuum.log) · [有限秩回执](verification/node-12-finite.log)

## 秩 512 以内的全部节点

双长列的 \(Z\)-多项式在每个 \(n\le512\)、全部合法列高与有限非负权下都有 \(n\) 个简单负实根。精确整数验证覆盖补充区间的 63,644 个真实正 Jacobi 节点和 4,019,785,984 组节点与列高组合。 [证明与复算](schubert/finite-all-angular.md) · [运行收据](verification/finite-all-angular-88-512-kanako.log)

高频区的全高度符号截点从 \(K\sin\theta\ge10^6\) 降到 \(K\sin\theta\ge20{,}000\)，覆盖所有正 Jacobi 节点及短列权重。 [高频证明](schubert/upper-frequency-20000.md)

中央正 Jacobi 节点 \(0<r\le1/2\) 已覆盖全部秩。新证明补齐秩 513 至 1500 及全部合法双长列高度，1,116,270 组高度对的共同最小余量为 \(153/25\)。 [中央全秩定理](schubert/central-mid-ranks.md) · [精确运行收据](verification/central-mid-rank-kanako.log)

第二列高至多半秩时，高频截点进一步降到 \(K\sin\theta\ge450\)。第一列高可取任何合法值，四组实际节点符号均严格成立。 [半秩高频证明](schubert/upper-forward-450.md) · [有理不等式复算](verification/upper-forward-450-kanako.log)

双长列的全高度高频截点由 \(K\sin\theta\ge20{,}000\) 降到 \(K\sin\theta\ge1{,}000\)。若 \(K\le n/2\)，此前的 450 界仍适用。 [反射半区证明](schubert/upper-reflected-1000.md) · [精确有理复算](verification/upper-reflected-1000-kanako.log)

改进 Fejér 尾质量与自由首截估计后，全高度截点降至 \(K\sin\theta\ge500\)，在 \(K\le n/2\) 时降至 225。两条界都允许任意有限非负列权。 [证明](schubert/upper-500-and-225.md) · [有理复算](verification/upper-500-and-225-kanako.log)

双长列的全角度秩高比例界从 \(n\ge256K\) 降至 \(n\ge118K\)。所有合法第一列高和任意独立有限非负列权都适用，全行恰有 \(n\) 个简单负根。 [证明](schubert/short-proportion-118.md) · [有理复算](verification/short-proportion-118-kanako.log)

当 \(n\sin\theta\ge2650\) 时双长列在该正 Jacobi 节点的所有有效混合组严格外向，列高和有限非负权任意。从右计第 1021 个及其后的正节点因此全秩闭合。 [证明](schubert/large-node-index.md) · [有理复算](verification/large-node-index-kanako.log)

在外侧角区 \(r\ge63/64\) 将全高度统一频率门槛降至 \(n\sin\theta\ge900\)，从右计第 289 个及其后的正节点全秩闭合。在整个 \(r\ge1/2\) 角区，同一频率门槛覆盖反射半区 \(K>n/2\)。 [证明](schubert/outer-node-index.md) · [有理复算](verification/outer-node-index-kanako.log)

更紧的 Jacobi–Bessel 加权误差证明显式全角度大秩界 \(n\ge2.25\cdot10^{13}\)，允许所有合法双长列高度和独立有限非负列权。对每行得到 \(n\) 个简单负根。 [证明](schubert/large-rank-22-trillion.md) · [精确复算](verification/large-rank-cutoff-kanako.log)

The exact all-angle verification for \(1^p,2^q,H,K\) extends through rank 544. The new ranks 513–544 have strict signs in every physical mixed group at every positive Jacobi node. [Finite-rank proof](schubert/finite-all-angular.md#extension-through-rank-544) · [Guarded receipt](verification/finite-all-angular-513-544-kanako.log)

双长列 \(1^p,2^q,H,K\) 的第十三个正 Jacobi 节点已全秩覆盖。任意合法双高与有限非负列权下，每个实际混合组都有严格外向符号。连续证书覆盖 \(n\ge641\)，整数续验覆盖 545–640，较低秩沿用全角度证书。 [第十三节点证明](schubert/further-positive-nodes.md#the-thirteenth-positive-node) · [运行记录](verification/node-13-native-guard.log)
