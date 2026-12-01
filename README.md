# 个人 LLM Wiki

你和小A共同维护的中文知识库：保留原始材料，将有依据的信息整理成互相链接的知识。

## 入口

- [知识索引](wiki/index.md)
- [原始资料收件箱](raw/README.md)
- [心情日志](moods/README.md)
- [协作流程](WORKFLOW.md)
- [操作日志](wiki/log.md)
- [迁移说明](docs/2026-12-01-结构迁移.md)

## 目录

| 路径 | 用途 |
| --- | --- |
| raw/01-articles、02-papers、03-transcripts、04-meeting_notes | 按类型收集待处理材料 |
| raw/09-archive | 原样归档、可回读核证 |
| assets/ | 图片、PDF、附件 |
| wiki/entities | 人物、作品、项目、个人资料 |
| wiki/concepts | 概念、框架、方法 |
| wiki/sources | 每份原始资料的摘要 |
| wiki/syntheses | 经要求保存的综合分析 |
| moods/ | 用户心情日记 |
| templates/ | 原始材料及四类知识页模板 |
| .agents/skills/ | 摄取、查询、体检技能 |

可以说“整理 raw 收件箱”“从知识库查询我的生日”“检查知识库断链”。这些是交给 AI 的任务，不是已安装的 shell 命令。

AI 每次完成改动并检查后会自动提交、推送至 origin/main；手动保存文件不触发后台任务。结构参考 [karpathy-llm-wiki-vault](https://github.com/jason-effi-lab/karpathy-llm-wiki-vault)，具体适配见迁移说明。
