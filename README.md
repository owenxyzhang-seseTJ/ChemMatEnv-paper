# ChemMatEnv-paper

**环化材 · 顶刊论文工坊　1.0.0**

给擅长独立推理的通用人工智能使用。任务可以从一张图、一个反常现象或一段初稿开始。作者决定写什么，模型自己判断最值得追问的科学问题，选择论证方法、材料和表达。

[写作入口](skills/ChemMatEnv-paper/SKILL.md) · [摘要与引言](skills/ChemMatEnv-paper/references/abstract-introduction.md) · [完整英文示例](skills/ChemMatEnv-paper/references/pulse-example.md) · [更多能力](docs/详细介绍.md)

## 一条结果可以怎样改变问题

乙烯中的两个碳原子一同离开铜电极。它们能相隔多久到达？

在[虚构的同位素脉冲案例](skills/ChemMatEnv-paper/references/pulse-example.md)中，分时送入两种标记的 CO，仍能生成含两种碳同位素的乙烯。只看产物，气体混合也能解释这个现象。加入示踪和更换电极的对照后，论文可以讨论铜电极上暂存的活性碳，以及如何用它的存留时间安排串联反应器的进料。机制和前景都来自同一个科学问题。

## 写好 Abstract 和 Introduction

**摘要**要让只读这一段的人理解，什么问题得到了怎样的新答案，哪项观察最能说明新机制或新设计的价值，这个答案让其他人能做什么。

**引言不超过 4 个自然段。** 让文献、反常结果或相互竞争的解释带出科学问题，让新理念的来由和价值自然显现。能用两段讲透，就写两段。前景可以来自另一类材料、另一种操作方式或一个刚刚有办法检验的预测。

![从同位素实验看摘要和引言各自解决的问题](docs/flowchart.svg)

## 直接使用

> 用 $ChemMatEnv-paper 根据这三张图写英文 abs 和 intro。找出能改变同行判断的科学问题，突出真正的新机制或新设计理念，以及它打开的研究方向。只给正文。

> 保留我的主线和语气，把这六段引言改写为自然连贯的短引言。保留关键先例和对应引文。

> 读一下这组对照。假如最常见的解释成立，哪条结果最难解释？据此改写摘要，并给出最有意义的下一步预测。

[十个专业角色](agents)可按需提供不同视角。单个模型可以独立完成任务。故事笔记、期刊核对、文献检索、审稿轮次和交付形式都由任务决定。正文默认英文，交流默认中文。

## 安装

从 GitHub 下载 [main 源码包](https://github.com/owenxyzhang-seseTJ/ChemMatEnv-paper/archive/refs/heads/main.zip) 或克隆仓库。根目录随附的 `ChemMatEnv-paper-v0.2.0.zip` 是历史版本。

```bash
git clone https://github.com/owenxyzhang-seseTJ/ChemMatEnv-paper.git
```

- **Codex、Claude Code、ZCode**　通过插件管理器导入仓库根目录，其中含各平台插件清单。
- **Agent Skills**　把 [skills/ChemMatEnv-paper](skills/ChemMatEnv-paper) 整个目录放到宿主的技能目录。共享技能目录可使用以下命令链接新安装。

```bash
mkdir -p ~/.agents/skills
ln -s "$PWD/ChemMatEnv-paper/skills/ChemMatEnv-paper" ~/.agents/skills/ChemMatEnv-paper
```

## 自选工具

在仓库根目录运行以下命令，可以查看 Markdown 引言的段数和各段开头。识别 `#` 标题及其下属标题，空行分段。无标题时传入单独的引言片段并加 `--fragment`。工具只读，写作时无需运行。

```bash
python3 tools/count_intro.py skills/ChemMatEnv-paper/references/pulse-example.md
```

[MIT License](LICENSE)
