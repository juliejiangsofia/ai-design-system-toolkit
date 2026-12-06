# AI Design System Toolkit

让 Agent 先读取项目风格、技术栈和设计规范，再复用已有组件与页面模板；缺少独特设计时，通过网页采集提供参考并实现组件。

首轮基础来源为 Element Plus 与有赞 Vant。项目已有且适用的业务组件优先；C 端指面向普通用户，不能据此推断设备、框架或特定公司的内部实现。本版本不引入 Storybook。

## 三段工作流

目标：三个可单独调用的职责，也可由前端 SOP 串成完整链路。此处是根据最新需求整理的目标流程；已新增第三段 component-authoring 的实际 Skill 与 spec 契约，尚未在真实业务组件上跑通全部链路。

| 段 | 职责与交付 | 使用方式 |
|---|---|---|
| 设计系统创建 Skill | 确定颜色、圆角、阴影及必要基础参数；浅/深主题颜色成对定义，输出 DESIGN.md 与项目可使用的主题变量/映射 | 无现成设计系统的人可独立使用；成熟团队沿用现有系统并核对主题覆盖，不强制重建 |
| 前端 SOP：使用设计系统 | 读取系统参数、组件库和实际框架，先确认多端/多语言要求，再映射和组合组件；发现组件缺口时调用第三段 | 团队已有系统时直接进入；查找组件的 component-library 是其配套能力 |
| 业务组件生成与维护 Skill | 需求直写或参考采集两条入口；组件使用既有设计参数，整理 props/API、slots、events、示例、版本与状态，验证后归库 | 可独立新增/修改组件，完成后回到页面编排；停用/删除先检查引用并提供替代/迁移 |

设计系统创建不等于从头造基础组件库。基础组件仍可来自现有团队库、Element Plus 或 Vant；新建主题时把设计参数映射到所用基础库，同时供业务组件读取。深色模式是基础必交付项：按颜色用途建立浅深配对，不能只切背景，也不能将品牌、状态、图片等整体反色。已有系统缺深色覆盖时明确补齐范围。

多端和多语言由用户需求或项目既有配置明确决定；不能因未提及而默认已支持。需要时在选组件/实现之前加载对应规则，验收时检查组合效果。RTL 在目标语言或项目明确需要时加入。动效继续保留后续接入项，方向与 reduced-motion 等规则随组件实现和验收执行。

[![设计系统横向流程图](assets/design-system-workflow.svg)](assets/design-system-workflow.svg)

[查看横向工程流程图原图](assets/design-system-workflow.svg) · [Graphviz 源文件](assets/design-system-workflow.dot)。矩形表示处理步骤，菱形表示判断，实线表示执行路径，虚线表示持续维护关系。


归库不是只记一个组件名，也不只是保存截图。可复用库需保存实际实现及调用规范；如团队维护 Figma 组件库，关联其设计组件/节点，没有对应设计资产时标待补，不能将代码归库声称为已创建 Figma 组件。

## 当前文件与目标流程的差距

- 原仓库 Frontend SOP 引用过 generate-design-md，但没有提供其 Skill 文件；设计系统创建能力需要接回或补全，尤其补上浅深主题的明确交付。
- 当前 component-library 有来源匹配和组件 spec 要求，可以继续作为第二段的配套能力。
- 第三段已新增 component-authoring，统一需求直写和采集参考入口，并规定代码、spec、验证和登记交付。component-replicate 保留为视觉实现分支。实际组件生成/登记仍需目标项目代码与环境验证。
- 采集插件原型仍缺本地接收服务及截图/状态等修复；自动登记和实际项目验证没有跑通。
- Frontend SOP 已接入组件编写及更新入口；设计系统创建仍待接回完整 Skill，不能声称整条链路已自动跑通。

## 当前目录

