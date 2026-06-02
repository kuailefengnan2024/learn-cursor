# Cursor 代码设计调研 → 单图 AI 出图工具

> 目标：调研 Cursor 的架构与工程设计，为**单张出图场景**（KV / 海报 / 广告图）搭建类 Cursor 的 AI 工具。  
> 核心类比：**Cursor 的一个代码库 = 我们的一张图（及其需求）**。

## 项目定位

不做复杂设计系统，只聚焦**单图交付**：

| 场景 | 示例 |
|---|---|
| KV | 活动主视觉、品牌 KV |
| 海报 | 促销海报、节日海报 |
| 广告图 | 信息流单图、Banner 单帧 |

### 核心类比：一图 = 一项目

```mermaid
flowchart LR
    subgraph Cursor["Cursor"]
        Repo["代码库 / Project"]
        Files["源文件、配置、历史"]
        Agent["Agent 读上下文 → 改代码"]
    end

    subgraph Ours["我们的工具"]
        ImgProject["单图 Project"]
        Assets["需求 brief、参考图、出图历史、当前成稿"]
        ImgAgent["Agent 读上下文 → 改图 / 重生"]
    end

    Repo ---|"类比"| ImgProject
    Files ---|"类比"| Assets
    Agent ---|"类比"| ImgAgent
```

| Cursor 概念 | 本工具对应（单图 Project） |
|---|---|
| **Project / 代码库** | 一张图对应的完整工作单元 |
| **Brief / 需求文档** | 尺寸、用途、文案、风格、品牌约束 |
| **源文件** | 当前成稿 + 各版本导出 |
| **参考资产** | 品牌 logo、参考风格图、素材包 |
| **出图历史** | prompt 版本、生成记录、用户选用/废弃 |
| **Tab 补全** | 局部重绘建议（改文案区、改 CTA 按钮等） |
| **Agent** | 「把标题改大」「换成春节红」「出 3 个横版方案」 |
| **Context Engine** | 检索该 Project 内的 brief、历史、参考图 |
| **Accept / Reject** | 选用 / 废弃某张成稿，驱动 RL 或偏好学习 |

一个 Project 的边界很清晰：**服务于同一条出图需求的所有上下文**，不跨项目共享（除非用户主动引用）。

## 架构概览（单图版）

```mermaid
flowchart TB
    subgraph Workspace["工作台"]
        Canvas["单图画布 + 版本时间线"]
    end

    subgraph Project["单图 Project"]
        Brief["需求 brief"]
        Refs["参考图 / 素材"]
        History["出图历史 + prompt 链"]
        Current["当前成稿"]
    end

    subgraph Orchestration["AI 编排"]
        Prompt["优先级上下文<br/>brief > 品牌约束 > 参考图 > 历史"]
        Agent["出图 Agent"]
    end

    subgraph Models["模型"]
        LLM["需求理解 / prompt 编译 LLM"]
        T2I["文生图 / 图生图"]
        RL["选用/废弃反馈"]
    end

    Canvas --> Project
    Agent --> Prompt
    Prompt --> Brief
    Prompt --> Refs
    Prompt --> History
    Agent --> LLM
    Agent --> T2I
    Canvas --> RL
```

## 目录结构

```
learn-cursor/
├── README.md
├── article/                        # 参考资料（尽量全文还原，非摘要）
│   ├── medium-how-cursor-actually-works.md   # Medium 全文
│   ├── lex-fridman-447-cursor-team-zh.md   # YouTube #447 中文人物骨架整理
│   ├── youtube-references.md
│   ├── cursor-research/            # Cursor 官方研究博客 22 篇全文
│   │   ├── INDEX.md
│   │   └── manifest.json
│   └── cursor-research-zh/
├── code/
│   └── fetch_articles.py           # 从 HTML prose 区块完整提取正文
└── tests/
```

## Inputs / Outputs

| 类型 | 内容 |
|---|---|
| **Inputs** | 外部参考链接、Cursor 官方博客全文、Medium 全文 |
| **Outputs** | 本地文章归档、单图 Project 模型设计、后续原型代码 |

## 参考资料

以下链接按用户提供顺序排列。**本地副本尽量还原原文，不是摘要。**

### 1. Medium — Cursor 架构深度分析

- **链接**: https://medium.com/data-science-collective/how-cursor-actually-works-c0702d5d91a9
- **本地全文**: [`article/medium-how-cursor-actually-works.md`](article/medium-how-cursor-actually-works.md)

### 2. Cursor 官方 — Composer 2.5

- **链接**: https://cursor.com/cn/blog/composer-2-5
- **本地全文**: [`article/cursor-research/composer-2-5.md`](article/cursor-research/composer-2-5.md)

### 3. YouTube 视频 — Lex Fridman #447

- **标题**: Cursor Team: Future of Programming with AI | Lex Fridman Podcast #447
- **链接**: https://www.youtube.com/watch?v=oFfVt3S51T4
- **中文人物骨架整理**: [`article/lex-fridman-447-cursor-team-zh.md`](article/lex-fridman-447-cursor-team-zh.md)（Michael / Sualeh / Arvid / Aman 各人洞察·观点·技术·预测）
- **索引说明**: [`article/youtube-references.md`](article/youtube-references.md)

### 4. Cursor 研究类文章索引

- **链接**: https://cursor.com/cn/blog/topic/research
- **本地全文**: [`article/cursor-research/`](article/cursor-research/)（22 篇，含图片链接与正文结构）
- **重新抓取**: `python code/fetch_articles.py`

### 5. Cursor 研究类文章索引（中文路径）

- **链接**: https://cursor.com/cn/blog/topic/%E7%A0%94%E7%A9%B6
- **状态**: 404，与 #4 相同；说明见 [`article/cursor-research-zh/`](article/cursor-research-zh/)

## Cursor → 单图工具 设计映射

| Cursor 模式 | 单图场景怎么用 |
|---|---|
| **Project 边界** | 一张 KV/海报/广告 = 一个 Project，brief + 成稿 + 历史闭环 |
| **Speculative Edits** | 图生图局部重绘：原图作 draft，只改文案区/主体/背景 |
| **Priority Context (Priompt)** | brief 硬性约束 > 品牌色/字体 > 参考图 > 历史尝试 |
| **Tab 补全** | 画布上选中区域 → 实时给出局部修改预览 |
| **Agent 工具链** | 改文案、换风格、出多尺寸、批量变体 |
| **Accept/Reject RL** | 选用/废弃成稿 → 优化「什么建议该弹、什么该静默」 |
| **Cloud Agent** | 后台并行出 3–5 个方案，用户回来选用 |

## 踩坑记录

| 问题 | 解法 |
|---|---|
| 早期归档只有摘要 | `fetch_articles.py` v2 从 `prose--blog` HTML 区块完整提取 |
| 相对路径链接无法点击 | `python code/fix_article_links.py` 将 `/blog/...` 转为 `https://cursor.com/...` |
| `/topic/研究` 404 | 使用 `/topic/research` |
| YouTube 无法静态抓取 | 使用 [Lex 官方 transcript](https://lexfridman.com/cursor-team-transcript/) 整理为 `lex-fridman-447-cursor-team-zh.md` |

## 下一步

1. 定义单图 Project 的最小数据结构（brief / refs / history / current）
2. 从 Cursor 文章中提取可迁移机制：上下文优先级、Speculative 局部编辑、反馈环
3. 在 `code/` 搭最小原型
