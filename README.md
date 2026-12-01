# 程序员速成skill

以流程图和小事例，快速理解一个岗位需要什么、常接什么任务、难点在哪，以及怎样交付。按个人掌握程度推进。

包括 11 岗位、66 个高频任务，每个有前置知识、例子、处理图、难点、过关证据和陌生变体。重心是工程逻辑和跨岗理解，AI 可以辅助实现。

## 使用

把仓库目录安装到支持 Agent Skills 的工具的技能目录。Codex 可将本仓库放在 `~/.codex/skills/programmer-fast-track`，已有同名目录时先备份，再替换。新会话中调用 `$programmer-fast-track`。

- “我是前端，先给我岗位关系图，再从后端最常见的任务开始。”
- “搜索结果一会是旧的一会是新的，把排查步骤画给我。”
- “这里没懂，只用两条数据再走一遍。”
- “先看讲解，暂时不考试。”
- “继续上次学习。”
- “现在用 knowledge-interviewer 考我，用新的场景。”

[Skill 入口](SKILL.md) · [岗位地图](references/map.md) · [来源和借鉴](references/sources.md)

## 学习记录

默认保存到学习工作区 `.local/programmer-fast-track`，可指定其他私有目录。记录当前位置、证据与下一步，区别看过、能解释、已验证和待复习。私有学习记录不会随仓库发布。考试 Skill 可选，未安装时有本地备用评测方式。

## 本地校验

Python 3 标准库即可运行。校验检查知识库完整性、依赖和状态恢复；实际教学测试另见 `evals/report.md`。

```sh
python3 scripts/validate.py
python3 -m unittest discover -s evals -p 'test_*.py'
python3 scripts/study.py list
python3 scripts/study.py show backend-02
```

流程图使用 Mermaid。宿主不支持渲染时，Skill 会改成等宽箭头图。课程里的数值是教学设例，具体平台 API、真实模型效果与生产能力须在相应环境另验。
