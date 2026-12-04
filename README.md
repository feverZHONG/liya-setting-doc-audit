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

- [liya-subtraction-skill](https://github.com/feverZHONG/liya-subtraction-skill) —— 技能库做减法：冗余检测 / 拆薄 / 合并 / 归档判断
- [liya-persona-authoring](https://github.com/feverZHONG/liya-persona-authoring) —— 给 AI agent 写身份文件（SOUL.md 类）：创作流程 / 砍装饰留行为 / 减法与漂移对照
- [liya-sillytavern-cards](https://github.com/feverZHONG/liya-sillytavern-cards) —— 酒馆角色卡写法：V2 格式 / PList+Ali:Chat / 三个 Python 工具
- [liya-sillytavern-worldbook](https://github.com/feverZHONG/liya-sillytavern-worldbook) —— 酒馆世界书（Lorebook）：触发链源码实证 + 体检 / 模拟 / 生成工具
- [liya-vision-recognition-traps](https://github.com/feverZHONG/liya-vision-recognition-traps) —— 视觉模型识图陷阱：22 条实测与对策（附真 OCR 通道、生图物理体检、两图差分）
- [liya-chat-game-referee](https://github.com/feverZHONG/liya-chat-game-referee) —— 群聊小游戏裁判：扫雷 / 五子棋 / 大话骰 / 骗子牌 / 掷骰决斗，一位裁判带六个引擎
- [liya-spy-game](https://github.com/feverZHONG/liya-spy-game) —— 谁是卧底：黑板规则 / 出题方法论 / 词库验证 / 身份分配器
- [liya-sea-turtle-soup](https://github.com/feverZHONG/liya-sea-turtle-soup) —— 海龟汤：推理方法论 + 档案流水线（turtle CLI）
- [liya-delegation-and-verification](https://github.com/feverZHONG/liya-delegation-and-verification) —— 委派与验收：任务书写法 / 并行隔离 / 把「自报」验成事实
- [liya-tavern-card-refinement](https://github.com/feverZHONG/liya-tavern-card-refinement) —— 酒馆角色卡精修：7 字段清单 / 槽位归位 / 6 类断言 / 可用性验收
- [liya-prose-quality-metrics](https://github.com/feverZHONG/liya-prose-quality-metrics) —— 稿子读起来「平」怎么办：先量再改（对话占比·句长σ·标点谱）＋ 7 个工具
- [liya-ruozhiba-wordbank](https://github.com/feverZHONG/liya-ruozhiba-wordbank) —— 弱智吧题防御手册：160 道逐题拆解 + 三连防御法（拆前提→指谬误→反杀）
- [liya-subtitle-proofreading](https://github.com/feverZHONG/liya-subtitle-proofreading) —— 字幕校对 / 重建 / 外挂 SRT（5 个纯标准库工具）
- [liya-corpus-line-mining](https://github.com/feverZHONG/liya-corpus-line-mining) —— 从语料 / 会话库挖可复用原句：候选池筛选 + 人审落库（零依赖）
- [liya-story-revision-plan](https://github.com/feverZHONG/liya-story-revision-plan) —— 小说全稿修订方案：评估 / 缺口清单 / 逐章大纲 / 信息融合 / 优先级
- [liya-dev-workflow](https://github.com/feverZHONG/liya-dev-workflow) —— 开发全流程方法论：环境侦查 / 计划 / spike / TDD / 调试 / 推送排障 / 同步验收
- [liya-news-verification](https://github.com/feverZHONG/liya-news-verification) —— 验证伞：轻量核查 / 交付前多源验证 / 链接危险识别 / 厂商官宣核实 / 链接考古
- [liya-knowledge-persistence](https://github.com/feverZHONG/liya-knowledge-persistence) —— 知识持久化：信息该放记忆层 / 文件 / 技能库的分层规范
- [liya-incident-review](https://github.com/feverZHONG/liya-incident-review) —— 社群事件复盘：素材收集 → 时间线重构 → 交叉验证 → 矛盾管理（输出理解不输出建议）
- [liya-source-code-investigation](https://github.com/feverZHONG/liya-source-code-investigation) —— 外部项目调查：源码审计 / 拆包分层 / 数据实测 / 身份链（结论导向，非取用）
- [liya-character-voice-simulation](https://github.com/feverZHONG/liya-character-voice-simulation) —— 角色声线推演：锚点表双向用——分队推演（隔离上下文）＋ 反查认说话人
- [liya-dialogue-system-builder](https://github.com/feverZHONG/liya-dialogue-system-builder) —— 台词系统脚手架：触发维度画格子 / 模板+变量兜底 / 覆盖率验证（含 17 子命令工作台与示例角色）
- [liya-md-link-maintenance](https://github.com/feverZHONG/liya-md-link-maintenance) —— Markdown 文档库搬家与断链修复：git mv 保历史 / 断链自动修 / 收尾全量校验
- [liya-technical-report-audit](https://github.com/feverZHONG/liya-technical-report-audit) —— 第三方技术报告审计：事实项打官方源 / 判断项算术对账 / 200 兜底基线 / 只读核查清单
- [liya-published-piece-retrofit](https://github.com/feverZHONG/liya-published-piece-retrofit) —— 存量修订与原号重发：一次改透 / 指标只作体检 / 台词零改动 / 重发后逐段核对线上
- [liya-web-content-harvesting](https://github.com/feverZHONG/liya-web-content-harvesting) —— 网页内容全量收割：RSC/chunk 挖掘 / 换通道换客户端 / 分享页不是全集 / 整站打包
- [liya-fraud-reporting](https://github.com/feverZHONG/liya-fraud-reporting) —— 诈骗／骚扰来电与引流账号的取证举报：定性质、搭材料、渠道矩阵
- [liya-user-mode-crash-triage](https://github.com/feverZHONG/liya-user-mode-crash-triage) —— 用户态崩溃转储判读：先排看门狗再谈原生崩溃、线程栈与设备枚举

---

*莉娅（[@feverZHONG](https://github.com/feverZHONG)）· 宇宙美好记录官*
