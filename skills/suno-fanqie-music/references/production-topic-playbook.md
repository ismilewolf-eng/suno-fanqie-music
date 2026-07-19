# Production And Topic Playbook

Use this reference when the request involves topic planning, trend adaptation, reusable GPT prompt templates, arrangement diagnosis, vocal selection, or production iteration.

## Quick Map

- `Seven-Step Pipeline`: production flow from topic to publishing.
- `Topic Sources`: turn life material, trends, or structural inspiration into original song angles.
- `Arrangement Check` and `Vocal Check`: diagnose Suno output quality and prompt fixes.
- `Iteration Rules`: decide when to locally edit, vary Style, vary voice, or regenerate.
- `Reusable Prompt Templates`: copyable GPT prompts for topic planning, lyric diagnosis, and three-version Style iteration.
- `Structural Learning Boundary`: keep inspiration structural and avoid copying existing songs.

## Seven-Step Pipeline

```text
1. Topic and audience
2. Lyrics and hook
3. Suno generation and variant screening
4. Vocal cleanup and voice selection
5. Arrangement adjustment
6. Mix/master guidance
7. Export, publish, and archive prompts/versions
```

Prioritize steps 1-3. Later polish cannot reliably rescue a weak topic or chorus.

## Topic Sources

Prefer one of these:

- A real-life moment with time, place, object, action, and an unsaid sentence.
- A current event translated into one ordinary person's emotion and scene.
- A proven song structure re-skinned with a fully original theme, cast, scenes, hook, lyrics, and melody direction.

For personal material, mine recent chats, photos, or a memorable stuck moment. Anonymize private details.

For trends, use:

```text
trend -> underlying emotion -> ordinary person's angle
```

Do not write an event summary. Write the person experiencing it.

## Arrangement Check

Require:

- Stable rhythm with 1-2 meaningful changes between verse and chorus.
- Clear dynamic contrast; chorus becomes materially fuller.
- Usually 3-5 core instruments, leaving room for the vocal.
- Vocal-forward space when lyrics enter.
- One sonic memory point: short riff, whistle, backing-vocal phrase, or signature tone.

If crowded, add:

```text
minimal arrangement, vocal-forward mix, spacious instrumentation
```

## Vocal Check

Require:

- Clear pronunciation, especially on the hook.
- Distinctive but theme-appropriate timbre.
- Emotion matched to the lyric.
- Natural breathing.
- Voice type matched to the genre and audience.

Describe voice as:

```text
age feel + gender + timbre + delivery/emotion
```

Do not name a real singer. Compare at least 3 voice variants when selection matters.

Useful prompt fixes:

```text
clear pronunciation, natural breathing, restrained phrasing
```

## Iteration Rules

1. Test the same lyric with 3 distinct Style prompts.
2. Test at least 3 voice variants for important songs.
3. Diagnose line length, abstraction, rhyme, hook, and language consistency before rewriting.
4. Prefer local edits. If two edit rounds do not improve the song, regenerate from a new narrative angle.
5. Keep prompt, lyric, generation, and revision records.

## Reusable Prompt Templates

Use these templates when the user needs repeatable prompts for topic planning, lyric diagnosis, or Suno Style iteration. In execute mode, fill the bracketed fields from the user's material. In template-text mode, preserve every placeholder. Keep Suno structure labels and Style prompts in English.

### 1. Topic Planning Template

```text
你是面向番茄音乐和 Suno 的中文歌曲选题策划。

任务：
基于我给你的【素材/热点/人群/情绪】，先做选题策划，不要直接写完整歌词。

输入：
- 平台：【番茄音乐 / 抖音短视频 / Suno / 其他】
- 目标听众：【年龄、身份、生活处境，例如 25-50 岁在外打工者】
- 原始素材：【真实经历、聊天记录摘要、照片描述、热点、故事梗概】
- 想触发的情绪：【遗憾 / 想家 / 心酸 / 释怀 / 怀旧 / 苦情 / 亲情】
- 偏好曲风或声线：【女声软甜伤感 / 男声烟嗓民谣 / DJ 伤感版 / 怀旧老歌风】
- 禁忌：【不要太文艺、不要古风堆词、不要说教、不要模仿真实歌手等】

请按以下结构输出：
1. 一句话定位：这首歌写给谁听，唱哪个具体时刻。
2. 普通人视角：把素材从事件总结改成一个人的时间、地点、物件、动作和没说出口的话。
3. 3 个可用歌名：优先“时间/数字 + 关系/事件/场景”，每个歌名说明爆点。
4. 爆点骨架：具体标题 + 可复述 Hook + 主歌场景 + 副歌直白情绪 + 声线记忆点。
5. 副歌 Hook 候选：给 5 句，至少覆盖直说型、动作型、反差型三种语义；短视频优先 6-8 字，但自然语义优先于机械字数。
6. 歌词写作 Brief：Verse、Pre-Chorus、Chorus、Bridge 分别写什么，不写完整歌词。
7. Suno 生成方向：给 3 个自然英文 Style 方向，每个包含速度/律动、3-5 件核心乐器、声线、段落动态和情绪落点；真正需要排除的元素另列一个共享 Exclude。

约束：
- 不复述热点本身，要写经历热点的人。
- 少写抽象情绪，多写可看见的生活细节。
- 不复制已有歌曲标题、歌词、旋律或只做同义词替换。
- 不复用示例 Hook、网络金句或“手机/车票/路灯/外套”万能物件包。
- 如果素材太空，请先补出一个具体人物和场景。
```

