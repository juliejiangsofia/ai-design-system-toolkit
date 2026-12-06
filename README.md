# AI Design System Toolkit

一套面向 AI Coding 的设计系统工具集。它由五个 Skill 和一个浏览器采集插件组成，帮助 Agent 使用设计变量、选择组件和页面模板，并编写、整理可复用组件。

Skill 提供工作步骤和规则；浏览器插件提供网页组件参考。它们可以配合使用，也可以按任务单独使用。

## 这个包怎么工作

Frontend SOP 是页面搭建入口：先读取项目需求、技术栈、目标设备和 DESIGN.md，再调用组件检索 Skill，读取 Spec、选择组件并使用正确的 API。

需要改配色、圆角等视觉参数时，使用设计变量 Skill；缺少合适组件时，使用组件编写 Skill。组件可以直接根据需求编写，也可以参考网页采集结果，或从已有代码整理而来。整理后的组件连同 Spec 和示例提交审核，通过后进入组件库，供后续任务检索和复用。

```mermaid
flowchart LR
    SOP["Frontend SOP\n页面搭建入口"] --> LIB["Component Library\n检索组件和模板、读取 Spec"]
    SOP -->|"调整视觉变量"| DESIGN["Generate Design MD"]
    DESIGN --> LIB
    LIB -->|"组件适用"| PAGE["使用正确 API\n按模板搭建页面并验证"]
    LIB -->|"需要新增或修改"| AUTHOR["Component Authoring\n编写或整理组件、补 Spec"]
    EXT["浏览器采集插件"] --> REPLICATE["Component Replicate\n根据网页参考实现"]
    REPLICATE --> AUTHOR
    EXISTING["已有组件代码"] --> AUTHOR
    AUTHOR --> REVIEW["验证、提交审核并入库"]
    REVIEW --> LIB
```

![设计系统 Agent 工作思路](assets/design-system-method.png)

[查看原图](assets/design-system-method.png)

## 包含哪些 Skill

| Skill | 用来做什么 | 入口 |
|---|---|---|
| **frontend-sop** | 组织页面搭建：明确需求和环境，调用组件检索、编写及验证步骤 | [SKILL.md](frontend-sop-skill/frontend-sop/SKILL.md) |
| **generate-design-md** | 基于已有 DESIGN.md 调整颜色、圆角、字体等变量，保持浅色和暗色的对应关系 | [SKILL.md](generate-design-md-skill/generate-design-md/SKILL.md) |
| **component-library** | 查找组件和页面模板，读取 Spec，核对适用范围、API 和用法，加载所需适配规则 | [SKILL.md](component-library-skill/component-library/SKILL.md) |
| **component-authoring** | 根据需求、网页参考或已有代码编写和整理组件，说明固定/可自定义内容，补齐 Spec、示例并提交审核 | [SKILL.md](component-authoring-skill/component-authoring/SKILL.md) |
| **component-replicate** | 读取浏览器采集的截图、DOM 和样式，在目标项目中实现参考组件 | [SKILL.md](component-capture-extension/skill/SKILL.md) |

多端、多语言和 RTL 规则放在 component-library 的 references 中；Spec 写法、负责人审核和验证规则放在 component-authoring 的 references 中。

## 浏览器采集插件

Component Capture Extension 用于在网页上选择组件，采集它的 DOM、计算样式、页面信息和当前可见区域截图。

采集结果交给 component-replicate 作为实现参考，再由 component-authoring 整理组件接口、Spec 和示例。插件本身不直接把网页元素变成完整业务组件。

## 目录结构

```text
.
├── frontend-sop-skill/frontend-sop/
│   └── SKILL.md
├── generate-design-md-skill/generate-design-md/
│   └── SKILL.md
├── component-library-skill/component-library/
│   ├── SKILL.md
│   ├── references/                 组件来源、多端、多语言、RTL 等规则
│   ├── scripts/                    组件目录更新检查器
│   └── tests/
├── component-authoring-skill/component-authoring/
│   ├── SKILL.md
│   └── references/                 Spec 写法、审核、验证和工程规则
├── component-capture-extension/
│   ├── extension/                  浏览器采集插件
│   └── skill/SKILL.md              component-replicate
└── assets/
```

## 安装与使用

### Skills

将需要的 Skill 文件夹连同 references/scripts 复制到 AI Coding 工具支持的 skills 目录，并配置项目的 DESIGN.md、设计变量、组件库位置和审核入口。

页面搭建从 frontend-sop 开始；只调整变量、编写组件或根据网页参考实现时，可以单独使用对应 Skill。当前基础来源为 Element Plus 和有赞 Vant，按项目实际框架与版本选择组件实现。

### 浏览器插件

1. 打开 Chromium 系浏览器的扩展管理页，开启开发者模式。
2. 选择“加载已解压的扩展程序”。
3. 选择 component-capture-extension/extension/。

插件默认将采集结果发送到 `http://localhost:54321/api/capture`。仓库不包含该接收服务，使用前需要提供兼容接口。

## 使用条件

- 插件会采集所选元素、页面信息和可见区域截图，并使用 `<all_urls>` 权限；只在有权采集的页面上使用。
- 如使用远程接收服务，需配置 HTTPS、身份验证和数据处理方式。
- 组件目录更新检查器用于比较已发布组件的变化，不会直接修改页面代码。[使用说明](component-library-skill/component-library/references/updates.md)
- 原有检查记录见 SECURITY_REVIEW.md。仓库未声明整体开源许可证，外部依赖和采集素材分别遵循其使用条件。
