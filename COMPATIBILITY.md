# Agent compatibility

> Last verified: 2026-07-19

“能使用 Markdown”不等于“能安装 Agent Skill”。本项目按以下四级描述兼容性：

1. **原生 Skill**：宿主能发现 `SKILL.md`、读取 frontmatter，并按需加载 `references/`。
2. **插件/市场安装**：宿主通过自己的插件清单安装同一个 Skill 目录。
3. **手动迁移**：只能把正文粘贴进系统提示词，把参考文件另行上传为知识库。
4. **未核验**：结构看起来兼容，但没有跑过目标宿主的实际安装。

## 当前兼容矩阵

| Agent / 宿主 | 兼容级别 | 当前结论 | 推荐入口 |
|---|---|---|---|
| Codex | 原生 Skill，已本地与公网安装验证 | `SKILL.md`、references、测试集与公网安装副本九个文件逐字节一致 | `npx skills add ismilewolf-eng/suno-fanqie-music` |
| Claude Code | 插件结构已准备，公网实装待测 | 仓库包含 `.claude-plugin/`；首次公开后仍需实装验收 | Claude plugin marketplace 或标准 Skill 安装器 |
| 腾讯 WorkBuddy 桌面端 | 原生本地 Skill 包 | 官方支持上传本地技能包，也兼容 OpenClaw 社区技能导入 | 上传 `dist/suno-fanqie-music-workbuddy.zip` |
| CodeBuddy Code / CLI | 原生 Skill + GitHub 插件市场 | 官方支持 `SKILL.md` 目录与 `.codebuddy-plugin/marketplace.json` | `/plugin marketplace add ismilewolf-eng/suno-fanqie-music` |
| WorkBuddy 企业版 | 原生企业 Skill 包 | 官方 `.zip` 结构要求 `SKILL.md + manifest.yaml`；本仓库已包含 | 企业 AI 资源管理后台上传 ZIP |
| OpenClaw / ArkClaw | 标准结构兼容，未实装 | 官方资料支持从 GitHub 或 Skill 目录加载 `SKILL.md` | 标准 Skill 安装流程 |
| 豆包 App / 豆包智能体 | **没有找到 GitHub Skill 原生安装证据** | 可以在产品提供的智能体配置表面手动重建，但不能称为直接安装本仓库 | 手动迁移指令与参考资料 |
| 火山方舟 Managed Agents / AgentKit | 原生 `SKILL.md` ZIP，当前包需适配 | 官方支持上传 Skill ZIP，但它们不是豆包 App，也不是 GitHub URL 一键安装；当前多文件引用应先编译成目标格式 | 控制台上传或 `CreateSkill` API |
| 仅提供模型 API 的 Agent | 需要开发者适配 | 模型 API 不会自动发现 GitHub Skill；需在自己的 Agent harness 中实现加载与路由 | 读取 frontmatter，按需注入正文与 references |

## WorkBuddy 安装

### 桌面端或企业版 ZIP

先构建可上传包：

```bash
python scripts/build_workbuddy_package.py
```

生成：

```text
dist/suno-fanqie-music-workbuddy.zip
```

压缩包内顶层是 `suno-fanqie-music/`，包含 `SKILL.md`、`manifest.yaml`、`references/`、测试集和展示元数据。然后在 WorkBuddy 的 Skill 市场或企业 Skill 管理界面选择上传本地技能包。

官方参考：

- [WorkBuddy 技能市场](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)
- [CodeBuddy CLI Skills](https://www.workbuddy.ai/docs/cli/skills)
- [企业 Skill 管理与 ZIP 结构](https://www.codebuddy.cn/docs/enterprise/adminguide/Skill%E7%AE%A1%E7%90%86)

### CodeBuddy GitHub 插件市场

仓库公开后，在 CodeBuddy CLI 中执行：

```text
/plugin marketplace add ismilewolf-eng/suno-fanqie-music
/plugin install suno-fanqie-music@suno-fanqie-music
```

官方要求 GitHub 仓库根目录存在 `.codebuddy-plugin/marketplace.json`；本仓库已经补齐。参考：[Plugin Marketplaces](https://www.workbuddy.ai/docs/cli/plugin-marketplaces)。

## 豆包怎么用

截至核验日期，豆包官方公开页面能证明用户可以创建和发布“智能体”，也允许在对话中上传文件，但没有找到“输入任意 GitHub 仓库 URL 后直接安装 `SKILL.md` 包”的官方说明。上传普通文件也不等于宿主会注册 Skill、读取 frontmatter、按需加载 references。因此发布页必须写：**不支持已证实的一键原生安装**。

如果豆包当前版本向你的账号开放自定义智能体、系统设定或文件知识库，可以手动迁移：

1. 把 `SKILL.md` 的目标、请求路由、输出合同、质量门和失败分支整理进智能体设定。
2. 把五个 `references/*.md` 作为知识文件上传或合并成一个知识文档。
3. 用 `test-prompts.json` 的 9 个案例逐条回归。
4. 重点检查默认三栏、局部诊断、真实歌手边界和当前规则核验。

这种方式会丢失标准 Skill 的渐进式加载与自动触发保证，属于“移植”，不是“安装”。豆包模型或火山引擎 API 本身也不会自动加载本仓库，需要开发者自己实现 SkillLoader。

豆包依据： [豆包用户协议](https://www.doubao.com/legal/terms)、[知识产权保护指引](https://www.doubao.com/legal/ip_protection_guideline)、[文件与模型改进 FAQ](https://www.doubao.com/legal/model_training_faq)。这些页面能证明对话、文件和智能体相关能力，但不能证明 GitHub Skill 安装能力。

### 火山方舟不是豆包 App

火山引擎旗下的开发者产品提供了更接近原生 Skill 的路径：Managed Agents 支持通过控制台或 `CreateSkill` 上传本地 Skill，AgentKit 也支持根目录含 `SKILL.md` 的 ZIP。它们与豆包 App 属于不同宿主，不能互相代称；而且官方路径是上传本地包或调用 API，不是输入 GitHub URL 一键安装。

当前 Skill 会从 `references/` 渐进加载资料，因此不能把现有 `SKILL.md` 单独压缩后就声称完整兼容；应先生成一个符合目标限制的单文件版，再用九条回归 Prompt 重测。官方参考：[Managed Agents Skills](https://www.volcengine.com/docs/82379/2553717?lang=zh)、[CreateSkill API](https://www.volcengine.com/docs/82379/2555979?lang=zh)、[AgentKit Skill](https://www.volcengine.com/docs/86681/2137204?lang=zh)。ArkClaw 另有 [GitHub Skill 安装示例](https://developer.volcengine.com/articles/7617093720071995435)，仍不等于豆包 App。

## 判断其他 Agent 能不能装

查看目标产品是否明确支持以下任一项：

- 扫描 `skills/<name>/SKILL.md`；
- 导入包含 `SKILL.md` 的本地目录或 ZIP；
- 兼容 Claude Code / OpenSkills / OpenClaw Skill；
- 插件清单能声明 `skills` 目录。

如果只有“知识库”“自定义提示词”“插件 API”三个入口，就只能迁移内容，不能称为原生安装。发布文档应把“已实测”“官方声明兼容”“结构推断兼容”分开写。
