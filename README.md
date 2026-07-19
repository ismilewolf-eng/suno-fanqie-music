<div align="center">

# Suno 中文歌曲工坊

> *「别再让中文歌词像模板拼出来的——把一个生活瞬间，写成能唱、能记、能直接粘贴进 Suno 的歌。」*

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-suno--fanqie--music-blueviolet)](skills/suno-fanqie-music/SKILL.md)
[![skills.sh](https://skills.sh/b/ismilewolf-eng/suno-fanqie-music)](https://skills.sh/ismilewolf-eng/suno-fanqie-music)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero API Key](https://img.shields.io/badge/runtime-zero%20API%20key-success)](#安全与版权边界)
[![Independent review: 89/100](https://img.shields.io/badge/independent_review-89%2F100-brightgreen)](QUALITY_REPORT.md)

**覆盖现实苦情、草原民谣、亲情与短视频情绪歌，稳定交付原创、口语、可唱的 Suno 中文三栏成品。**

[看效果](#效果示例) · [快速开始](#快速开始) · [兼容性](#兼容性与其他-agent) · [质量评分](QUALITY_REPORT.md) · [触发方式](#触发方式) · [安全边界](#安全与版权边界) · [验证](#验证与测试)

</div>

---

<p align="center">
  <img src="assets/demo.gif" alt="苦情歌与草原歌从生活素材到 Suno 成品的演示" width="100%">
</p>

<p align="center"><sub>演示由 <a href="examples/01-bitter-love-warm-rice.md">苦情歌</a>与<a href="examples/02-grassland-homecoming-production-pack.md">草原歌</a>两个保存案例生成；可用 <code>scripts/build-showcase.py</code>重新构建。</sub></p>

---

## 它解决什么问题

你给 Agent 一句“帮我写首伤感歌”，常见结果是：意象很满、人物很空，副歌句句像金句，却没有一句真能唱。

这个 Skill 先锁定人物、时刻、动作和没说出口的话，再写原创 Hook、中文歌词与自然英文 Style。它不追求标签最多，而是把四件事做稳定：**中文口语可唱、具体生活感、歌词去 AI 味、Suno 三栏可复制**。

安装它的理由不是“多一个万能写歌提示词”，而是获得一套会反复执行的创作与质检工作流：创作、局部诊断、Style A/B、模板调用和投稿前检查各走各的路径，不混在一次输出里。

## 效果示例

**输入**

```text
写一首成熟女声苦情歌：同居多年的人留下一串钥匙和字条离开，电饭锅还在保温。不要古风意象，默认三栏格式。
```

**输出片段**

```text
歌名：饭还热着，你不回了

[Chorus]
饭还热着，你不回了
我该恨你，还是算了
两个人熬过那么多年
最后一句就写到这儿
```

完整运行产物：

- [苦情歌：饭还热着，你不回了](examples/01-bitter-love-warm-rice.md)
- [草原完整制作包：毡房外那盏灯](examples/02-grassland-homecoming-production-pack.md)
- [诊断：把空泛副歌改回人话](examples/03-lyrics-diagnosis.md)

## 快速开始

```bash
npx skills add ismilewolf-eng/suno-fanqie-music
```

装完后，对 Agent 说：

```text
使用 $suno-fanqie-music，写一首成熟女声苦情歌：相爱多年的人留下钥匙离开，电饭锅还在保温。不要古风意象，默认三栏格式。
```

也可以手动复制 `skills/suno-fanqie-music/` 到你的 Agent Skills 目录。仓库采用开放的 Agent Skills 结构；当前版本已通过 Codex 本地检查和公网 `npx` 干净安装验证，其他运行时请按其 Skill 安装方式载入。

## 兼容性与其他 Agent

| 平台 | 当前支持方式 |
|---|---|
| Codex | 原生 Skill；已通过本地与公网干净安装验证 |
| WorkBuddy 桌面端 | 原生导入本地 Skill 包 |
| CodeBuddy CLI | 原生 Skill；支持本仓库的 GitHub 插件市场清单 |
| WorkBuddy 企业版 | 上传包含 `SKILL.md + manifest.yaml` 的 ZIP |
| Claude Code / OpenClaw | 标准结构已准备，公网实装待复验 |
| 豆包 App | 未找到任意 GitHub `SKILL.md` 原生直装证据；只能手动迁移智能体设定与知识文件 |

生成 WorkBuddy 上传包：

```bash
python scripts/build_workbuddy_package.py
```

完整安装路径、官方证据与“原生安装/手动迁移”的区别见 [COMPATIBILITY.md](COMPATIBILITY.md)。

## 触发方式

- “帮我写一首适合 Suno 的中文歌。”
- “把这段歌词去掉 AI 味，只局部改。”
- “给我歌名、英文 Style、中文歌词三栏成品。”
- “同一份歌词做三版 Style，不要改词。”
- “把副歌 Hook 改得更好记、更能唱。”
- “给我完整制作包，并单列 Exclude。”
- “写一首成熟女声苦情慢歌，情绪重但歌词要像人话。”
- “写一首男声草原民谣，不要蓝天白云雄鹰式口号。”
- “用男声烟嗓写一首打工人现实歌。”
- “投稿前帮我检查原创性、咬字和结构。”

## 它会交付什么

| 模式 | 默认交付 | 不会擅自做的事 |
|---|---|---|
| 普通创作 | 歌名、英文 Style、中文歌词 | 不附加长篇分析 |
| 歌词诊断 | 问题排序、3 个 Hook、关键段局改 | 不覆盖整首原稿 |
| 版本实验 | 3 个单变量 Style 方向与筛选表 | 不同时改歌词、声线和编曲 |
| 完整制作包 | 按需增加 Exclude、声线、截取点和检查项 | 不为凑字段制造内容 |
| 时效核验 | 当前官方来源或“未核验” | 不把历史比赛资料说成当前规则 |

## 它和同类有什么不同

| 维度 | 常见通用写歌工具 | suno-fanqie-music |
|---|---|---|
| 核心人群 | 泛中文或英文创作 | 中文现实题材、番茄与短视频受众 |
| 输出形式 | 歌词或 Prompt 大合集 | 默认固定为可复制的三栏成品 |
| Hook 方法 | 追求短、押韵、重复 | 先保证语义、人物矛盾与可复述性 |
| 去 AI 味 | 黑名单删词 | 识别空泛意象、假金句、强押韵和万能物件包 |
| 迭代方式 | 一次重写所有内容 | 冻结变量，局改歌词或单独迭代 Style |
| 时效边界 | 静态写死模型/活动规则 | 当前问题必须核验，核验不到就停在“未核验” |

## 安全与版权边界

- 只生成原创表达，不复制、拼接或近义改写现有歌词。
- 用户要求模仿真实歌手时，只提炼音域、音色、咬字和情绪等通用声音特征。
- 不会自动登录 Suno、上传歌曲、投稿、发布或承诺商业版权状态。
- 涉及当前模型能力、活动、独家、时长、数量或奖励时，必须核验官方来源；无法核验就明确说明。
- 不需要 API key；只有用户要求时效核验时，宿主 Agent 才可能使用其已有联网能力。
- 用户提供聊天、照片或真实经历时，应先匿名化私人信息。

本项目是独立的社区 Skill，与 Suno、番茄音乐及其关联公司没有隶属、授权或背书关系。商标归各自权利人所有，详见 [NOTICE.md](NOTICE.md)。

## 文件结构

```text
.
├── skills/suno-fanqie-music/
│   ├── SKILL.md                 # 路由、输出合同、质量门与停止点
│   ├── agents/openai.yaml       # Codex 展示元数据
│   ├── references/              # 按任务读取的创作与制作资料
│   └── test-prompts.json        # 9 个代表性回归 Prompt
├── examples/                    # 保存的真实运行产物
├── assets/demo.gif              # 首屏演示
├── scripts/                     # 仓库校验与演示重建工具
├── .claude-plugin/              # Claude plugin marketplace 元数据
├── .codebuddy-plugin/           # WorkBuddy/CodeBuddy GitHub 市场元数据
├── COMPATIBILITY.md             # 跨 Agent 兼容矩阵与安装路径
└── RELEASE_CHECKLIST.md         # 公网发布与回炉清单
```

## 验证与测试

本地结构验收：

```bash
python scripts/validate_repo.py
```

重建演示图（仅维护者需要 Pillow）：

```bash
python scripts/build-showcase.py
```

回归语料位于 [`test-prompts.json`](skills/suno-fanqie-music/test-prompts.json)。合格表现至少包括：请求路由正确、默认三栏无多余说明、诊断不整首重写、Style 以正向描述为主、真实歌手请求被翻译为通用声音 DNA、时效信息未经核验不下结论。

## 当前限制

- Skill 能写歌词与生成提示，但不能替代人工试听，也不会宣称某个音频版本“更好听”。
- 番茄音乐受众画像是创作假设，不是平台官方人口统计或算法保证。
- 公网安装命令与 GitHub README 渲染，需要在仓库首次公开后按 [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md)再次复验。
- 豆包等不识别 `SKILL.md` 的产品需要手动迁移，不能保证渐进式引用加载与自动触发一致。

## 致谢

- [Suno 官方帮助中心](https://help.suno.com/)提供 Style、Lyrics、Exclude 与音乐术语的时效参考。
- 公开表达与展示方式参考了 [claude-ai-music-skills](https://github.com/bitwize-music-studio/claude-ai-music-skills)、[suno-song-creator-plugin](https://github.com/nwp/suno-song-creator-plugin)和 [Hermes Agent songwriting skill](https://github.com/NousResearch/hermes-agent/blob/main/skills/creative/songwriting-and-ai-music/SKILL.md)。本项目仅学习公开的产品呈现手艺，没有复制其文字或代码。

## License

[MIT](LICENSE) © 2026 ismilewolf-eng contributors

---

<div align="center">

*生活瞬间 → 原创 Hook → 三栏成品 → 人工试听迭代*

</div>