```text
frontend-sop-skill/frontend-sop/
└── SKILL.md                         场景、风格与项目环境入口
component-library-skill/component-library/
├── SKILL.md                         来源匹配、spec 与生成规则
└── references/
    ├── registry.json                五个候选/配置来源，不代表已安装
    ├── element-plus.md              Vue 3 Web 基础
    ├── vant.md                      有赞 Vue 移动 Web / App H5
    ├── internationalization.md      多语言、长文案与地区格式
    ├── rtl.md                       方向模式、镜像例外与交互
    ├── adaptation.md                手机与 WebView 验证
    ├── updates.md                   组件库变更检查、提示与同步策略
    ├── art-design-pro.md            仅项目已配置时使用的历史来源
    └── shadcn-vue.md                仅项目已配置时使用的历史来源
├── scripts/check_component_updates.py  单次/轮询检测及目录同步
└── tests/test_component_updates.py    更新行为验证
component-authoring-skill/component-authoring/
├── SKILL.md                         业务组件编写、维护与归库
└── references/
    ├── component-spec.md            Agent 可用组件的完整交付契约
    └── engineering.md               GitHub 来源比较与框架工程规则
component-capture-extension/
├── extension/                      原有浏览器采集原型
└── skill/SKILL.md                   根据采集包实现与登记组件
```

## 怎样使用

将所需 Skill 文件夹（含 references）复制到 Agent 支持的技能目录。建议同时启用 frontend-sop 与 component-library；编写/维护业务组件时安装 component-authoring；如需根据采集包实现，再安装 component-capture-extension/skill（技能名 component-replicate）。入口缺少其他 Skill 时使用目标项目现有规范，不依赖不存在的工具。

1. 先准备设计系统：已有则读取并核对，无则创建；浅深主题颜色配对与圆角、阴影等参数必须明确。随后读取实际源码、package.json 和 lockfile，明确项目与目标环境。
2. 明确是否需要多端、多语言及 RTL；将设计参数映射到选定组件库，优先已有模板与业务组件，基础缺口再按兼容性选 Element Plus 或 Vant 等来源。
3. 多语言任务按需读取 internationalization.md；RTL 任务读取 rtl.md 及其关联国际化规则；移动/H5 任务读取 adaptation.md。
4. 按真实 API 与项目规则实现，验证功能和目标语言/方向/设备，记录未验证项。

React、原生客户端、小程序及 Vue 2 不能直接使用本次 Vue 3 实现；项目有对应库时优先复用其真实代码。来源登记是供 Agent 阅读的配置，不是自动安装器。新增 frameworks、targets、selection 字段参与来源筛选，先按适用性过滤，再比较 priority；captured 的空路径表示必须由项目配置，不回退到本机 Desktop。

## 业务组件怎样交付给下一个 Agent

component-authoring 要求同时交付实际实现、最小调用示例、完整公共契约与检索信息。component-spec.md 包含身份/版本、支持系统和环境、基础源码与导入、Figma 原始设计及映射、props/API、slots/内容入口、events/回调、公开方法、状态归属、业务组合边界、浅深 token、语言/方向/端适配、可访问性/动效、验证与更新迁移。无接口标“无”，未知标缺失，不虚构支持或审核。

spec 的公共名称、类型、默认值和行为需与源码一致；消费者能按示例真实调用是验收依据。索引只保存可检索字段及代码/spec 链接，不抄完整 API。没有实际写入索引或设计资产时，分别报告待归库/待设计关联。

GitHub 来源已检查：vuejs-ai/skills 的组件工程工作流、Vercel react-best-practices、Anthropic frontend-design。分别适合 Vue 工程、React 性能、视觉设计；采用选择性参考并补本项目主题/spec/归库要求，没有安装或整包搬入外部 Skill。来源、活动与许可核对记录集中在 component-authoring 的 engineering.md。

## 多语言与 RTL 规则放在哪里

不额外拆一个多语言 Skill。两个入口负责发现需求和按需加载，细则集中维护在 component-library/references 中，避免每个组件重复抄整份规范。

依据用户提供的《多语言国际化》（usage.pdf）与《RTL》（usage-rtl.pdf）提炼；本仓库不附原 PDF、图例截图或本机路径。

- 保留组件级具体规则：按钮完整展示、长 label 顶对齐、截断后可查看全文、抽屉与滑块操作方向、表格列宽拖动、图片/地图/播放器等镜像例外。
- Title Case 和桌面多页签 232px 等标为原系统约定，项目选择后应用；不强加到所有语言或移动页面。
- 日期、数字和金额按地区格式器处理，不反转字符串；语言、地区、交易币种、时区与数字系统分别配置。原文币种切换及部分日期示例不作为通用业务规则。
- 移动端补触控全文入口；原资料未提供的术语表和真实项目要求明确待补。
- RTL 是项目方向模式、组件兼容样式及必要行为分支，不是翻译包；Element Plus/Vant 是否覆盖本次组件需实测，不能宣称全库已适配。

