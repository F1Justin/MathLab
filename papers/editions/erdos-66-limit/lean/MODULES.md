# 论文与 Lean 源码索引

按证明步骤分组。每个文件出现一次。点击声明名可定位到定义或证明起始行。第三列只列项目内的直接导入，省略共同前缀 `Erdos66.`。导入某文件会带入其声明，某条定理实际引用的常量以证明项为准。

[主定理](Erdos66.lean) · [构建与公理记录](VERIFICATION.md) · [逐项校验](Verify.lean) · [论文](https://github.com/F1Justin/MathLab/releases/download/erdos-66-limit-v1.0.0/erdos-66-limit.pdf)

## §1 和 §8　有序与无序表示

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Counting](Erdos66/Counting.lean) | [`ordered_eq_ncard`](Erdos66/Counting.lean#L18)、[`unordered_correction`](Erdos66/Counting.lean#L35) | — |
| [Conventions](Erdos66/Conventions.lean) | [`strict_of_ordered`](Erdos66/Conventions.lean#L34)、[`infinite_of_ordered`](Erdos66/Conventions.lean#L47) | Counting |

## §2、§4.1 和附录 A.1　素数区间及同余条件

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [PrimeDirichlet](Erdos66/PrimeDirichlet.lean) | [`dirichlet_bound`](Erdos66/PrimeDirichlet.lean#L50) | — |
| [PrimeLValue](Erdos66/PrimeLValue.lean) | [`L_one_tail`](Erdos66/PrimeLValue.lean#L85) | PrimeDirichlet |
| [PrimeTwist](Erdos66/PrimeTwist.lean) | [`twist_bound`](Erdos66/PrimeTwist.lean#L100) | PrimeLValue |
| [PrimePrincipal](Erdos66/PrimePrincipal.lean) | [`principal_growth`](Erdos66/PrimePrincipal.lean#L86) | PrimeTwist |
| [PrimeInterval](Erdos66/PrimeInterval.lean) | [`eventual_prime_AP_interval`](Erdos66/PrimeInterval.lean#L82) | PrimePrincipal |
| [PrimeScale](Erdos66/PrimeScale.lean) | [`ap_auxiliary`](Erdos66/PrimeScale.lean#L29)、[`ap_inner_period`](Erdos66/PrimeScale.lean#L49) | PrimeInterval |
| [SlopeQR](Erdos66/SlopeQR.lean) | [`choose_symbol`](Erdos66/SlopeQR.lean#L55) | — |
| [SlopeMarkers](Erdos66/SlopeMarkers.lean) | [`marker_exists`](Erdos66/SlopeMarkers.lean#L56) | — |
| [SlopePrime](Erdos66/SlopePrime.lean) | [`balanced_progression`](Erdos66/SlopePrime.lean#L67) | SlopeMarkers、SlopeQR、AlgebraSigns |

## §2　多二次域、整数提升与范数染色

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [AlgebraRadicals](Erdos66/AlgebraRadicals.lean) | [`descend`](Erdos66/AlgebraRadicals.lean#L62) | — |
| [AlgebraOrder](Erdos66/AlgebraOrder.lean) | [`quad_small`](Erdos66/AlgebraOrder.lean#L152)、[`extend`](Erdos66/AlgebraOrder.lean#L171) | AlgebraRadicals |
| [AlgebraLattice](Erdos66/AlgebraLattice.lean) | [`short_box`](Erdos66/AlgebraLattice.lean#L30)、[`cover`](Erdos66/AlgebraLattice.lean#L86) | AlgebraOrder |
| [AlgebraMidpoint](Erdos66/AlgebraMidpoint.lean) | [`coherent_lifts`](Erdos66/AlgebraMidpoint.lean#L102)、[`lifting`](Erdos66/AlgebraMidpoint.lean#L133) | AlgebraLattice |
| [AlgebraDigits](Erdos66/AlgebraDigits.lean) | [`shifted_expand`](Erdos66/AlgebraDigits.lean#L113) | AlgebraMidpoint |
| [AlgebraPrecolor](Erdos66/AlgebraPrecolor.lean) | [`pre_eq`](Erdos66/AlgebraPrecolor.lean#L90) | AlgebraDigits |
| [AlgebraTransfer](Erdos66/AlgebraTransfer.lean) | [`transfer`](Erdos66/AlgebraTransfer.lean#L65) | AlgebraPrecolor |
| [AlgebraNorm](Erdos66/AlgebraNorm.lean) | [`layered_norm_difference`](Erdos66/AlgebraNorm.lean#L72)、[`exists_layered_coloring`](Erdos66/AlgebraNorm.lean#L164) | — |
| [AlgebraColor](Erdos66/AlgebraColor.lean) | [`norm_collision`](Erdos66/AlgebraColor.lean#L90) | AlgebraTransfer、AlgebraNorm |
| [AlgebraControl](Erdos66/AlgebraControl.lean) | [`controlled_coloring`](Erdos66/AlgebraControl.lean#L61)、[`count_le`](Erdos66/AlgebraControl.lean#L83) | AlgebraColor |
| [AlgebraFamilies](Erdos66/AlgebraFamilies.lean) | [`family_tower`](Erdos66/AlgebraFamilies.lean#L55)、[`family`](Erdos66/AlgebraFamilies.lean#L122) | AlgebraOrder |
| [AlgebraRatios](Erdos66/AlgebraRatios.lean) | [`ratio_bound`](Erdos66/AlgebraRatios.lean#L113) | AlgebraControl、AlgebraFamilies |
| [AlgebraProgression](Erdos66/AlgebraProgression.lean) | [`ratio_coloring`](Erdos66/AlgebraProgression.lean#L50) | AlgebraRatios、PrimeScale |
| [AlgebraSymmetry](Erdos66/AlgebraSymmetry.lean) | [`symmetric_coloring`](Erdos66/AlgebraSymmetry.lean#L105) | AlgebraProgression、SlopeQR |
| [AlgebraSeparation](Erdos66/AlgebraSeparation.lean) | [`coloring`](Erdos66/AlgebraSeparation.lean#L139) | AlgebraProgression、AlgebraLabels |

## §3、§4.3、§6 和 §7　有限概率与重边图

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [GraphBasic](Erdos66/GraphBasic.lean) | [`eventMass_union_bound`](Erdos66/GraphBasic.lean#L92)、[`SelectionLaw`](Erdos66/GraphBasic.lean#L119) | — |
| [GraphMatching](Erdos66/GraphMatching.lean) | [`TwoGraph.few_edges`](Erdos66/GraphMatching.lean#L115)、[`SelectionLaw.matching_le`](Erdos66/GraphMatching.lean#L141) | GraphBasic |
| [GraphStar](Erdos66/GraphStar.lean) | [`SelectionLaw.large_weight_le`](Erdos66/GraphStar.lean#L116) | GraphMatching |
| [GraphMoments](Erdos66/GraphMoments.lean) | [`SelectionLaw.second_factorial_le`](Erdos66/GraphMoments.lean#L121) | GraphStar |
| [Bernoulli](Erdos66/Bernoulli.lean) | [`bernoulli_total`](Erdos66/Bernoulli.lean#L23)、[`bernoulli_independent`](Erdos66/Bernoulli.lean#L121) | GraphBasic |
| [GraphTruncate](Erdos66/GraphTruncate.lean) | [`SelectionLaw.expected_singleHit_le`](Erdos66/GraphTruncate.lean#L123) | GraphMoments、Bernoulli |
| [GraphBlocks](Erdos66/GraphBlocks.lean) | [`many_multiple_columns_le`](Erdos66/GraphBlocks.lean#L68)、[`column_truncation_cost`](Erdos66/GraphBlocks.lean#L100) | GraphTruncate |
| [GraphExponential](Erdos66/GraphExponential.lean) | [`column_truncation_tail`](Erdos66/GraphExponential.lean#L59) | GraphBlocks |
| [Exponential](Erdos66/Exponential.lean) | [`bernoulli_deviation`](Erdos66/Exponential.lean#L128) | Bernoulli |
| [Uniform](Erdos66/Uniform.lean) | [`uniform_upper_tail`](Erdos66/Uniform.lean#L52) | Exponential |

## §3　投影纤维和分行平移

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [RemotePlanes](Erdos66/RemotePlanes.lean) | [`planarWord_accepts`](Erdos66/RemotePlanes.lean#L38) | — |
| [RemoteUniform](Erdos66/RemoteUniform.lean) | [`uniform_choices`](Erdos66/RemoteUniform.lean#L62) | Uniform |
| [RemoteLinear](Erdos66/RemoteLinear.lean) | [`uniform_two_rows`](Erdos66/RemoteLinear.lean#L121) | RemotePlanes、RemoteUniform |
| [RemoteKernel](Erdos66/RemoteKernel.lean) | [`singular_probability`](Erdos66/RemoteKernel.lean#L53) | RemoteLinear |
| [RemoteVariance](Erdos66/RemoteVariance.lean) | [`variance_mean`](Erdos66/RemoteVariance.lean#L123) | RemoteLinear |
| [RemoteTriples](Erdos66/RemoteTriples.lean) | [`triples_mean`](Erdos66/RemoteTriples.lean#L96) | RemoteVariance |
| [RemoteIncidence](Erdos66/RemoteIncidence.lean) | [`line_alternative`](Erdos66/RemoteIncidence.lean#L70) | RemoteTriples |
| [RemoteDraw](Erdos66/RemoteDraw.lean) | [`choose_linear`](Erdos66/RemoteDraw.lean#L126) | RemoteKernel、RemoteIncidence |
| [RemoteFibers](Erdos66/RemoteFibers.lean) | [`GoodMap.four`](Erdos66/RemoteFibers.lean#L87)、[`GoodMap.middle`](Erdos66/RemoteFibers.lean#L119) | RemoteDraw |
| [RemoteRows](Erdos66/RemoteRows.lean) | [`row_mean`](Erdos66/RemoteRows.lean#L119) | RemoteFibers |
| [RemoteEndRows](Erdos66/RemoteEndRows.lean) | [`initial_mass`](Erdos66/RemoteEndRows.lean#L22)、[`final_row`](Erdos66/RemoteEndRows.lean#L90) | RemoteRows |
| [RemoteStep](Erdos66/RemoteStep.lean) | [`nextCoeff`](Erdos66/RemoteStep.lean#L15)、[`BoundAt.step`](Erdos66/RemoteStep.lean#L74) | RemoteEndRows |
| [RemoteProjectionBound](Erdos66/RemoteProjectionBound.lean) | [`shifts_exist`](Erdos66/RemoteProjectionBound.lean#L93)、[`projection_estimate`](Erdos66/RemoteProjectionBound.lean#L131) | RemoteStep |

## §4.1　斜率、抛物线、补点和碰撞

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [AlgebraParabola](Erdos66/AlgebraParabola.lean) | [`parabola_card`](Erdos66/AlgebraParabola.lean#L66)、[`parabola_group_collisions`](Erdos66/AlgebraParabola.lean#L119) | — |
| [AlgebraPatch](Erdos66/AlgebraPatch.lean) | [`exists_vertical_patch`](Erdos66/AlgebraPatch.lean#L271) | — |
| [AlgebraSigns](Erdos66/AlgebraSigns.lean) | [`moment`](Erdos66/AlgebraSigns.lean#L108)、[`exists_balanced_signs`](Erdos66/AlgebraSigns.lean#L264) | — |
| [AlgebraPlane](Erdos66/AlgebraPlane.lean) | [`residues_card`](Erdos66/AlgebraPlane.lean#L50)、[`residues_diagonal`](Erdos66/AlgebraPlane.lean#L63) | AlgebraParabola、AlgebraPatch、AlgebraSigns |
| [AlgebraPlanePatch](Erdos66/AlgebraPlanePatch.lean) | [`support_nonzero_upper`](Erdos66/AlgebraPlanePatch.lean#L122)、[`support_zero_card`](Erdos66/AlgebraPlanePatch.lean#L198) | AlgebraPlane |
| [AlgebraPlaneFlat](Erdos66/AlgebraPlaneFlat.lean) | [`planar_bound`](Erdos66/AlgebraPlaneFlat.lean#L91) | AlgebraPlanePatch |
| [AlgebraLabels](Erdos66/AlgebraLabels.lean) | [`repeated_mass`](Erdos66/AlgebraLabels.lean#L208) | AlgebraPlaneFlat |
| [AlgebraLines](Erdos66/AlgebraLines.lean) | [`union_card`](Erdos66/AlgebraLines.lean#L77) | AlgebraPlane |
| [AlgebraChart](Erdos66/AlgebraChart.lean) | [`code_mem`](Erdos66/AlgebraChart.lean#L68) | AlgebraLabels、AlgebraLines |
| [AlgebraChartBuild](Erdos66/AlgebraChartBuild.lean) | [`good_chart`](Erdos66/AlgebraChartBuild.lean#L88) | AlgebraChart |
| [AlgebraPlanes](Erdos66/AlgebraPlanes.lean) | [`charts`](Erdos66/AlgebraPlanes.lean#L77) | AlgebraChartBuild、AlgebraSeparation、SlopePrime |
| [AlgebraParameters](Erdos66/AlgebraParameters.lean) | [`choose_lengths`](Erdos66/AlgebraParameters.lean#L56)、[`chosen_charts`](Erdos66/AlgebraParameters.lean#L99) | AlgebraPlanes、AlgebraWords |

## §4.2　混合进制与周期截断

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [AlgebraWords](Erdos66/AlgebraWords.lean) | [`pairLetters_mem`](Erdos66/AlgebraWords.lean#L76) | AlgebraChart、RemotePlanes |
| [DigitsWord](Erdos66/DigitsWord.lean) | [`read_injective`](Erdos66/DigitsWord.lean#L72) | DigitsProjection、AlgebraWords |
| [AlgebraWordCount](Erdos66/AlgebraWordCount.lean) | [`words_card`](Erdos66/AlgebraWordCount.lean#L60) | AlgebraWords |
| [DigitsRead](Erdos66/DigitsRead.lean) | [`inner_card`](Erdos66/DigitsRead.lean#L96) | DigitsWord、AlgebraWordCount |
| [DigitsCarry](Erdos66/DigitsCarry.lean) | [`filler_branches`](Erdos66/DigitsCarry.lean#L155) | — |
| [DigitsRawCarry](Erdos66/DigitsRawCarry.lean) | [`coinSum_bits`](Erdos66/DigitsRawCarry.lean#L166) | DigitsRead、DigitsJoin |
| [DigitsPath](Erdos66/DigitsPath.lean) | [`bits_eq`](Erdos66/DigitsPath.lean#L85) | DigitsRawCarry |
| [AlgebraOuter](Erdos66/AlgebraOuter.lean) | [`outer_pairs`](Erdos66/AlgebraOuter.lean#L16) | DigitsWord、RemoteCyclic |
| [DigitsTransform](Erdos66/DigitsTransform.lean) | [`reads_mem`](Erdos66/DigitsTransform.lean#L134) | DigitsPath、AlgebraOuter |
| [AlgebraIndexCarry](Erdos66/AlgebraIndexCarry.lean) | [`next_residue`](Erdos66/AlgebraIndexCarry.lean#L127) | AlgebraWords |
| [AlgebraWordPrefix](Erdos66/AlgebraWordPrefix.lean) | [`eq_pair`](Erdos66/AlgebraWordPrefix.lean#L120) | AlgebraIndexCarry、AlgebraWordCount |
| [AlgebraWordTree](Erdos66/AlgebraWordTree.lean) | [`next_card`](Erdos66/AlgebraWordTree.lean#L163) | AlgebraWordPrefix |
| [AlgebraWordLevels](Erdos66/AlgebraWordLevels.lean) | [`image_fixed`](Erdos66/AlgebraWordLevels.lean#L146) | AlgebraWordTree |
| [AlgebraWordMarked](Erdos66/AlgebraWordMarked.lean) | [`letters_card`](Erdos66/AlgebraWordMarked.lean#L74) | AlgebraWordLevels |
| [AlgebraWordBounds](Erdos66/AlgebraWordBounds.lean) | [`wordPairs_weight`](Erdos66/AlgebraWordBounds.lean#L133)、[`repeatedPairs_card`](Erdos66/AlgebraWordBounds.lean#L138) | AlgebraWordMarked |
| [DigitsInner](Erdos66/DigitsInner.lean) | [`inner_bounds`](Erdos66/DigitsInner.lean#L70)、[`inner_bad`](Erdos66/DigitsInner.lean#L79) | DigitsSlots、AlgebraWordBounds |
| [DigitsLabels](Erdos66/DigitsLabels.lean) | [`deterministic`](Erdos66/DigitsLabels.lean#L120) | DigitsInner、DigitsWordInput |
| [DigitsMatching](Erdos66/DigitsMatching.lean) | [`edge`](Erdos66/DigitsMatching.lean#L95) | DigitsLabels |
| [AlgebraHeavy](Erdos66/AlgebraHeavy.lean) | [`heavy_le_duplicate`](Erdos66/AlgebraHeavy.lean#L70) | DigitsTileBounds、RemoteCyclic |
| [AlgebraWindow](Erdos66/AlgebraWindow.lean) | [`lower_fibers`](Erdos66/AlgebraWindow.lean#L78)、[`upper_fibers`](Erdos66/AlgebraWindow.lean#L86) | AlgebraOuter |
| [AlgebraSegment](Erdos66/AlgebraSegment.lean) | [`segment_upper`](Erdos66/AlgebraSegment.lean#L110) | AlgebraWindow、DigitsRead |
| [AlgebraTruncate](Erdos66/AlgebraTruncate.lean) | [`outer_lower`](Erdos66/AlgebraTruncate.lean#L43)、[`outer_upper`](Erdos66/AlgebraTruncate.lean#L78) | AlgebraSegment |
| [AlgebraMargins](Erdos66/AlgebraMargins.lean) | [`scaled_low`](Erdos66/AlgebraMargins.lean#L90)、[`scaled_high`](Erdos66/AlgebraMargins.lean#L107) | AlgebraTruncate |
| [AlgebraDensity](Erdos66/AlgebraDensity.lean) | [`scale_high`](Erdos66/AlgebraDensity.lean#L99) | AlgebraMargins |
| [AlgebraOuterScale](Erdos66/AlgebraOuterScale.lean) | [`scale_upper`](Erdos66/AlgebraOuterScale.lean#L77) | AlgebraDensity |
| [AlgebraOuterEstimates](Erdos66/AlgebraOuterEstimates.lean) | [`outer_estimates`](Erdos66/AlgebraOuterEstimates.lean#L30) | AlgebraOuterScale |
| [DigitsTileLabels](Erdos66/DigitsTileLabels.lean) | [`estimates`](Erdos66/DigitsTileLabels.lean#L21)、[`row_total`](Erdos66/DigitsTileLabels.lean#L81) | DigitsMatching、AlgebraHeavy、AlgebraOuterEstimates |

## §4.3 和命题 4　旧集合、散列、字典及有限数字的构造

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [RemoteDecoder](Erdos66/RemoteDecoder.lean) | [`Decoder`](Erdos66/RemoteDecoder.lean#L14) | RemotePlanes |
| [DigitsProjection](Erdos66/DigitsProjection.lean) | [`decoder`](Erdos66/DigitsProjection.lean#L121) | RemoteDecoder |
| [RemoteCyclic](Erdos66/RemoteCyclic.lean) | [`concatenated_pairs`](Erdos66/RemoteCyclic.lean#L156) | DigitsCounts、RemoteProduct |
| [DigitsSlots](Erdos66/DigitsSlots.lean) | [`restrict_card`](Erdos66/DigitsSlots.lean#L120) | DigitsTransform |
| [RemoteHash](Erdos66/RemoteHash.lean) | [`hash_exists`](Erdos66/RemoteHash.lean#L103) | RemoteCyclic、RemoteUniform |
| [RemoteHashScale](Erdos66/RemoteHashScale.lean) | [`eventually_hash_exists`](Erdos66/RemoteHashScale.lean#L91) | RemoteHash |
| [DigitsWordInput](Erdos66/DigitsWordInput.lean) | [`WordInput`](Erdos66/DigitsWordInput.lean#L19) | DigitsWord、DigitsPeriodic、RemoteHashScale |
| [RemoteDictionary](Erdos66/RemoteDictionary.lean) | [`book_exists`](Erdos66/RemoteDictionary.lean#L113) | — |
| [RemoteRecords](Erdos66/RemoteRecords.lean) | [`records_bound`](Erdos66/RemoteRecords.lean#L96) | RemoteDictionary |
| [DigitsDictionary](Erdos66/DigitsDictionary.lean) | [`record_control`](Erdos66/DigitsDictionary.lean#L114) | DigitsTileLabels、RemoteRecords |
| [DigitsCost](Erdos66/DigitsCost.lean) | [`aux_cost`](Erdos66/DigitsCost.lean#L46) | DigitsDictionary |
| [DigitsFinite](Erdos66/DigitsFinite.lean) | [`wordInput`](Erdos66/DigitsFinite.lean#L32) | DigitsCost、AlgebraParameters |
| [RemoteWeights](Erdos66/RemoteWeights.lean) | [`weight_total`](Erdos66/RemoteWeights.lean#L96)、[`cyclic_of_weights`](Erdos66/RemoteWeights.lean#L132) | RemoteDecoder、RemoteCyclic |
| [RemoteTests](Erdos66/RemoteTests.lean) | [`Decoder.choose`](Erdos66/RemoteTests.lean#L94) | RemoteProjectionBound、RemoteWeights、RemoteHashScale |
| [RemoteEncoding](Erdos66/RemoteEncoding.lean) | [`choose_encoding`](Erdos66/RemoteEncoding.lean#L46) | RemoteTests、DigitsWord |
| [Factory](Erdos66/Factory.lean) | [`FiniteInput`](Erdos66/Factory.lean#L16) | DigitsPeriodic、RemoteHashScale |
| [RemoteFactory](Erdos66/RemoteFactory.lean) | [`WordInput.finiteInput`](Erdos66/RemoteFactory.lean#L21) | RemoteEncoding、DigitsWordInput、Factory、PrimeScale |
| [Construction](Erdos66/Construction.lean) | [`finite_digit`](Erdos66/Construction.lean#L17)、[`grids`](Erdos66/Construction.lean#L20) | DigitsFinite、RemoteFactory、ExperimentLimit |

## §5 和附录 A.2　跨轮日程、旧投影与选择次序

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Word](Erdos66/Word.lean) | [`gather_const`](Erdos66/Word.lean#L125) | DigitsPeriodic |
| [Grid](Erdos66/Grid.lean) | [`advance`](Erdos66/Grid.lean#L41)、[`schedule`](Erdos66/Grid.lean#L46) | — |
| [GridGrowth](Erdos66/GridGrowth.lean) | [`gap_X`](Erdos66/GridGrowth.lean#L86)、[`bits_bounds`](Erdos66/GridGrowth.lean#L107) | Grid |
| [GridSlots](Erdos66/GridSlots.lean) | [`Edge.begins`](Erdos66/GridSlots.lean#L149) | GridGrowth |
| [GridChange](Erdos66/GridChange.lean) | [`earlier_edges`](Erdos66/GridChange.lean#L87)、[`lower_step`](Erdos66/GridChange.lean#L92) | GridSlots |
| [GridSlice](Erdos66/GridSlice.lean) | [`atom`](Erdos66/GridSlice.lean#L58)、[`slice`](Erdos66/GridSlice.lean#L63) | Word、GridChange |
| [GridSegments](Erdos66/GridSegments.lean) | [`lower_radix`](Erdos66/GridSegments.lean#L73)、[`slice_smaller`](Erdos66/GridSegments.lean#L87) | GridSlice |
| [Quality](Erdos66/Quality.lean) | [`quality_eventually`](Erdos66/Quality.lean#L74)、[`supply_exists`](Erdos66/Quality.lean#L106) | Factory、Word、Compact |
| [Supply](Erdos66/Supply.lean) | [`Supply.build`](Erdos66/Supply.lean#L59)、[`test_earlier`](Erdos66/Supply.lean#L92) | GridSegments、Quality |
| [GridFiber](Erdos66/GridFiber.lean) | [`Released.zero_D`](Erdos66/GridFiber.lean#L115) | Supply |
| [GridProjection](Erdos66/GridProjection.lean) | [`projected`](Erdos66/GridProjection.lean#L74)、[`cost_limit`](Erdos66/GridProjection.lean#L102) | GridFiber、RemoteProjection |
| [GridMatch](Erdos66/GridMatch.lean) | [`summary`](Erdos66/GridMatch.lean#L98) | Match |
| [Timing](Erdos66/Timing.lean) | [`schedule_exists`](Erdos66/Timing.lean#L40)、[`catalog`](Erdos66/Timing.lean#L83) | GridMatch、DigitsNear |
| [GridWindow](Erdos66/GridWindow.lean) | [`length`](Erdos66/GridWindow.lean#L113) | Timing |
| [GridBudget](Erdos66/GridBudget.lean) | [`records`](Erdos66/GridBudget.lean#L43)、[`scales`](Erdos66/GridBudget.lean#L79) | GridWindow |

## §5.3 和附录 A.3　同一抽样空间

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Experiment](Erdos66/Experiment.lean) | [`selected_iff`](Erdos66/Experiment.lean#L57)、[`zero_notMem`](Erdos66/Experiment.lean#L67) | GridProjection、DigitsMean |
| [Match](Erdos66/Match.lean) | [`Matched`](Erdos66/Match.lean#L16) | Experiment |
| [ExperimentProb](Erdos66/ExperimentProb.lean) | [`prob`](Erdos66/ExperimentProb.lean#L35) | GridBudget |
| [ExperimentWord](Erdos66/ExperimentWord.lean) | [`sampling`](Erdos66/ExperimentWord.lean#L49) | ExperimentProb |
| [ExperimentColumns](Erdos66/ExperimentColumns.lean) | [`error_eq`](Erdos66/ExperimentColumns.lean#L105) | ExperimentWord |

## §6.1　列和、边界与乘积均值

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [DigitsCounts](Erdos66/DigitsCounts.lean) | [`cyclic_left_free`](Erdos66/DigitsCounts.lean#L140) | DigitsJoin |
| [DigitsColumns](Erdos66/DigitsColumns.lean) | [`conv_rows`](Erdos66/DigitsColumns.lean#L163) | DigitsTally、Blocks |
| [DigitsVariation](Erdos66/DigitsVariation.lean) | [`weight_pair_small`](Erdos66/DigitsVariation.lean#L111) | DigitsColumns |
| [DigitsStrip](Erdos66/DigitsStrip.lean) | [`row_compare`](Erdos66/DigitsStrip.lean#L121) | DigitsVariation |
| [DigitsMean](Erdos66/DigitsMean.lean) | [`Flat.row_error`](Erdos66/DigitsMean.lean#L134) | DigitsStrip |
| [DigitsConvolution](Erdos66/DigitsConvolution.lean) | [`Flat.cut_error`](Erdos66/DigitsConvolution.lean#L89)、[`Profile.flatBlock`](Erdos66/DigitsConvolution.lean#L106) | DigitsMean |

## §6.2　数位拼接、进位记录、权重与邻接界

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [DigitsJoin](Erdos66/DigitsJoin.lean) | [`card_join`](Erdos66/DigitsJoin.lean#L178) | DigitsCarry |
| [DigitsRecords](Erdos66/DigitsRecords.lean) | [`entry_join`](Erdos66/DigitsRecords.lean#L136)、[`card_graphs_join`](Erdos66/DigitsRecords.lean#L143) | DigitsCounts |
| [DigitsTile](Erdos66/DigitsTile.lean) | [`Tile`](Erdos66/DigitsTile.lean#L15)、[`join`](Erdos66/DigitsTile.lean#L47) | DigitsRecords |
| [DigitsWeights](Erdos66/DigitsWeights.lean) | [`heavy_join`](Erdos66/DigitsWeights.lean#L191) | DigitsRecords |
| [DigitsProfile](Erdos66/DigitsProfile.lean) | [`Profile.join`](Erdos66/DigitsProfile.lean#L167) | DigitsWeights |
| [DigitsTally](Erdos66/DigitsTally.lean) | [`bound_of_cyclic`](Erdos66/DigitsTally.lean#L169) | DigitsProfile |
| [DigitsGraph](Erdos66/DigitsGraph.lean) | [`graphWeight_eq`](Erdos66/DigitsGraph.lean#L122) | GraphTruncate |
| [DigitsMaps](Erdos66/DigitsMaps.lean) | [`raw_selected`](Erdos66/DigitsMaps.lean#L171) | DigitsColumnTest |
| [DigitsOrientation](Erdos66/DigitsOrientation.lean) | [`Encodes.self`](Erdos66/DigitsOrientation.lean#L153) | DigitsMaps |
| [DigitsBounds](Erdos66/DigitsBounds.lean) | [`Encodes.small_bound`](Erdos66/DigitsBounds.lean#L179) | DigitsOrientation |
| [DigitsRelabel](Erdos66/DigitsRelabel.lean) | [`LocalBound.join_eq`](Erdos66/DigitsRelabel.lean#L101) | DigitsTile、DigitsValid |
| [DigitsTileBounds](Erdos66/DigitsTileBounds.lean) | [`Good`](Erdos66/DigitsTileBounds.lean#L32)、[`Good.common`](Erdos66/DigitsTileBounds.lean#L127) | DigitsInput |
| [DigitsPeriodic](Erdos66/DigitsPeriodic.lean) | [`Good.modulo`](Erdos66/DigitsPeriodic.lean#L51) | DigitsTileBounds |
| [DigitsDiagonal](Erdos66/DigitsDiagonal.lean) | [`selected_le`](Erdos66/DigitsDiagonal.lean#L145) | DigitsValid |
| [DigitsEqual](Erdos66/DigitsEqual.lean) | [`Self.loop_bound`](Erdos66/DigitsEqual.lean#L98)、[`Self.diagonal_error`](Erdos66/DigitsEqual.lean#L103) | DigitsApply |

## §6.3 和附录 A.3　截断及全体近端目标

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Columns](Erdos66/Columns.lean) | [`raw`](Erdos66/Columns.lean#L23)、[`truncated_tail`](Erdos66/Columns.lean#L152) | Exponential、GraphExponential |
| [DigitsColumnTest](Erdos66/DigitsColumnTest.lean) | [`second_bound`](Erdos66/DigitsColumnTest.lean#L60)、[`columnTest_valid`](Erdos66/DigitsColumnTest.lean#L78) | DigitsConvolution、RemoteGraph、Columns |
| [DigitsValid](Erdos66/DigitsValid.lean) | [`test_valid`](Erdos66/DigitsValid.lean#L82) | DigitsBounds |
| [RecordTail](Erdos66/RecordTail.lean) | [`all_records`](Erdos66/RecordTail.lean#L64) | Columns |
| [DigitsInput](Erdos66/DigitsInput.lean) | [`NearData`](Erdos66/DigitsInput.lean#L32)、[`Sized`](Erdos66/DigitsInput.lean#L75) | DigitsRelabel、RecordTail |
| [DigitsEstimate](Erdos66/DigitsEstimate.lean) | [`estimate_error`](Erdos66/DigitsEstimate.lean#L122) | DigitsTileBounds、DigitsDiagonal |
| [DigitsTrial](Erdos66/DigitsTrial.lean) | [`risk`](Erdos66/DigitsTrial.lean#L42)、[`Sized.record_count`](Erdos66/DigitsTrial.lean#L125) | DigitsEstimate |
| [DigitsApply](Erdos66/DigitsApply.lean) | [`Sized.carry_tail`](Erdos66/DigitsApply.lean#L90) | DigitsTrial |
| [DigitsFiniteTail](Erdos66/DigitsFiniteTail.lean) | [`Sized.simultaneous`](Erdos66/DigitsFiniteTail.lean#L99) | DigitsEqual |
| [DigitsConstants](Erdos66/DigitsConstants.lean) | [`trial`](Erdos66/DigitsConstants.lean#L32)、[`threshold`](Erdos66/DigitsConstants.lean#L48) | DigitsTrial |
| [DigitsTolerance](Erdos66/DigitsTolerance.lean) | [`relative`](Erdos66/DigitsTolerance.lean#L82) | DigitsConstants |
| [DigitsRates](Erdos66/DigitsRates.lean) | [`valid`](Erdos66/DigitsRates.lean#L87) | DigitsTolerance |
| [DigitsRisk](Erdos66/DigitsRisk.lean) | [`loss_le`](Erdos66/DigitsRisk.lean#L17)、[`risk_le`](Erdos66/DigitsRisk.lean#L82) | DigitsRates |
| [DigitsNear](Erdos66/DigitsNear.lean) | [`near_tail`](Erdos66/DigitsNear.lean#L33) | DigitsFiniteTail、DigitsRisk |
| [ExperimentNear](Erdos66/ExperimentNear.lean) | [`near`](Erdos66/ExperimentNear.lean#L41) | ExperimentColumns |

## §7.1　远端逐位估计与四种固定方式

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [RemoteProduct](Erdos66/RemoteProduct.lean) | [`product_table`](Erdos66/RemoteProduct.lean#L116) | — |
| [RemoteGraph](Erdos66/RemoteGraph.lean) | [`graphMean_le`](Erdos66/RemoteGraph.lean#L21)、[`neighborMass_le`](Erdos66/RemoteGraph.lean#L60) | DigitsGraph、GraphExponential |
| [RemoteLocal](Erdos66/RemoteLocal.lean) | [`position_table`](Erdos66/RemoteLocal.lean#L160) | RemoteCyclic |
| [RemoteProjection](Erdos66/RemoteProjection.lean) | [`facts`](Erdos66/RemoteProjection.lean#L74)、[`new_restriction`](Erdos66/RemoteProjection.lean#L117) | RemoteLocal |
| [RemoteBands](Erdos66/RemoteBands.lean) | [`rectangle_of_counts`](Erdos66/RemoteBands.lean#L141) | RemoteGraph、RemoteProjection |
| [RemoteAggregate](Erdos66/RemoteAggregate.lean) | [`scalar_tests`](Erdos66/RemoteAggregate.lean#L117) | RemoteBands |
| [RemoteAssembly](Erdos66/RemoteAssembly.lean) | [`Positioned.rectangle`](Erdos66/RemoteAssembly.lean#L78) | RemoteScale |
| [RemoteParts](Erdos66/RemoteParts.lean) | [`align`](Erdos66/RemoteParts.lean#L135) | RemoteLayout、Experiment |
| [RemoteGridSlot](Erdos66/RemoteGridSlot.lean) | [`slot`](Erdos66/RemoteGridSlot.lean#L94) | RemoteParts |
| [RemoteGridLower](Erdos66/RemoteGridLower.lean) | [`cost_count`](Erdos66/RemoteGridLower.lean#L81)、[`cost_product`](Erdos66/RemoteGridLower.lean#L87) | RemoteGridSlot |
| [RemoteGridTop](Erdos66/RemoteGridTop.lean) | [`checked_top`](Erdos66/RemoteGridTop.lean#L48)、[`Frame.complete`](Erdos66/RemoteGridTop.lean#L77) | RemoteGridLower |
| [RemoteDyadic](Erdos66/RemoteDyadic.lean) | [`band_member`](Erdos66/RemoteDyadic.lean#L114) | RemoteGridTop、ExperimentProb |
| [RemoteEnlarge](Erdos66/RemoteEnlarge.lean) | [`Frame.positioned`](Erdos66/RemoteEnlarge.lean#L68) | RemoteDyadic |
| [RemoteNetwork](Erdos66/RemoteNetwork.lean) | [`network_left`](Erdos66/RemoteNetwork.lean#L100)、[`network_right`](Erdos66/RemoteNetwork.lean#L110) | RemoteDyadic |
| [AlgebraSampling](Erdos66/AlgebraSampling.lean) | [`label_sample`](Erdos66/AlgebraSampling.lean#L55) | RemoteDyadic |

## §7.2 和附录 A.3　远端统一门槛与全体目标

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [RemoteTiny](Erdos66/RemoteTiny.lean) | [`tiny_conv_le`](Erdos66/RemoteTiny.lean#L121) | RemoteAggregate、Blocks |
| [RemoteTail](Erdos66/RemoteTail.lean) | [`stage_tail`](Erdos66/RemoteTail.lean#L71) | RemoteTiny |
| [RemoteExponents](Erdos66/RemoteExponents.lean) | [`cost_le`](Erdos66/RemoteExponents.lean#L109)、[`probability_le`](Erdos66/RemoteExponents.lean#L125) | RemoteTail |
| [RemoteStage](Erdos66/RemoteStage.lean) | [`stage_exponential`](Erdos66/RemoteStage.lean#L28)、[`far_stage_good`](Erdos66/RemoteStage.lean#L64) | RemoteExponents |
| [RemoteScale](Erdos66/RemoteScale.lean) | [`coarse_loss`](Erdos66/RemoteScale.lean#L81)、[`fine_loss`](Erdos66/RemoteScale.lean#L94) | RemoteStage |
| [RemoteLayout](Erdos66/RemoteLayout.lean) | [`far`](Erdos66/RemoteLayout.lean#L114) | RemoteAssembly |
| [RemoteSize](Erdos66/RemoteSize.lean) | [`cutoff_before`](Erdos66/RemoteSize.lean#L85) | RemoteNetwork |
| [RemoteSeparation](Erdos66/RemoteSeparation.lean) | [`earlier_free`](Erdos66/RemoteSeparation.lean#L37)、[`top_gap`](Erdos66/RemoteSeparation.lean#L66) | RemoteSize |
| [AlgebraFarScale](Erdos66/AlgebraFarScale.lean) | [`frame_scale`](Erdos66/AlgebraFarScale.lean#L122) | RemoteGridTop、ExperimentProb、RemoteScale |
| [RemoteLowest](Erdos66/RemoteLowest.lean) | [`lowest_right`](Erdos66/RemoteLowest.lean#L84) | RemoteSeparation、AlgebraFarScale |
| [RemoteExperiment](Erdos66/RemoteExperiment.lean) | [`stageLayout`](Erdos66/RemoteExperiment.lean#L57) | RemoteEnlarge、RemoteLowest、AlgebraSampling |
| [RemoteFar](Erdos66/RemoteFar.lean) | [`far_at`](Erdos66/RemoteFar.lean#L21)、[`far`](Erdos66/RemoteFar.lean#L34) | RemoteExperiment、StageErrors |

## §8 和附录 A.4　离散卷积、有限实验与紧致性

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Arcsine](Erdos66/Arcsine.lean) | [`convolution`](Erdos66/Arcsine.lean#L63)、[`central_mass`](Erdos66/Arcsine.lean#L158) | — |
| [Ideal](Erdos66/Ideal.lean) | [`ideal_fixed_lower`](Erdos66/Ideal.lean#L95)、[`tendsto_ideal`](Erdos66/Ideal.lean#L127) | Arcsine、Counting |
| [Blocks](Erdos66/Blocks.lean) | [`conv_memWeight`](Erdos66/Blocks.lean#L22)、[`full_tail_identity`](Erdos66/Blocks.lean#L88) | Ideal |
| [Endpoint](Erdos66/Endpoint.lean) | [`ideal_pair_uniform`](Erdos66/Endpoint.lean#L51) | Blocks |
| [FullTail](Erdos66/FullTail.lean) | [`exists_stage`](Erdos66/FullTail.lean#L59)、[`ordered_limit_of_stage_estimates`](Erdos66/FullTail.lean#L97) | Endpoint |
| [Compact](Erdos66/Compact.lean) | [`prefix_compactness`](Erdos66/Compact.lean#L43)、[`ordered_limit_of_finite_experiments`](Erdos66/Compact.lean#L88) | FullTail、Bernoulli |
| [StageErrors](Erdos66/StageErrors.lean) | [`union`](Erdos66/StageErrors.lean#L64) | ExperimentNear |
| [ExperimentLimit](Erdos66/ExperimentLimit.lean) | [`all_errors`](Erdos66/ExperimentLimit.lean#L17)、[`limit`](Erdos66/ExperimentLimit.lean#L35) | StageErrors |

## 定理 1、原问题与独立陈述核对

| 文件 | 关键声明 | 直接导入 |
|---|---|---|
| [Erdos66](Erdos66.lean) | [`prescribed_ordered`](Erdos66.lean#L20)、[`erdos_66_expanded`](Erdos66.lean#L60) | AlgebraSymmetry、Construction、Conventions、RemoteFar |
| [Verify](Verify.lean) | [#print axioms](Verify.lean#L57) | FormalConjectures.ErdosProblems.66 |
| [StatementCheck](StatementCheck.lean) | [四个原始类型](StatementCheck.lean#L9) | — |
| [Indicator](FormalConjecturesForMathlib/Algebra/Group/Indicator.lean) | `Set.indicatorOne` | — |
| [Convolution](FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean) | `AdditiveCombinatorics.sumRep`、`sumRep_def` | Indicator |
| [66](FormalConjectures/ErdosProblems/66.lean) | [`sumRep_eq_ncard`](FormalConjectures/ErdosProblems/66.lean#L39)、[`prescribed_sumRep`](FormalConjectures/ErdosProblems/66.lean#L44)、[`erdos_66`](FormalConjectures/ErdosProblems/66.lean#L52) | Convolution、Erdos66 |
