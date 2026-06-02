# Lex Fridman Podcast #447：Cursor 团队访谈 — 中文人物骨架整理

> **视频**: [Cursor Team: Future of Programming with AI](https://www.youtube.com/watch?v=oFfVt3S51T4)  
> **时长**: 约 2 小时 29 分 · **期号**: Lex Fridman Podcast #447  
> **嘉宾**: Michael Truell、Sualeh Asif、Arvid Lunnemark、Aman Sanger（Cursor 四位联合创始人）  
> **主持**: Lex Fridman  
> **Transcript 来源**: [lexfridman.com/cursor-team-transcript](https://lexfridman.com/cursor-team-transcript/)  
> **整理时间**: 2026-06-02

---

## 节目总览

这是一场**极度技术向**的长谈，远超「介绍一个编辑器」：从 VS Code Fork、Tab 补全、Speculative Edits、Apply 模型、Priompt、Shadow Workspace、代码库索引（Merkle Tree）、Agent、合成数据、Scaling Laws，一直聊到编程的未来形态。

**Cursor 团队共同主张的主线**：

1. 模型会持续变强 → 编程环境必须重做，插件不够  
2. 人类应长期握方向盘（control + speed + agency）  
3. 产品 = UX + 自研模型 + 上下文引擎，三者同团队迭代  
4. 「快就是 fun」是产品筛选标准  

---

## Michael Truell（CEO · 产品愿景与战略）

### 核心洞察

- **代码编辑器本质是「造软件的地方」**，长期等于「编辑形式化编程语言」；未来 10 年「编辑器是什么」会大变。
- **Copilot 与 GPT-4 是两个「顿悟时刻」**：Scaling Laws 让进步可预测；Copilot 证明 LM 可做消费级产品；GPT-4 让「整个编程都会流经这些模型」变得具体。
- **Fork VS Code 是 self-evident 的决定**：模型能力会持续跃升，「如何构建软件」会根本改变；做插件会被现有编辑器 API **锁死**，无法做最有用的东西。
- **Cursor 当下擅长两件事**：① 肩后同事式预测（下一处 edit、下一 jump）；② 有时人类跳在 AI 前面，用指令驱动代码生成。
- **Benchmark 有双重失真**：真实编程 messy、规格模糊；公开 benchmark（如 SWE-Bench）还有**训练污染**问题——模型可 hallucinate 正确文件路径。
- **定性评估不可少**：内部人类试用 + private eval 与 public benchmark 并用；「vibe check」是真实信号。
- **o1 尚未融入默认体验**：已接入供试用，但还没找到「每小时都会伸手用」的编辑器集成方式；不 streaming 是巨大 UX 障碍。

### 观点

- 计算机编程的魔力在于**极低门槛的迭代速度**——你 + 电脑就能快速造东西，这在其他学科很少见。
- 与 Copilot 竞争：**停止创新就会输**；这个领域 ceiling 极高，3–4 年后最好的产品会让今天的产品显得过时；品牌/护城河 rhetoric 不如持续产品创新。
- **编程未来：程序员长期握方向盘**，强调 speed、agency、control；反对把软件构建降格成 Slack 里对「工程部」发指令的 isolated text box——那会放弃大量关键微决策。
- **工程不是「spec 写完了工程师只负责实现」**；最好玩的工程充满 trade-off（速度/成本/可靠性等）和无数 micro-decisions。
- **正式验证（formal verification）** 有吸引力，但 spec 本身难写、难覆盖「spec 语言说不清的关切」——可替代单元测试，但难成为唯一答案。
- **Bug 检测模型是 AI 写更多代码的前提**：generate 之外必须 verify，否则 AI 产出规模越大越不可控。
- **隐藏 chain-of-thought 的动机（推测）**：可能为防止 distillation——CoT 与 logprobs 都是高价值训练信号，API 曾收回 logprobs 或同理。
- **对年轻程序员**：2012 年的编程充满 cruft；今天「乐趣浓度」更高——**现在是造软件最exciting 的时代**；技能会变化：taste/creativity 被放大，boilerplate 编辑权重下降。

### 技术分享（参与/总结）

- 概括 Cursor 双核能力：**next change prediction** + **instruction → code**。
- 指出 SWE-Bench 等 agent benchmark 的 contamination：不给 codebase context 也能 hallucinate 对的路径/函数名。
- 与团队一起定义「AI 编程 = 人类在环的高带宽协作系统」，而非纯 autonomous coding。

### 未来预测

- **编辑器形态会变**：或可「上下滑动抽象层级」——用 pseudocode 浏览/编辑代码库，改动下沉到形式化代码；gesture 任意逻辑组件。
- **部分任务可 chatbot 式委派**（well-specified bug），但**不是大多数编程**。
- **编程会更有趣**，而非更悲观的「程序员失业叙事」；careful typing 重要性略降，judgment/taste 重要性升。
- **o1 / test-time compute**：仍在早期 innings；与 pre-training scaling 会并行推进。
- **3–4 年内**：最好产品 vs 今天 = 代际差距；startup 仍有机会靠「更好产品」击败 incumbent。

---

## Sualeh Asif（产品直觉 · 系统规模 · RL/索引）

### 核心洞察

- **Scaling Laws = bigger AND predictably better**（不只是大，是可预测地好）。
- **Copilot 是被低估的第一款 LM 消费产品**；错了也能立刻再敲一个字符纠正。
- **做 Cursor 是为自己做**：模型明显变强，Copilot 体验却长期 stagnant——「ceiling 在升高，产品却不长」。
- **Tab 的抽象目标：zero-entropy edits**——意图已表达完、剩余 keystroke 只是低信息熵劳动，应被 Tab 消掉。
- **Apply 不是确定性算法**——业界以为能 deterministic merge，实际失败率极高（Aman 补：≥40%）。
- **Diff 是 verification 问题**：模型越聪明，单次改动越大，人类 review 负担越重——必须帮人类「只看重要部分」。
- **Real coding ≠ interview coding**：人类说半 broken English、「照上次做的来」、上下文依赖强；benchmark 过度 well-specified。
- **RL + pass@k**：单次采样一般，采 10 次命中概率高很多；Tab RL 利用这一统计现象选人类更喜欢的 suggestion。
- **Merkle Tree 同步**：文件/文件夹递归 hash，只比对根 hash；不一致才向下 reconcile——避免每 minute 扫全库打爆 WiFi 和 DB。
- **索引瓶颈在 embedding 成本**，非向量库存储；同公司第 n 个用户可复用 chunk hash 的 embedding cache，且**服务端不存源码**。
- **本地索引对大厂代码库不现实**：不是「电脑弱」，是**代码库太大**；80%+ 用户在 Windows 非顶配机器。
- **隐私隐忧**：ASL-3/4 级模型可能要求 monitor 全部 prompt——合理但「全世界信息过三家模型商」很可怕。

### 观点

- 竞争维度是 **programmer capabilities**，不是 feature checklist；新模型（O1、更长 context 等）出来就要试 crazy ideas，10% 成产品。
- **UI 设计师与训练模型的人坐 18 英尺内**（常常同一人）才能做出不可能的组合。
- **Fast is fun**（与 Arvid 共识）；speculation 是当代 ML 系统常见模式（CPU、DB 都有）。
- **Dangerous code 注释**：Aesthetically 不喜欢，但对模型和人类「别忘这行能炸服」有效；与 Arvid 学来的工程习惯。
- **Bug 检测要先抓 stupid bugs**（off-by-one、注释写 `<` 代码写 `>`），再逐步更难。
- **Branching 是 multiverse 必需品**：DB（PlanetScale WAL branch）、文件系统、turbopuffer 都可能要 branch，Agent 在分支上测试。
- **AWS 赢因为 reliable**：UI 烂但「能 work；出问题多半是你自己的问题」。
- **Scaling 花 $10T？先买 GPU**——研究人员会决定 pre-train 大模型还是小模型；但 Aman/Arvid 认为也受 idea 和工程人才限制。
- **Field's Medal**：2030 左右 AI 可能拿；BSD、Hodge 等 open problems 连「路径长什么样」都不清楚；**可能 Field's Medal 早于 AGI**（Aman 同意）。
- **Team 里最爱 Tab 的人**：正是「下班还开 Cursor 写到凌晨 3 点」的 hardcore programmer——Tab 不是消灭编程，是**更高带宽传 intent**。

### 技术分享

- **Tab 内部竞赛**：「能让人连按多少次 Tab？」——跨行 jump、跨文件 jump、terminal command suggestion。
- **Diff UX 迭代史**：Google Docs 删除线 → 红高亮 → Option 键才预览 → 侧边 box（现版）；**不 intuitive 就扔**。
- **Prompt 不确定性消解**：输入时猜测应附加哪些文件（API 改动 → 建议 client/server 相关文件），基于 commit 历史。
- **Shadow Workspace / 后台 Agent** 与 **PlanetScale DB branching**、WAL 分支 API 的关联设想。
- **索引架构**：chunk → embed → 只存向量；Merkle 树 client-server 一致性；embedding cache keyed by chunk hash。
- **KV cache + 多路预测**：cache 小则可 speculative 更多候选；RL 在 100 个候选里挑人类更接受的。

### 未来预测

- **大规模迁移**（如 AsyncLocalStorage → context object）：给几个 example，AI 扫全库，遇到新 pattern 问人——**5 天变 10 分钟**。
- **编程 = 更高带宽 intent 通信**，不是更少思考。
- **中心化 AI 基础设施 + 监控** 与 **开放社会** 之间走钢丝；支持 homomorphic encryption 方向（Arvid 主谈，Sualeh 共鸣）。
- **2028–2030** AI 或人类-AI 获 Fields Medal。

---

## Arvid Lunnemark（UX/系统 · Shadow Workspace · Agent 哲学）

### 核心洞察

- **Fun 是 underrated 的产品标准**；很多实验做完发现不 fun 就 discard；**fast is fun**。
- **Copilot 错了也不糟**：再敲一个字符可能就对了——低摩擦纠错。
- **Cursor 优势 = full-stack 同团队**：UX、prompt/context、Tab 训练同一批人做，体验与模型 co-design。
- **Diff = verification problem**；现有 diff 算法无 intelligence，未来应由 model 指出「这段最该看」「这里可能 bug」。
- **Code review 体验可大幅优于 GitHub PR review**：LM 生成的代码不必照顾作者感受，可**完全围绕 reviewer** 设计；**文件顺序应由 model 引导**（逻辑先后，非字典序）。
- **Natural language 不会是主流编程方式**：pair programming 时有时说「implement this function」够了，有时必须抢键盘写 example——AI 同理；有时 drag/draw 比说话更有效。
- **Agent 很酷但 many things 还不够 useful**；接近 useful，well-specified bug fix（ reproduce → fix → verify）是理想 agent task。
- **很多编程价值在 iteration**：你要先看到 v1 才知道要什么——需要 instant feedback，不是 upfront 写尽 spec。
- **Shadow Workspace**：隐藏第二 Cursor 窗口 + LSP/lint 反馈，让模型在后台迭代；Linux 可用 FUSE 做 folder proxy；Mac/Windows 难（博客长文细讲）。
- **Apply 是 Cursor 里最慢环节**（~1–2s），团队「painfully aware」在优化。
- **Vibe benchmark**：定性 human eval 是真实信号。
- **Formal verification 未来**：函数级 spec + 证明；模型 suggest spec，人 review；**eventually whole codebase**（难，但方向 exciting）。
- **Homomorphic encryption for LM inference**：本地加密 prompt → 云端强算 → 解密回答；research stage，overhead 大，但可缓解「全世界 plaintext 流经少数节点」。
- **Local embedding 理想但难**：>80% Windows 用户、工程量大、模型越来越大 → 短期非重点。

### 观点

- **Agent 不会 takeover all programming**；迭代式、exploratory 工作仍需 tight human loop。
- **Background agent 场景**：PR 同时改 frontend/backend，你在写 frontend 时 backend agent 先跑——回来时已有初稿。
- **Replica 类 agent**（配环境、部署）cool，在 scope 内，但非当前 active focus。
- **Dangerous code 注释**（全大写 DANGEROUS ×10）：controversial，但对 today’s models 有效；partially for AI, partially for humans。
- **Formal verification 前**，在关键行标注 damage potential 是 pragmatic practice。
- **Money in product controversial**：按 bug 付费（找到才 $1）怕 honor system + 「谈钱不 fun」；tip 也有 dollar sign 问题；**share 好例子给朋友**是 natural 的「打赏」。
- **AWS**：hell to setup，但 trustworthy；「probably your problem」哲学。
- **Scaling = idea-limited**，但**有 compute 能跑更多 experiments**。
- **Press Tab ≠ 无脑按**：你在持续 inject intent——reject、改几个字符都是在 shape 产出。
- **Programming 未来 = 「你想做什么？」** 比「你怎么打字」更 central。

### 技术分享

- **Shadow Workspace 架构**（博客主题）：隐藏 Electron 窗口、LSP 协议、extension host 双跳、Protobuf/gRPC API；Rust analyzer 需写盘等 edge case。
- **Folder proxy / FUSE / macFUSE / NFS 分支**等「可运行性」工程 rabbit hole（博客细节）。
- **Diff UX 改进方向**：highlight 高信息区域、gray out 低 entropy 重复、model 标红可能 bug。
- **Cache warming**：用户打字时预热当前文件 KV cache，Enter 时 TTFT 大降。
- **Homomorphic encryption** 作为 local models 之外的 privacy 替代路径。

### 未来预测

- **Diff/verification UX** 将是产品差异化核心——模型越强，越需要 intelligent review，不是更大 diff 墙。
- **Programming = 多模态 + 多抽象层级**，NL 只是一通道。
- **5 天 migration → 10 分钟**（给 example + AI 扫全库 + 遇新 case 问人）。
- **Background agents + LSP/run feedback loop** 是 exciting near future（Shadow Workspace 方向）。
- **Fields Medal before Nobel**（数学是 isolated system + good reward signal）——个人 bet。

---

## Aman Sanger（ML 架构 · 模型 · 推理 · 训练）

### 核心洞察

- **AI 编程赛道 unique**：每年 model capability jump 解锁新 feature wave；**快几个月就差很多**；一年后的 Cursor 要让今天版 look obsolete。
- **Tab 技术栈**：小模型 + 超长 pre-fill + 短输出 → **MoE** 最合适；**Speculative Edits**（用原文件 chunk 当 draft，非小 draft model）+ **KV cache 复用** 是速度关键。
- **Code bits-per-byte 低于自然语言** → 大量 token 可预测 → Tab 目标是 eliminate **low entropy actions**。
- **Cursor = custom models ensemble + frontier models**；Tab、Apply 等任务专用模型可超 frontier on eval。
- **Frontier models 不擅长 diff**：line number、大文件 position tracking 常错 → **Apply 模型**负责把 rough sketch 贴进文件。
- **Speculative edits 机制**：原代码 chunk 并行 feed，模型大多 agree 原样输出，分歧处生成新 token，再 resume speculating——用户看到 faster full rewrite streaming。
- **Caching / cache warming / predict-next-tab**：用户打字时预热；若 predict accept 后下一 suggestion，可零延迟 Tab。
- **Attention 效率**：MHA → GQA/MQA/MLA（DeepSeek）压缩 KV；memory bandwidth bound 时影响生成速度；KV 小 → prompt 可更大、batch 更大。
- **Model routing 未 solved**：4o/Sonnet/o1 之间动态路由是 open research；判断「这题要不要 o1」本身可能需要 o1 级能力。
- **Pre-training distribution 决定能力形状**：GitHub 海量 → generation/QA 强；**next-edit prediction、bug finding** 数据少 → brittle，需 post-train/RL 迁移。
- **Bug finding naive prompt 极 poorly calibrated**——即使 o1；引入 synthetic bugs 训练 reverse model 是可行路径。
- **Synthetic data 三类**：① distillation ② 逆问题更易（insert bug > detect bug）③ verifiable domain（math/formal/tests）。
- **RLHF vs RLAIF vs 混合**：Tab 用 ~50–100 human examples nudge RM，非传统大规模 RLHF。
- **Verification easier than generation**（P≠NP 直觉）→ ranking/RLAIF 可行。
- **Scaling laws 多维**：不只 params/data，还有 inference compute、context length；可能为长 context 训 SSM 牺牲 training efficiency。
- **Distillation bullish**：Gemini 式 KL 蒸馏、over-train small model——在 data wall 下榨更多 signal/token。
- **Limiting factor 常是顶级工程人才**，不是纯 capital；Transformer = ideas + CUDA/kernel + 分布式工程。
- **Sonnet 当前 net best** coding model（consensus）；o1 reasoning 强但 intent understanding 不如 Sonnet；benchmark 分布内强、分布外 Sonnet 更稳。
- **Claude「变笨」可能非模型本身**：AWS Bedrock 量化/芯片 numerics 差异假说（非阴谋，是 ops 现实）。

### 观点

- Microsoft 做了很多好事，但**不适合像 startup 那样 push research ceiling**。
- **Code review sucks**——大量时间 grok 陌生代码，bug catch rate 一般；LM 时代可 redesign。
- **Programmers 可以 lazy**，但 intent insufficient 时要 clarify 或 show 5–6 候选让用户 pick。
- **Agent foreground vs background**：短 loop 本地；长 horizon、大改动 → remote sandbox，exact env reproduction 极难。
- **Local models**：coding 用户要 best，不是「够格就行」；MoE 总规模太大，MacBook 装不下。
- **o1 limitations**：不 stream、像 wall of text、v0 test-time compute——**尚未成为 hourly driver**。
- **Cursor vs Copilot+o1**：价值不在「快速集成新模型」，在 **custom models depth + thoughtful UX**。
- **Fields Medal**：IMO 路径更清晰（low-hanging fruit 多）；formal theorem proving 是 great domain；**可能 Fields Medal before AGI**。
- **Best programmers = 真正 love programming 的人**——Sad 了就要写代码；会钻细节；Tab 让他们更爽而非失业。

### 技术分享

- **Tab**：sparse MoE、speculative edits、KV cache、caching-aware prompt design。
- **Apply**：frontier 出 sketch → 专用 model merge；省 frontier tokens/latency；未来或 o1 plan → Sonnet apply → apply model 递归。
- **Speculative decoding vs speculative edits** 对比讲解（Lex 访谈核心 ML 段落）。
- **KV cache / TTFT / multi-query attention / MLA** 用户可见影响解释。
- **Pass@k + Tab RL** 与 reward +0.75/-0.25/0 哲学（与后续 Tab RL 博客呼应）。
- **Process RM + tree search** 作为 o1 竞品可能路径；hidden CoT 防 distillation（Michael 补充）。
- **Post-train codebase understanding**：continue pre-train repo + synthetic Q&A from code chunks。
- **Model routing、cache warming、predictive tab cache** 等产品级 inference 技巧。
- **Embedding cache by chunk hash**、不存源码的 privacy/scale 设计（与 Sualeh 互补）。

### 未来预测

- **Smarter models plan, dumber/faster models implement** 层级会持续（o1 → Sonnet → Apply）。
- **Test-time compute** 将与 pre-training scaling 并行；training for test-time compute 的 compute 或超越 pre-train。
- **Retrieval ceiling 远高于现状**——embedding/rerank 还会大幅进步。
- **Bug models + synthetic bugs** 是 near-term 可落地能力。
- **Distillation + inference-optimal training** 是突破 data wall 主路径之一。
- **AGI 之前可能先 Field's Medal**（formal math）；2028–2030 窗口（Sualeh bet）。
- **Homomorphic encryption** 若 overhead 降下来，impactful（支持 Arvid）。

---

## Lex Fridman（主持人 · 议题框架）

> Lex 本集主要做 **问题架构与跨域类比**，以下为他在对话中推动的核心议题（非嘉宾观点，但是理解节目结构的骨架）。

### 推动的关键议题

| 话题 | Lex 的角色 |
|---|---|
| 编辑器存在的意义 | 开场「big ridiculous question」 |
| Copilot 作为第一款 killer app | 友情完成句子的 intimacy 类比 |
| Fork vs 插件 | 替观众问「如何赢 Microsoft」 |
| Tab / diff / Apply | 追问 latency 直觉与 human 可读性 |
| GPT vs Claude | 「ridiculous question」逼出 candid 对比 |
| Benchmark vs 真实编程 | 持续追问 evaluation gap |
| Agent + 后台运行 | 联系 Replica、video editing 等非代码 automation |
| Dangerous code | 引出 Titanic 级单行代码风险 |
| Merkle tree / 本地 vs 云 | 替 privacy-conscious 观众追问 |
| o1 / hidden CoT / AI safety | 哲学与安全交叉 |
| Scaling laws / $10T | 思想实验逼 allocation 观点 |
| 程序员职业未来 | 代表「年轻人 scared」发问 |
| Engineering Genius manifesto | 结尾朗读 Cursor 愿景文 |

### Lex 的个人立场（节目中表达的）

- 编辑器应该 **fun**；Apply 慢 1–2 秒相对其他部分显得「不可接受」——说明其余极快。
- 愿意为好代码 **tip / 付费**（YouTube API 三函数完美生成例子）。
- 关注 **privacy、centralization、prompt monitoring** 风险。
- 认同 **上下滑动抽象栈** 的编程愿景。

---

## 交叉主题：四人共识 vs 分歧

### 共识

| 主题 | 共识内容 |
|---|---|
| Fork 必要性 | 插件无法支撑 AI-native 编辑体验 |
| 人类在环 | 长期 driver seat，非 pure chatbot engineering |
| 全栈迭代 | UX + prompt/context + training 同一团队 |
| Fast = fun | 速度是产品生死线 |
| Apply/diff 很难 | LLM 不擅长 line-level diff |
| Benchmark 不够 | 真实编程 messy + public benchmark 污染 |
| Agent 有限 | well-specified 任务适合；exploratory 编程不适合 pure agent |
| 编程变 fun | 对 love programming 的人是黄金时代 |
| Scaling 仍有效 | bigger predictably better，但多维（inference/context） |
| 隐私担忧 | 模型越强，越多 plaintext 集中 → 需 HE 等研究 |

### 分歧 / 张力

| 主题 | 不同声音 |
|---|---|
| Dangerous 注释 | Arvid 推；Sualeh aesthetic 不喜欢但承认 useful |
| 产品内付费/tip | Lex 想要；Arvid 怕 honor system + 不 fun |
| Formal verification | Arvid optimistic；Michael 质疑 spec 表达力；Aman 问 side effects/API |
| $10T 怎么花 | Sualeh 买 GPU；Arvid 多跑 experiments；Aman 人才/工程瓶颈 |
| Fields Medal 时间 | Sualeh ~2030；Aman 更 cautiously「路径不如 IMO clear」 |
| o1 价值 | 已接入但无人 claim「找到了 daily driver integration」 |

---

## 时间轴索引（便于回看视频）

| 时间 | 主题 |
|---|---|
| 0:00 | 介绍 |
| 0:59 | 编辑器是什么 |
| 3:09 | GitHub Copilot |
| 10:27 | 为何 Fork Cursor |
| 16:54 | Cursor Tab |
| 23:08 | Diff 界面与 verification |
| 31:20 | ML：MoE、Apply、Speculative Edits |
| 36:54 | GPT vs Claude |
| 43:28 | Prompt Design / Priompt |
| 50:54 | AI Agents |
| 1:04:51 | 后台运行 / Shadow Workspace |
| 1:09:31 | Debugging / Bug finding |
| 1:14:58 | Dangerous code |
| 1:26:09 | Branching（DB/FS） |
| 1:29:20 | 规模化挑战 / Merkle Tree |
| 1:43:32 | Context / Retrieval |
| 1:48:39 | OpenAI o1 |
| 2:00:01 | Synthetic data 三类 |
| 2:03:48 | RLHF vs RLAIF |
| 2:05:34 | AI 能否拿 Fields Medal |
| 2:08:17 | Scaling laws |
| 2:17:06 | 编程的未来 |

---

## 对「单图 Project 工具」的映射提示

> 本仓库定位：一张 KV/海报 = 一个 Project。以下为本集访谈中**可迁移**的思想：

| Cursor 访谈观点 | 单图工具映射 |
|---|---|
| Zero-entropy edits（Tab） | 意图已定、仅差执行的操作一键完成（改字号、换主色） |
| Apply 模型（sketch → 贴回） | 大模型出修改意图，小模型/图生图精确贴回画布 |
| Diff / verification problem | 大图改动不能让人逐像素 review；要高亮「真正改动的区域」 |
| 人类在环 + 高带宽 intent | 设计师持续 reject/accept/tweak，不是一次 prompt 交卷 |
| Iteration > upfront spec | 先出 v1 海报再 iter，而非写尽 brief 才生成 |
| Full-stack 同团队 | 画布 UX + prompt 编译 + 生图模型同一产品团队 |
| Merkle / 增量同步 | Project 内 brief/参考图/成稿版本增量同步 |
| Pass@k + RL | 一次出 5 张变体，选用信号训练「该不该出、出哪种」 |

---

## 参考链接

- YouTube: https://www.youtube.com/watch?v=oFfVt3S51T4  
- Transcript: https://lexfridman.com/cursor-team-transcript/  
- Cursor: https://cursor.com  
- Priompt（访谈提及）: https://github.com/anysphere/priompt  
