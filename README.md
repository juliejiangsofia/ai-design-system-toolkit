# AI Design System Toolkit

让 Agent 先读取项目风格、技术栈和设计规范，再复用已有组件与页面模板；缺少独特设计时，通过网页采集提供参考并实现组件。

首轮基础来源为 Element Plus 与有赞 Vant。项目已有且适用的业务组件优先；C 端指面向普通用户，不能据此推断设备、框架或特定公司的内部实现。本版本不引入 Storybook。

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
    ├── art-design-pro.md            仅项目已配置时使用的历史来源
    └── shadcn-vue.md                仅项目已配置时使用的历史来源
component-capture-extension/
├── extension/                      原有浏览器采集原型
└── skill/SKILL.md                   根据采集包实现与登记组件
```

## 怎样使用

将所需 Skill 文件夹（含 references）复制到 Agent 支持的技能目录。建议同时启用 frontend-sop 与 component-library；如需根据采集包实现，再安装 component-capture-extension/skill（技能名 component-replicate）。入口缺少其他 Skill 时使用目标项目现有规范，不依赖不存在的工具。

1. 读取项目设计文档、实际源码、package.json 和 lockfile，确认风格、框架、语言/地区、方向及设备/容器。
2. 优先已有页面模板和业务组件；基础缺口再按兼容性选库：Vue 3 Web 候选 Element Plus，Vue 3 手机 Web/H5 候选 Vant 4。
3. 多语言任务按需读取 internationalization.md；RTL 任务读取 rtl.md 及其关联国际化规则；移动/H5 任务读取 adaptation.md。
4. 按真实 API 与项目规则实现，验证功能和目标语言/方向/设备，记录未验证项。

React、原生客户端、小程序及 Vue 2 不能直接使用本次 Vue 3 实现；项目有对应库时优先复用其真实代码。来源登记是供 Agent 阅读的配置，不是自动安装器。新增 frameworks、targets、selection 字段参与来源筛选，先按适用性过滤，再比较 priority；captured 的空路径表示必须由项目配置，不回退到本机 Desktop。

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

## 验证与当前范围

本轮检查通过：三个 Skill 的格式/命名校验；本地参考链接与五项 registry 引用完整性；六种框架/目标组合的候选数据检查（Vue 3 手机/H5 为 Vant、Web 桌面为 Element Plus，React/Vue 2/原生无不兼容默认候选）。候选数据检查不是已实现的路由程序或端到端 Agent 行为测试。

尚未安装目标业务项目依赖、生成演示页面或完成真机/RTL 交互验证。规范接入不等于组件适配实现已完成。

## 未完成项

- [ ] 获取真实组件/模板及依赖，核对旧主题与已有 RTL 实现。
- [ ] 修复采集插件截图/DOM 时刻、逐状态证据并支持本地导出；原型仍依赖 localhost:54321，仓库不含服务端。
- [ ] 用一个真实组件验证 Agent 复用，以及多语言、RTL、移动/H5 的行为和视觉。
- [ ] 完成面试演示，具体业务页与组件数量未固定；Badge 仅是讨论例子。
- [ ] 接入适用动效库并验证方向/reduced-motion。
- [ ] 建立设计/spec 变更到可检查代码 diff 的更新流程，验证重复执行、冲突、失败和回退后再接定时/事件触发。
- [ ] 依据目标项目需要补 React 等独立实现，不能只声称未来可扩展。

GitHub：本轮规范改动保存于 codex/vant-i18n-rtl 工作分支，供继续迭代；尚未合并到 main。

## 采集原型与使用条件

原浏览器扩展可在 Chromium 扩展管理页加载 component-capture-extension/extension；会采集所选 DOM、样式、页面信息和可视区截图，manifest 含所有站点权限，保存依赖本地接收端。当前修改仅更新 Skill，不代表已修复扩展。

仓库目前未声明整体开源许可证，沿用原仓库的保留权利状态；上游依赖各自许可证不自动覆盖本仓库、设计稿与采集素材。原有安全检查记录见远端 SECURITY_REVIEW.md，不能作为此后所有变更的保证。
