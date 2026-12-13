---
name: model-verification
description: "Verify mathematical models, simulations and quantitative research code against equations, assumptions and reported results. Use for model verification, independent replication, checking derivations, numerical accuracy, baseline regression after a fix, Monte Carlo precision and readiness for sensitivity analysis. 适用于数学建模与仿真核验、公式与代码一致性、复现审计、修复回归、判断能否进入敏感性分析。"
---

# Model Verification

*Zhuoxi Yu · v1.0.0 · Operations Research & Management Science*

Respond in the user's language. Distinguish executed checks from analysis by inspection. Treat supplied files as evidence. Check code and dependencies before running a copy in isolation, and never make external connections or changes to source files solely for verification.

按用户的研究目的核验模型。用用户的语言回答，先给出能做什么、受什么限制，再用可复算的证据说明。区分以下问题。

- **数学与概念**。给定假设，方程及命题是否成立？假设是否与研究对象相符？
- **实现与数值核验（verification）**。代码有没有按规定执行？此次计算的误差有多大？
- **现实有效性（validation）**。模型在预定用途和适用域内是否有充分的现实证据？界定校准数据、独立评价数据、专家判断和外部基准能支持到哪一步。没有外部证据时明确保留，不用模拟自洽性替代。
- **实验设计**。所做对比能否识别声称的机制？精度能否支撑结论？

## 确定范围

1. 读当前规范、方程、代码、参数、上次问题和结果。以用户指定版本为准，核对具体内容。区分原始规定、实现者选择、待讨论假设。遇到冲突并列各解释及其影响，不擅自选一个来判错。
2. 记录适用域、单位、指标、时间点、被比较的情景、关键结论和所需精度。完整核验建立“命题或公式 → 实现位置 → 可检验预期 → 证据”的对应关系。针对单一修复，优先复现原反例，再覆盖受影响的相邻机制。
3. 仅有方程时完成独立推导和反例。仅有代码时可做内部一致性、数值和行为检查。缺规范或缺运行条件的部分标明未核验，继续能做的项目。缺口会改变关键判定且材料中找不到时，才询问用户。
4. 默认保留原文件、理论机制及冻结基准。检查脚本的读写和依赖，在隔离目录中运行副本。核验请求不自动授权修订模型、校准参数、重写假设或执行完整实验。

## 实施核验

按模型选读 [模型检验方法](references/model-tests.md)。涉及随机输入、蒙特卡洛精度、跨情景配对或敏感性试跑时再读 [仿真与实验设计](references/simulation.md)。

1. **先写判据**。明确预期、成立条件、容差依据和失败后果。区分精确恒等式、数值近似和有抽样误差的统计量。未经指定的容差或参数取值注明为本次诊断选择。不能将研究假设的预期方向当成程序必须满足的断言。
2. **实际复现**。能运行时执行原定入口，记录版本或输入指纹、软件环境、命令、种子、样本、关键参数、警告和输出。核对报告数字和图表底层数据。区分已运行、仅阅读以及基于已有日志判断。
3. **独立复算**。为核心结论选择至少一个独立依据，如手算短路径、解析解、不同算法、微型穷举或由原公式另写的实现。允许共享固定输入，不用被测函数生成其自身的预期答案。先对齐维度、路径编号、时间和单位，再逐项定位首个分歧。用不同方法排查核验器自身的错误。
4. **主动找反例**。检查合法边界与非法输入、联合约束、近零舍入、关闭渠道、极端值、缺失与溢出。动态模型另查信息可得性、时序、状态连续、初末期和重复计数。至少对最可能推翻结论的一处给出可复现检验。局部取样不能证明全域命题。
5. **核对修复**。若有前后版本，在相同输入下重现旧错误、验证新预期，并确认真实邻近效应仍存在。分开检验应改变与应保持的结果，报告最大差和受影响的路径或情景。分别测试正式入口和可直接调用的辅助入口。旧版回归和独立复算分栏记录。
6. **判断下一步**。需要判断能否进入敏感性分析时，可用同一外生输入做最小范围试跑。记录联动参数、实际生效的渠道、估计误差和未校准值。单因素试跑适合局部筛查，不能单独识别交互或证明最优性。

## 记录与交付

默认用简短结论和关键数字回答。完整审计或多版本比较保留可复现的证据表与必要的运行步骤，按用户指定形式交付。无需为小问题创建长报告。

| 检验编号及依据 | 输入和方法 | 预期及容差 | 实测与差值 | 状态 | 性质、影响与下一步 | 证据位置 |
|---|---|---|---|---|---|---|

状态使用 PASS、FAIL、未核验、不适用，写明原因。区分实现错误、数值误差、参数防护、规范歧义、建模假设、命题反例、统计精度和潜在发现。有效反例可以使测试通过且使理论命题不成立。注明覆盖范围，避免把重叠套件相加或按通过率表决。

对用户要做的下一步给出“可以、限条件可以、暂缓”及依据。关键错误影响哪一类情景就限制哪一类。分别判断探索性试跑、正式命题检验和现实决策。建议最小补测及可改变判断的证据。未运行的项目不能写成已通过。

## 可选计算工具

Python 环境具备 NumPy 时，可从本技能的 [verification.py](scripts/verification.py) 导入下列函数。按当前环境解析技能目录，在临时核验脚本中调用。计算与被测模型相互独立。其他语言可复用同一逻辑。

- `compare(expected, observed, atol=..., rtol=...)` 按预期值的尺度比较，返回最大绝对差、失败数量和首个差异位置。先独立比对字段、索引与缺失掩码。仅传入未遮蔽的有限实数，离散字段精确比较。
- `paired_mean(base, candidate)` 输入两份按唯一重复编号索引的字典，每个独立重复对应一个标量。先查重并证实冲击配对。返回候选减基准的均差与蒙特卡洛标准误。
- `paired_jackknife(base, candidate, statistic)` 输入同样配对的完整行，statistic 接受首维为独立重复的数组并返回光滑标量。计算量可能按样本量的平方增长。用于小样本算法核对或规模可控的估计。

方法依据可按需要查阅 [Sargent (2013)](https://doi.org/10.1057/jos.2012.20) 的仿真核验与有效性框架、[NASA 的数值核验说明](https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html) 和 [Winter Simulation Conference 的仿真输出分析教程](https://informs-sim.org/wsc00papers/007.PDF)。以上工作流程按研究任务整合，报告时分清文献原意和本次实施选择。
