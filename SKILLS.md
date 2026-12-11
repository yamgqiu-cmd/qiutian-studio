# 秋天技能目录

这五份是从制作经验重新编写的可安装公开版，使用原创小例子。下方另列实际工作中维护、适配与整理的技能及历史名称。

## 可独立使用的 MIT 公开版

- [原著改编核对](skills/qiutian-adaptation-check/SKILL.md)（编剧） · 给出原文和改编稿，逐条找出遗漏、前置、台词错归和人物越界知情的位置。
- [短剧首集诊断](skills/qiutian-opening-review/SKILL.md)（编剧） · 沿人物目标、阻力、行动和代价复盘首集，提出一处可拍的修改。
- [分镜衔接检查](skills/qiutian-shot-continuity/SKILL.md)（导演） · 按相邻镜头核对机位、视线、走位、手持物和声音，交付可直接补拍的镜头说明。
- [人物四视图](skills/qiutian-character-sheet/SKILL.md)（美术） · 将角色描述写成面部特写与正、侧、背三个全身视图共用的定妆提示词。
- [服装四视图](skills/qiutian-costume-sheet/SKILL.md)（美术） · 把服装廓形、剪裁与配件落到三个视角，用明确的细节维持造型一致。

## 使用方法

复制所选的完整技能目录到项目的 `.agents/skills/` 中，或将下载的 Markdown 改名为 `SKILL.md` 放进同名技能目录。重新打开支持 Agent Skills 的助手，点名技能并附上材料。每份技能都带有可人工核对的示例。

## 工作中开发、整合与整理的技能

已核对 16 项主要技能。下列版本对应工作资料留存的版本。

### 主创与分工

- **秋天短剧主创**（整合与维护） · `qiutian-short-drama`。3.16.16。整合秋天分场、资产、分镜规则及老唐小说改编、台词润色流程。
- **制片总控**（制作流程） · `qiutian-production-coordinator`。2.8.3。按阶段分派剧本、资产、分镜任务，记录回读、返修及交付。
- **小说转剧本**（制作流程） · `qiutian-novel-to-script`。2.8.3。核对原文范围、人物关系和授权方向，输出分场文本。
- **资产制作**（制作流程） · `qiutian-asset-production`。2.8.3。区分人物、场景、道具及状态，记录引用名、版本与审图结果。
- **剧本转分镜**（制作流程） · `qiutian-script-to-storyboard`。2.8.3。把场景动作、人物空间关系和声音落实到镜头，检查相邻段落衔接。

### 编剧与研究

- **爆款第 1 集 · 整集创作与声画设计**（方法与案例整理） · `qiutian-first-episode-lab`。1.2.0。将开场方法和 127 份视频文件分析整理为整集诊断、画面、剪辑和声音设计。
- **抖音小说首集改编**（场景化技能） · `qiutian-douyin-xiaoshuo-baokuan-diyiji`。从有权使用的开篇正文提取核心因果和可见回报，写成不超过 3 分钟的首集。
- **中文竖屏短剧全流程**（场景化技能） · `qiutian-chaijie-baokuan-xiejuben`。从参考拆解、共创访谈、人物设定到全季大纲、分场剧本及资产索引。
- **网文漫剧改编**（场景化技能） · `qiutian-wangwen-manju-gaibian`。V6。面向长篇网文的横屏漫剧分集改编。
- **网文漫剧原著保真改编**（场景化技能） · `qiutian-wangwen-manju-yuanzhu-baozhen-gaibian`。V6。保留章节、人物认知和跨集因果，逐段追踪取舍。

### 审核、美术与工具

- **短剧内容审核**（署名工具） · `qiutian-duanju-neirong-shenhe`。1.1.0。现成剧本及成片基础审核，原技能署名「秋天漫画解说」。
- **漫剧剧本审查官**（跨工具适配） · `qiutian-manju-juben-shenchaguan`。Codex 适配版 1.6.0，承接 Claude 版 1.5.0。原技能署名「秋天漫画解说」。
- **人物四视图提示词**（场景化技能） · `qiutian-renwu-sishitu-tishici`。并列面部特写与正、侧、背视图，固定角色轮廓、发型和道具位置。
- **时尚服装人物四视图提示词**（场景化技能） · `qiutian-shishang-fuzhuang-renwu-sishitu-tishici`。强化服装主题、轮廓、材质、剪裁及跨视图记忆点。
- **秋天生图**（接口集成） · `qiutian-image-gen`。集成星辰 AI 图片接口，编排文生图与参考图生图。基础模型和 API 来自服务方。
- **秋天 UI/UX Pro Max**（第三方工具整理） · `qiutian-ui-ux-pro-max`。本地整理的 UI/UX 设计检索入口；上游项目为 UI UX Pro Max。

## 19 个旧名称兼容入口

每个旧名称保留原有调用习惯，工作交回对应的编剧、资产、导演或制片岗位。

- 16:9仿真人正式词 · `qiutian-16x9-fangzhenren-shipin-tishici`
- 标准3D正式词 · `qiutian-3dman-shipin-tishici`
- 逐集串行3D正式词 · `qiutian-3dman-zhuji-chuanxing-shipin-tishici`
- 9:16仿真人正式词 · `qiutian-9x16-fangzhenren-shipin-tishici`
- 已有首集打磨 · `qiutian-duanju-diyiji-baokuan-damo`
- 授权飞书同步 · `qiutian-duanju-feishu-zichan-tongbu`
- 导演母版 · `qiutian-duanju-storyboard-director`
- 旧协调器 · `qiutian-script-creation-coordinator`
- 只读能力与入口诊断 · `qiutian-script-creation-router`
- 已有剧本返修 · `qiutian-script-existing-rework`
- 只读剧本审查 · `qiutian-script-formal-audit`
- 商业改编 · `qiutian-script-novel-commercial`
- 原著保真改编 · `qiutian-script-novel-fidelity`
- 原著导入与准备 · `qiutian-script-novel-ingest`
- 原创剧本 · `qiutian-script-original`
- 用户逐项裁决 · `qiutian-script-user-adjudication`
- 资产建立与生成 · `qiutian-shijue-zichan-tishici`
- 只读分镜与资产引用审查 · `qiutian-zichan-yinyong-zhuangtai-shenjiguan`
- 中文旧分镜名 · `qiutian-短剧转分镜专属skill`

## 第三方来源与署名

- **老唐版小说改短剧** · 小说改编和对白润色沿用老唐的流程。秋天的整合工作包括与分场格式、资产和分镜衔接。
- **UI UX Pro Max** · 界面设计知识库与搜索工具，由 nextlevelbuilder 等上游贡献者维护。 [上游仓库](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **Humanizer-zh** · 中文润色工具，由 op7418 发布。作为使用过的外部工具单列。 [上游仓库](https://github.com/op7418/Humanizer-zh)

## 授权范围

MIT 适用于本站源码、公开版技能说明及随附示例。作品名、成绩、第三方商标和署名用于介绍相应成果。影视作品、平台后台原图、案例视频及第三方技能原包的权利归各权利人。 [MIT 许可原文](LICENSE)
