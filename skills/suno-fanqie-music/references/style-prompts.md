# Suno Style、Exclude 与人声提示

在写 Style、排查生成偏差或设计多版本实验时读取本文件。

## 当前写法原则

Suno 从 v4.5 起可以理解更详细、更自然的 Style 描述；截至本项目 2026-07-19 核验时，官方已发布 v5.5。模型和界面会继续变化，因此：

- 把稳定的音乐意图写进 Skill。
- 用户问“当前/最新”时，重新核验 Suno 官方帮助页。
- 不把某个版本的时长、参数或按钮位置写成永久规则。

官方参考：

- Detailed Style Instructions: https://help.suno.com/en/articles/5782849
- Better Prompts in Lyrics: https://help.suno.com/en/articles/5782977
- Exclude: https://help.suno.com/en/articles/3161921
- Music Glossary: https://help.suno.com/en/articles/9010177

## Style 公式

用一到两句自然英文组织：

```text
[primary genre + optional secondary influence], [tempo/groove], [vocal DNA], [3-5 core instruments and texture]. [section energy arc], [emotional landing and use case].
```

优先包含：

1. 一个主风格，最多一个辅助风格。
2. BPM、速度词或律动；只有确实有帮助时才写精确 BPM。
3. 年龄感、性别、音域、音色、咬字、呼吸和表达方式。
4. 3-5 件核心乐器与稀疏/饱满质感。
5. Verse 到 Chorus、Bridge、Final Chorus 的能量变化。
6. 情绪最后落在哪里，不只堆“sad/emotional/bittersweet”。

## 正向描述优先

默认三栏成品的 Style 只写想要什么：

| 不想要 | 优先改写成 |
|---|---|
| 不要说唱 | `fully melodic sung vocal, clear sustained phrasing` |
| 不要炸场 | `restrained emotional dance groove, melody-forward chorus` |
| 不要编曲太满 | `sparse vocal-forward arrangement with generous space` |
| 不要假人声 | `clear diction, natural breathing, restrained phrasing` |
| 不要长前奏 | `brief intro, vocal enters within the opening section` |

当排错需要明确排除元素，或用户要求完整制作包时，单列 Suno Advanced Options 的 `Exclude`，不要把长串 `avoid...` 塞进 Style。

Exclude 示例：

```text
rap delivery, operatic vocals, harsh festival EDM drops, dense orchestration, excessive autotune, long instrumental intro
```

## 人声 DNA

使用：

```text
[age feel] + [gender/register] + [timbre] + [diction/breath] + [delivery/emotion]
```

不要写真实歌手名。用户点名歌手时，把请求翻译为可泛化特征，例如：

- 音域：low / mid / high register。
- 音色：warm, airy, bright, smoky, grainy, nasal, rounded。
- 咬字：clear diction, conversational articulation, softened consonants。
- 唱法：restrained storytelling, intimate crooning, controlled belt, slight crying edge。
- 呼吸：natural breathing, audible soft breaths, short phrase endings。

## 番茄高适配示例

### 女声现实伤感流行

```text
Chinese sentimental pop with a subtle folk influence, around 96 BPM, intimate young female mid-register vocal with clear diction, soft breath and a restrained crying edge. Warm piano, acoustic guitar, muted bass and light brushed drums keep the verses sparse; the chorus opens wider with supportive strings and a short backing-vocal response, ending in quiet acceptance rather than melodrama.
```

### 成熟女声苦情慢歌

```text
Classic Chinese sentimental pop ballad with restrained folk color, around 78 BPM, led by a mature female low-mid register vocal with clear diction, natural breath, a gently grainy tone and a controlled crying edge. Warm piano, fingerpicked acoustic guitar, soft erhu, brushed drums and rounded bass leave the verses intimate; the chorus opens wider without becoming theatrical, the bridge falls close to voice and piano, and the final chorus lands on exhausted acceptance.
```

苦情不等于从第一句哭到最后。主歌先写关系断裂后的动作与事实，副歌才说最难承认的话；Final Chorus 应有决定、承认或停止等待的变化。

### 男声草原民谣流行

```text
Chinese grassland folk-pop in a gently swaying 6/8 feel around 92 BPM, led by a warm mature male baritone with clear Mandarin diction, open vowels, natural long breaths and a lightly weathered grain. Morin khuur, acoustic guitar, frame drum, wooden flute and warm bass keep the verses grounded and spacious; the chorus opens across a wider register with restrained backing responses, and the final chorus settles into a generous homecoming glow rather than bombast.
```

草原题材先确定人物关系、回乡动作或牧区生活，再选地域乐器与开阔律动。不要用“蓝天、白云、雄鹰、骏马”替代故事；涉及具体民族、语言、服饰或仪式时，发布前请熟悉当地文化的人复核。

### 男声打工人亲情歌

```text
Grounded Chinese folk-pop ballad, around 86 BPM, warm weathered male baritone with conversational phrasing, natural breathing and clear consonants. Fingerpicked acoustic guitar, upright-style bass, soft piano and brushed snare support a close-mic verse; the chorus becomes fuller but remains plainspoken, with a brief harmonica answer and a homesick yet hopeful finish.
```

### 伤感 DJ / 车载版

```text
Melody-forward Chinese emotional dance-pop, around 126 BPM, soft expressive female vocal with clear sung phrasing. A warm bass pulse, clean electronic drums, restrained synth lead and piano motif build from a sparse verse into a repeatable chorus lift; keep the groove danceable but emotionally controlled, suitable for a short-video chorus without a festival-style drop.
```

### 怀旧老歌流行

```text
Chinese nostalgic pop ballad with a classic karaoke-friendly melody, around 92 BPM, mature warm vocal with steady diction and understated vibrato. Electric piano, clean guitar, soft strings and a simple live drum groove create clear verse-chorus contrast, landing on reflection and dignity rather than exaggerated sorrow.
```

## Lyrics 框里的提示

当前模型可以理解 Lyrics 框中的更多上下文，但默认仍保持歌词干净：

- 默认只用 `[Verse]`、`[Pre-Chorus]`、`[Chorus]`、`[Bridge]`、`[Outro]`。
- 用户明确要段落控制时，可加一两条短 cue，例如 `[Chorus - fuller, hook-forward]`。
- 不写长句制作说明，不在每个标签里重复声线与情绪，避免提示被唱出来。

## 三版本实验

设计 A/B/C 时，每版只改一个主轴：

- A：速度/律动与 Hook 进入时间。
- B：编曲空间与长线复听。
- C：声线或辅助风格的差异化探索。

保持歌词不变；每版写明“最该听的位置”和“失败信号”。
