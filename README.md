# 先说思路 · Approach First

一个让 AI 助手**在动手前把关键选择说给你听**的技能。你用一句话纠正口径，它就不用交一整份算得对、却答错了问题的结果。

**同一句请求：**「找出上月退货最严重的门店，先说思路。」

| 只是停下来问（反例） | 把值得确认的事说出来 |
| --- | --- |
| “我会分析各店的退货数据，排个名。可以开始吗？” | “我建议按售出商品的退货率比较，这样不会因为店大就把它排在前面。如果你是要排售后人手，就该看受理门店每天处理多少单。你这次要解决哪件事？” |

> **你：** 我要排人手。
>
> **助手：** 那我按**受理门店**看每日退货单数和高峰日，不按原销售门店排。最后给你一张排班参考表。按这个口径开始算吗？

为什么值得多说这两句？假设退货都在售出当月由原店处理，且每单只退一件：甲店卖 1,000 件、退 40 件，乙店卖 100 件、退 10 件。**排处理量，甲在前；排退货率，乙在前（10% 对 4%）。** 这是示意，不是助手提前算出的业务结果。

**装好后试一句：** `先说思路。给客户写一封通知：设备交付从周三延到周五，其他条件不变。先别写正文。`

## 安装与调用

运行只需要 [SKILL.md](./SKILL.md)，不需要脚本、密钥或评测工具。从仓库下载 ZIP 并解压，或克隆仓库；将这个文件放进下表**任一**适用目录即可。项目路径从要使用技能的项目根目录算起。

| 客户端 | 个人安装目录 | 项目安装目录 | 在助手对话里输入 |
| --- | --- | --- | --- |
| DeepSeek Harness | `~/.dsh/skills/approach-first/` | `.dsh/skills/approach-first/` | `使用 approach-first，帮我改这封通知。` |
| Codex CLI / IDE | `~/.agents/skills/approach-first/` | `.agents/skills/approach-first/` | `$approach-first 帮我改这封通知。` |
| Claude Code | `~/.claude/skills/approach-first/` | `.claude/skills/approach-first/` | `/approach-first 帮我改这封通知。` |

<details>
<summary>macOS / Linux 复制命令，以及装好后怎样验收</summary>

在下载后能看到 `SKILL.md` 的目录中运行，按所用客户端选择目标；配置了 `DSH_HOME` 时会自动使用该路径。

```sh
dest="${DSH_HOME:-$HOME/.dsh}/skills/approach-first"
# dest="$HOME/.agents/skills/approach-first"  # Codex
# dest="$HOME/.claude/skills/approach-first"  # Claude Code
mkdir -p "$dest"
cp -i ./SKILL.md "$dest/SKILL.md"
```

同一个项目同时用 DSH 和 Codex，可只放一份到 `.agents/skills/approach-first/`。若未发现技能，检查最终路径是不是 `approach-first/SKILL.md`，而不是多套了一层解压目录，再开新会话。可参考 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills) · [Claude Code 技能文档](https://code.claude.com/docs/en/skills)。

**验收：** 发上面的延期通知请求。第一条回复应当说出一个你能纠正的选择，比如“先交代新日期，不替团队承诺赔偿”，而不是贴出整封通知。然后说“可以，先给草稿”：这次应该直接给草稿，不再请示，更不发送。

</details>

## 什么时候用

- **你要检查助手的做法**：用「先说思路」。默认说完就停；你可以改方向、只放行一部分，或明确说“说完直接做”。
- **你要别人挑战你的想法**：用 [grill-me](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/docs/productivity/grill-me.md) 一类访谈技能。这里不是让你先答一份问卷。
- **你已经知道要它怎么做**：直接委托，不必调用。它约定的是对话行为，不是审批系统，也不替代客户端权限。

## 怎样知道它有用

读完助手的第一段，你应当能接一句具体的纠正，例如“按受理日，不按销售日”。说“先读完再讲”，它应该拿读到的事实来讲；说“先讲怎么读，附件别开”，它就不该打开附件。**衡量标准不是助手有没有问‘可以吗’，而是你有没有机会及时改方向。**

[看完整对话：前置调研、一句样稿、局部授权与叫停](./docs/examples.md) · [看实际评测：无技能、发布版、本地新版的同题对照](./evals/README.md)
