# 第一梯队 · 核心必读

[返回阅读计划](../../README.md) · 7 篇

先一起读前两篇，再分工。做模型对比的同学读 VideoCoS 和 PhysVideo，设计物理实验的同学读 PhysResponse、PhysQ2QBench 和 Principia。

| 论文 | 来源 | 全文 | 阅读重点 |
| --- | --- | --- | --- |
| [MoReGen](https://arxiv.org/abs/2512.04221) | CVPR 2026 | [PDF](https://arxiv.org/pdf/2512.04221) | 对照实验。用相同提示生成九类牛顿力学现象，对照 75 段真实实验的物体轨迹。 |
| [GAUGE](https://arxiv.org/abs/2608.05948) | arXiv 2026.08 | [PDF](https://arxiv.org/pdf/2608.05948) | 测量基准。用真实轨迹校准仿真引擎与视频模型。两组覆盖的任务不同，不能直接比较整体均分。 |
| [VideoCoS](https://arxiv.org/abs/2611.35375) | arXiv 2026.11 | [PDF](https://arxiv.org/pdf/2611.35375) | 对照实验。表 5 分列刚体和非刚体轨迹误差，可对照纯 Blender、原生视频和混合生成。 |
| [PhysResponse](https://arxiv.org/abs/2611.24419) | arXiv 2026.11 | [PDF](https://arxiv.org/pdf/2611.24419) | 控制变量。反演有效重力、摩擦和初速度，检查临界值两侧的事件是否都正确。 |
| [PhysVideo](https://arxiv.org/abs/2612.03471) | arXiv 2026.12 | [PDF](https://arxiv.org/pdf/2612.03471) | 误差归因。逐项对照要求值、仿真值和成片实测值，区分程序错误与重绘偏差。 |
| [PhysQ2QBench](https://arxiv.org/abs/2611.40807) | arXiv 2026.11 | [PDF](https://arxiv.org/pdf/2611.40807) | 分层评分。在同一场景检查定性事件、单物体数值规律及物体间关系，关注透视误差。 |
| [Principia](https://arxiv.org/abs/2609.04200) | arXiv 2026.09 | [PDF](https://arxiv.org/pdf/2609.04200) | 相对测量。用同一画面的成对物体减小尺度标定的影响，适合单摆与弹簧振子。 |

讨论目标是确定首批物理任务、对照模型和可测指标。
