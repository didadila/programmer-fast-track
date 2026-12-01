# 来源与借鉴

## 教学机制参考

以下四个公开 Skill 的入口已实际阅读。借鉴目标导向、自适应讲解、分轮展开、跨会话恢复与真实任务讲解。入口、任务卡和脚本在本项目重新编写，课程以当前学习者的前端经验和跨岗广度目标组织。

| 项目 | 借鉴点 | 本项目调整 |
|---|---|---|
| [Learning](https://github.com/clawic/skills/blob/main/skills/learning/SKILL.md) | 定位已有知识，卡住时换表达形式，按实际作答调整 | 默认图与小例子，尊重用户先看讲解的选择 |
| [Guided Learning](https://github.com/WSE-research/guided-learning-skill/blob/main/SKILL.md) | 分轮展开，概念关联，可视化与应用检查 | 三轮改为岗位全貌、任务处理、按缺口补课 |
| [Study Skill](https://github.com/mordor-forge/study-skill/blob/main/SKILL.md) | 项目与概念入口，暂停恢复，练习成功条件 | 允许 AI 辅助实现，按本地证据保存掌握状态 |
| [Code Tutor](https://github.com/serafinsanchez/code-tutor/blob/main/SKILL.md) | 结合真实代码任务讲解 | 用户给项目时使用，教学不依赖真实仓库 |

这些材料说明各项目的设计，未进行教学效果对照实验。项目不依赖这些仓库运行。若将来复制上游代码或素材，应核对其许可证与归属要求。

## 技术来源索引

以下官方入口在本次建设时已打开，供核验相关机制；它们并不逐句认证全部卡片。任务图省略部分实现细节，API 与平台行为应在具体任务时核对版本和条件。

| 范围 | 官方入口 | 支持的核验方向 |
|---|---|---|
| 前端 HTTP | [MDN POST](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST) | POST 与幂等语义，应用防重约定 |
| 数据库 | [PostgreSQL 事务隔离](https://www.postgresql.org/docs/current/transaction-iso.html) | 并发可见性、事务与重试条件 |
| QA | [Playwright 断言](https://playwright.dev/docs/test-assertions) | 可观察断言与等待条件 |
| Native | [Android 生命周期](https://developer.android.com/guide/components/activities/activity-lifecycle) | 页面生命周期；iOS 与桌面具体行为另验 |
| SRE | [OpenTelemetry Signals](https://opentelemetry.io/docs/concepts/signals/) | 日志、指标、追踪的作用 |
| 数据 | [Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/) | 窗口、事件时间与迟到数据 |
| 算法推荐 | [Google Recommendation](https://developers.google.com/machine-learning/recommendation/overview) | 候选、打分与推荐任务 |
| 训练 | [scikit-learn 常见陷阱](https://scikit-learn.org/stable/common_pitfalls.html) | 数据切分、预处理与泄漏 |
| 推理 | [vLLM Metrics](https://docs.vllm.ai/en/latest/design/metrics/) | 首输出、端到端延迟等指标定义 |
| 安全 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | 每次请求的资源授权 |
| Agent | [OWASP LLM Prompt Injection](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | 外部文本、工具权限和注入边界 |

默认教材讲稳定逻辑，具体默认值、价格、版本和能力不写成长期事实。用户提供反例时保留适用条件并检查来源，无法确认的内容记为待核验。