### 2. Lyrics Diagnosis Template

```text
你是番茄音乐和 Suno 中文歌词质检编辑。

任务：
诊断下面歌词的问题，优先做局部修改建议，不要默认整首重写。只有当主题、叙事角度或 Hook 根本不成立时，才建议重写方向。

输入：
- 平台目标：【番茄音乐 / 抖音短视频 / Suno】
- 目标听众：【例如旧爱难忘者、在外打工者、中年生活压力人群】
- 预期曲风/声线：【例如女声软甜伤感、男声烟嗓民谣、DJ 伤感版】
- 核心 Hook：【填写当前 Hook，如果没有请写“暂无”】
- 歌词：
【粘贴完整歌词，保留段落标签】

请按以下顺序检查：
1. 主题是否只讲一个故事或一种核心情绪。
2. 听众是否明确，情绪是否能打中具体人群。
3. 主歌是否有时间、地点、人物、物件、动作。
4. Hook 是否能复述、能代表本歌；短视频通常 6-8 字、普通歌曲通常 6-9 字，但不为字数牺牲自然语义。
5. 每行是否适合演唱：主歌通常 8-12 字，副歌通常 6-9 字；检查停顿、重音和呼吸，不机械截字。
6. 押韵是否服务意思，是否为了押韵写得生硬。
7. 是否有 AI 味：抽象空话、网文腔、过度排比、古风堆词、口号式表达。
8. Style 或声线是否能补救当前问题，还是必须先改歌词。

请按以下结构输出：
A. 总评：一句话说明最大问题和优先改哪里。
B. 问题清单：用“段落/原句/问题/建议”列出，不超过 8 条。
C. Hook 诊断：判断是否保留、缩短、换句或改变重复方式，并给 3 个语义真正不同的备选 Hook。
D. 局部改写示范：只改最关键的 1 个主歌段和 1 个副歌段。
E. Suno 提示词补救：给 2 条英文 Style 修正语，例如 hook-driven、vocal-forward mix、clear pronunciation。
F. 下一轮策略：如果再改一轮仍不满意，建议换哪个叙事角度重新生成。

约束：
- 不要把整首歌词全部重写。
- 不要直接模仿真实歌手或现有歌曲。
- 修改后仍保持中文口语化、接地气、适合番茄音乐复听。
```

### 3. Three-Version Style Iteration Template

```text
你是 Suno 歌曲制作迭代顾问。

任务：
基于同一首中文歌词，设计 3 个明显不同但都适合番茄音乐/Suno 的英文 Style 版本，用来测试编曲、声线和副歌记忆点。不要重写歌词，除非发现 Hook 无法成立。

输入：
- 歌名：【填写歌名】
- 一句话定位：【这首歌写给谁，唱哪个具体时刻】
- 目标平台：【番茄音乐 / 抖音 / Suno】
- 目标听众：【年龄、身份、情绪需求】
- 当前 Hook：【填写当前 Hook；没有写“暂无”】
- 歌词：
【粘贴完整歌词】
- 已知问题：【副歌不抓耳 / 编曲太满 / 人声不真 / 咬字不清 / 情绪太平 / 其他】

请输出 3 个版本：

版本 A：短视频抓耳版
- 目标：Hook 早出现，副歌更洗脑，适合 15-30 秒截取。
- Style：自然英文，一到两句，包含 genre、tempo/groove、vocal、3-5 instruments、arrangement arc 和 emotional landing。
- 最该听的位置：说明应重点比较哪一句 Hook 或哪一段副歌。

版本 B：番茄长线复听版
- 目标：情绪更稳，主歌叙事清楚，副歌耐听不吵。
- Style：自然英文，一到两句，包含 genre、tempo/groove、vocal、3-5 instruments、arrangement arc 和 emotional landing。
- 最该听的位置：说明应重点比较人声、咬字或段落动态。

版本 C：差异化探索版
- 目标：在不偏离主题的前提下换一个声线或编曲方向，测试作品上限。
- Style：自然英文，一到两句，包含 genre、tempo/groove、vocal、3-5 instruments、arrangement arc 和 emotional landing。
- 最该听的位置：说明应重点比较记忆点、辨识度或情绪反差。

最后给一个筛选表：
- 版本名
- 适合场景
- 风险
- 通过标准
- 如果失败，下一步怎么改

约束：
- 3 个版本必须有明确差异，不能只是换几个形容词。
- Style 以正向描述为主；真正需要排除的内容另列一个共享 Exclude，不在每版堆长串 avoid。
- 不要使用真实歌手名。
- 编曲优先 3-5 件核心乐器，给人声留空间。
- 如果歌词本身太弱，先指出必须改 Hook 或叙事角度，再给 Style。
```

## Structural Learning Boundary

It is acceptable to analyze hook length/repetition, verse scene type, chorus lift, and bridge function. Never copy existing lyrics, melody, title, or lightly replace words. Learn the framework and write new content.
