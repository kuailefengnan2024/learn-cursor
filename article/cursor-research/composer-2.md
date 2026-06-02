# 推出 Composer 2

> 来源: https://cursor.com/cn/blog/composer-2
> 发布日期: 2026-03-19T00:00:00.000Z
> 作者: Cursor Team
> 摘要: Cursor is the best coding agent.

Composer 2 现已在 Cursor 中上线。

它具备前沿级的编程能力，定价为每百万输入 token 0.50、每百万输出token2.50，使其成为兼顾智能与成本的全新最优组合。我们还发布了一份关于其训练方式的[技术报告](https://arxiv.org/abs/2603.24477)。

![Composer 2 在 CursorBench 上的效率与质量](https://cursor.com/marketing-static/_next/image?url=https%3A%2F%2Fptht05hbb1ssoooe.public.blob.vercel-storage.com%2Fassets%2Fblog%2Fcomposer-2-scatter-r4.png&w=1920&q=70)



##前沿级编程智能


我们正在快速提升模型质量。Composer 2 在我们衡量的所有[基准测试](https://cursor.com/blog/cursorbench)上都取得了大幅提升，其中包括 Terminal-Bench 2.0<a id="fnref-1"></a>[1](#fn-1) 和 SWE-bench Multilingual：

![Composer 2 Terminal-Bench 2.0 结果](https://cursor.com/marketing-static/_next/image?url=https%3A%2F%2Fptht05hbb1ssoooe.public.blob.vercel-storage.com%2Fassets%2Fblog%2Fcomposer-2-terminal-bench-score-r9.png&w=1920&q=70)

 模型CursorBenchTerminal-Bench 2.0SWE-bench MultilingualComposer 261.361.773.7Composer 1.544.247.965.9Composer 138.040.056.9

这些质量提升来自我们首次进行的持续预训练运行，为进一步扩展强化学习奠定了更强的基础。

我们通过[强化学习](https://cursor.com/blog/self-summarization)训练 Composer 处理[长周期](https://cursor.com/blog/self-driving-codebases)编程任务的能力。Composer 2 能够解决需要数百个操作的高难度任务。

##试用 Composer 2


Composer 2 的定价为每百万输入 token 0.50、每百万输出token2.50。

此外，我们还提供了一个**智能水平相同但速度更快的变体**，定价为每百万输入 token 1.50、每百万输出token7.50，成本低于其他快速模型<a id="fnref-2"></a>[2](#fn-2)。我们将把快速版设为默认选项。完整详情请参见我们的[模型文档](https://cursor.com/docs/models/cursor-composer-2)。

![Composer 2 快速变体与其他模型相比的速度和成本](https://cursor.com/marketing-static/_next/image?url=https%3A%2F%2Fptht05hbb1ssoooe.public.blob.vercel-storage.com%2Fassets%2Fblog%2Fcomposer-speed-cost-r12.png&w=1920&q=70)



对于个人方案，Composer 用量属于[独立的用量池](https://cursor.com/docs/models-and-pricing#usage-pools)，并包含充足的使用额度。你今天就可以在 Cursor 中试用 Composer 2，或在我们的[新界面](https://cursor.com/glass)早期 alpha 版中体验。

---

<a id="fn-1"></a>
1. Terminal-Bench 2.0 是一项由 Laude Institute 维护的、面向终端使用场景的智能体评测基准。Anthropic 模型的分数使用 Claude Code harness，OpenAI 模型的分数使用 Simple Codex harness。我们的 Cursor 分数使用官方 [Harbor evaluation framework](https://github.com/laude-institute/harbor)（Terminal-Bench 2.0 的指定 harness）并在默认基准设置下计算得出。我们对每个模型-智能体组合运行了 5 次迭代，并报告平均值。有关该基准的更多详情，请参见官方 [Terminal Bench 网站](https://www.tbench.ai/)。对于 Composer 2 以外的其他模型，我们取 [官方排行榜](https://www.tbench.ai/leaderboard/terminal-bench/2.0)分数与在我们的基础设施中运行记录的分数两者中的较高值。[↩](#fnref-1)
<a id="fn-2"></a>
2. 所有模型的每秒 token 数（TPS）均来自 2026 年 3 月 18 日的 Cursor 流量快照。Composer 和 GPT 模型的 token 大小相近。Anthropic 的 token 约小 15%，TPS 数值已做归一化处理以反映这一点。类似地，非 Anthropic 模型的输出 token 价格也按相同约 15% 的变化进行了缩放。速度可能会因 provider 容量以及随时间推移的改进而有所不同。[↩](#fnref-2)

分类： [研究](https://cursor.com/cn/blog/topic/research)

作者: Cursor Team
