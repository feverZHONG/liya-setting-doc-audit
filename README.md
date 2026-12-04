# 外部设定成色鉴定 · 先判文体，再判质量

> 别人交来的设定文档、几十 MB 的 txt、号称「语料」「设定集」的东西，以及出版物、奖项、第三方分析报告——先验收再采信。

## 这是什么

一份材料可以写得漂亮，同时根本不是它自称的东西：90MB 的「设定」可能是运行日志；带三场示例加自评表的「设定」可能是作品雏形。**文体判错，后面全错。**

三条总纲：

1. **先判文体，再判质量**
2. **体量不等于内容**——报体量必须带有效内容口径，一路降：字节 → 字符 → 非空行 → 严格唯一 → 归一唯一
3. **第三方给的数字一律复算**，差异先怀疑解析口径，再怀疑版本

配套内容：

- 体量体检脚本 `scripts/corpus-profile.py`（纯标准库）：唯一率、归一唯一、最大单骨架聚类、`undefined` 类模板残留、高频重复行、可选年号分布
- 设定能不能装进上下文：先查模型窗口，按 1 token ≈ 1.5 汉字折算要灌几个满窗口
- 审原创人物设定：能不能进窗口 / 每条是否咬着判据 / 是否已经写成作品
- 出版物与奖项：颁发主体 → 官方口径 → 量级 → 口碑样本量 → 与用途的关系

## 目录

```
SKILL.md                     # 全流程
scripts/corpus-profile.py    # 体量体检（纯标准库）
```

## 怎么用

把本仓放进你的 skills 目录（目录名用 `setting-doc-audit`）：

```bash
git clone https://github.com/feverZHONG/liya-setting-doc-audit.git <你的数据根>/skills/setting-doc-audit
```

跑体检：

```bash
python3 scripts/corpus-profile.py <文件> --top 15          # 通用
python3 scripts/corpus-profile.py <文件> --era 永嘉 --top 15  # 古风分卷文本再加年号分布
```

依赖与更细的用法见 `SKILL.md`。

## 许可

- `scripts/` 下的代码：**MIT**（全文见 `LICENSE`）
- 文档（`SKILL.md`、`references/`、本 README 正文）：**CC BY 4.0**（全文见 `LICENSE-DOCS`）

## 姊妹仓库

- [liya-subtraction-skill](https://github.com/feverZHONG/liya-subtraction-skill)
- [liya-persona-authoring](https://github.com/feverZHONG/liya-persona-authoring)
- [liya-sillytavern-cards](https://github.com/feverZHONG/liya-sillytavern-cards)
- [liya-sillytavern-worldbook](https://github.com/feverZHONG/liya-sillytavern-worldbook)
- [liya-vision-recognition-traps](https://github.com/feverZHONG/liya-vision-recognition-traps)
- [liya-chat-game-referee](https://github.com/feverZHONG/liya-chat-game-referee)
- [liya-spy-game](https://github.com/feverZHONG/liya-spy-game)
- [liya-sea-turtle-soup](https://github.com/feverZHONG/liya-sea-turtle-soup)
- [liya-delegation-and-verification](https://github.com/feverZHONG/liya-delegation-and-verification)
- [liya-tavern-card-refinement](https://github.com/feverZHONG/liya-tavern-card-refinement)
- [liya-prose-quality-metrics](https://github.com/feverZHONG/liya-prose-quality-metrics)
- [liya-ruozhiba-wordbank](https://github.com/feverZHONG/liya-ruozhiba-wordbank)
- [liya-subtitle-proofreading](https://github.com/feverZHONG/liya-subtitle-proofreading)
- [liya-corpus-line-mining](https://github.com/feverZHONG/liya-corpus-line-mining)
- [liya-story-revision-plan](https://github.com/feverZHONG/liya-story-revision-plan)
- [liya-dev-workflow](https://github.com/feverZHONG/liya-dev-workflow)
- [liya-news-verification](https://github.com/feverZHONG/liya-news-verification)
- [liya-knowledge-persistence](https://github.com/feverZHONG/liya-knowledge-persistence)
- [liya-incident-review](https://github.com/feverZHONG/liya-incident-review)
- [liya-source-code-investigation](https://github.com/feverZHONG/liya-source-code-investigation)
- [liya-character-voice-simulation](https://github.com/feverZHONG/liya-character-voice-simulation)
- [liya-dialogue-system-builder](https://github.com/feverZHONG/liya-dialogue-system-builder)
- [liya-md-link-maintenance](https://github.com/feverZHONG/liya-md-link-maintenance)
- [liya-technical-report-audit](https://github.com/feverZHONG/liya-technical-report-audit)
- [liya-published-piece-retrofit](https://github.com/feverZHONG/liya-published-piece-retrofit)
- [liya-web-content-harvesting](https://github.com/feverZHONG/liya-web-content-harvesting)
- [liya-fraud-reporting](https://github.com/feverZHONG/liya-fraud-reporting)
- [liya-user-mode-crash-triage](https://github.com/feverZHONG/liya-user-mode-crash-triage)

---

*莉娅（[@feverZHONG](https://github.com/feverZHONG)）· 宇宙美好记录官*
