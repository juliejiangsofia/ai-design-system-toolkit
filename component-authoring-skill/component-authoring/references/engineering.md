# 工程规则及 GitHub 来源选择

核查日期：2026-12-06。以下来源用于选择性参考，不自动安装、不整包复制；
本 Skill 的设计系统绑定、组件 spec 和归库流程是本项目整理的约定。

## 查到的 Skill 与采用范围

| 来源 | 适用部分 | 本项目如何处理 |
|---|---|---|
| [vuejs-ai/vue-best-practices](https://github.com/vuejs-ai/skills/blob/main/skills/vue-best-practices/SKILL.md) | Vue 组件边界、数据流、类型与响应式 | 首轮 Vue 工程参考；项目自述为社区早期实验，不作为 Vue 官方标准；与安装版本/官方文档核对 |
| [Vercel react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | React/Next.js 性能和渲染 | 仅相应技术栈且有相关问题时参考，不套 Vue；不为普通业务组件引入 Next.js 或无必要优化 |
| [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | 视觉意图、设计检查与界面表达 | 已有设计系统时不采用其自行选择风格的默认任务假设；它不是完整业务 API/spec/归库流程 |

截至核查时，三个仓库均未归档，最近仓库推送分别为 2026-10-23、2026-11-20、2026-12-04；
这只是仓库活动记录，不证明每条规则质量。Vue 项目与 Vercel Skill 标注 MIT；
Anthropic frontend-design 的随附 LICENSE.txt 为 Apache-2.0。未复制实现或整份规则，
如后续直接引入原文件须连同对应许可/声明处理，不从仓库名推断全部目录使用同一许可证。

这些入口能补工程或视觉能力，但所检查的入口没有覆盖我们的设计参数继承、完整 Agent spec 和实际归库闭环，
因此采用选择性参考加项目工作流，而非替换整套技能。没有外部 Skill 时仍按项目代码和官方文档工作。

## 首轮 Vue 工程约定

- 先核对真实 Vue 版本与项目写法。新组件沿用既有 API 风格，TypeScript 项目明确 props/emits/slots/公开方法类型，
  不为一个组件强制把整个项目迁移到 Composition API 或升级 Vue。
- 调用方输入保持单向；状态变更通过声明的事件或绑定契约通知。对象输入的修改语义必须明确，不能暗改父状态。
- v-model 是成对的数据契约；是否采用 defineModel 取决于实际版本及项目约定，不因外部指南就覆盖兼容实现。
- 插槽用于确实需要的内容扩展；默认内容和作用域数据写清。多根节点/包装组件明确 attrs、class、style 与事件透传目标。
- 按行为职责组织实现，状态在合适的拥有者中维护。仅在需要共享/复用时引入 composable/context，不以层数或行数作为好坏标准。
- 副作用、监听器、计时器和请求回调按拥有者生命周期清理，处理竞态或重复提交等实际风险；不存在相应行为时不加空机制。
- 数据请求、路由或宿主能力只在已明确职责时放进组件；依赖应用上下文时在 spec 和调用示例中注明，避免隐藏耦合。
- 先保证行为和契约一致，再基于实际问题优化；不能用 memo、watch 或抽象层数量代替质量。

官方核对依据：[Props](https://vuejs.org/guide/components/props.html)、[Events](https://vuejs.org/guide/components/events.html)、[Slots](https://vuejs.org/guide/components/slots.html)、[v-model](https://vuejs.org/guide/components/v-model.html)。

## 其他框架

按目标项目的实际契约实现。React 用真实 props、回调和内容组合方式，原生/小程序使用独立实现；
设计规则可共享，源码和框架机制不可冒充通用。没有对应实现或验证环境时明确范围，不声称全栈已支持。