组件 spec 需写真实导入、版本、数据/API、适用边界、可运行用例、设计依据、状态与适配要求；未知信息标缺失。共同设计规则可复用，框架 API 与实现分别维护。

技术依据：[Vant](https://github.com/youzan/vant)、[Element Plus](https://element-plus.org/en-US/)、[ECMA-402 地区格式](https://tc39.es/ecma402/)、[W3C RTL](https://www.w3.org/International/questions/qa-html-dir.en.html)。

## 组件库持续更新

定时、手动或发布事件触发 → 拉取已发布快照 → 比较新增/修改/删除及主题/API/spec 变化 → 提示组件和已知消费者 → 按策略同步目录或迁移代码 → 验证后记录应用修订和回退点。

[更新规范](component-library-skill/component-library/references/updates.md)已写进 Skill，并附 [Python 检查器](component-library-skill/component-library/scripts/check_component_updates.py)。检查器可读取本地/HTTP(S) 组件目录，按指定间隔轮询、去重提醒并选择同步本地目录；网络失败不推进基线，持续模式可重试。它不运行 Agent，不升级业务源码，也不自动创建后台服务。

消费项目升级由 Agent 根据已有实现与策略生成修改并验证。来源端发布、目录同步与页面代码已应用分开记录；复制源码采用三方比较，包依赖采用版本和 lockfile 更新。尚未提供真实来源、间隔和通知渠道，当前没有启动长期定时任务。900 秒仅为文档示例，接入现有调度器时按实际要求配置。

## 验证与当前范围

更新检查器的行为测试已通过；静态检查涵盖四个 Skill 的格式/命名、本地参考链接与五项 registry 引用完整性；六种框架/目标组合的候选数据检查（Vue 3 手机/H5 为 Vant、Web 桌面为 Element Plus，React/Vue 2/原生无不兼容默认候选）。候选数据检查不是已实现的路由程序或端到端 Agent 行为测试。

新增组件编写 Skill 已做静态契约与引用检查，未执行真实组件生成行为评测。尚未安装目标业务项目依赖、生成演示页面或完成真机/RTL 交互验证。规范接入不等于组件适配实现已完成。

## 未完成项

- [ ] 按三段职责整理实际 Skill；接回/补全设计系统创建，并明确必需浅深主题及组件参数映射。
- [x] 新增业务组件编写 Skill，覆盖需求直写、参考实现、完整 spec、验证与归库要求。
- [ ] 使用真实业务组件执行第三段 Skill，核对代码、spec、调用示例和归库结果。

- [ ] 获取真实组件/模板及依赖，核对旧主题与已有 RTL 实现。
- [ ] 修复采集插件截图/DOM 时刻、逐状态证据并支持本地导出；原型仍依赖 localhost:54321，仓库不含服务端。
- [ ] 用一个真实组件验证 Agent 复用，以及多语言、RTL、移动/H5 的行为和视觉。
- [ ] 完成面试演示，具体业务页与组件数量未固定；Badge 仅是讨论例子。
- [ ] 接入适用动效库并验证方向/reduced-motion。
- [x] 写入更新策略及可运行目录检测/轮询/同步脚本，并验证变化、去重、失败及基线行为。
- [ ] 接入真实组件库与消费项目，完成源码迁移、构建/交互验证、回退及定时/通知部署。
- [ ] 依据目标项目需要补 React 等独立实现，不能只声称未来可扩展。

GitHub：当前 README、横向流程图、组件编写 Skill 与更新能力发布到主分支。图中保留完整目标链路，实际尚未完成的环节以上述清单为准。

## 采集原型与使用条件

原浏览器扩展可在 Chromium 扩展管理页加载 component-capture-extension/extension；会采集所选 DOM、样式、页面信息和可视区截图，manifest 含所有站点权限，保存依赖本地接收端。当前修改仅更新 Skill，不代表已修复扩展。

仓库目前未声明整体开源许可证，沿用原仓库的保留权利状态；上游依赖各自许可证不自动覆盖本仓库、设计稿与采集素材。原有安全检查记录见远端 SECURITY_REVIEW.md，不能作为此后所有变更的保证。
