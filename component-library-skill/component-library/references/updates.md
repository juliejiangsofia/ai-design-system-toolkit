# 组件库更新：发现、提示、同步、消费项目升级

这是原三段流程的持续维护闭环，不改变三段职责。读取项目已配置的组件库来源和更新策略，
定期检查已发布修订；也可接收发布事件触发。轮询是定时检查，Webhook 可接近实时，均不承诺零延迟。

## 区分维护者监控与消费方升级

本文件负责消费项目发现已发布变更并决定是否升级。设计系统负责人关注的是更早的候选、提交、
审核、分类与共享规则变更：按 component-authoring 的 library-governance.md 执行。
维护者使用事件提醒加定时汇总，读取组件和 Skill 规则的新增/修改/删除及审核状态；
它不能替代合并前审核，本文件的检查器也没有监听合并请求/审核、收集 Skill 变更或向负责人推送的能力。
两条流程分别记录已观察、待审核、已发布、目录已同步、项目已应用，不能用一个基线代表全部完成。

## 更新哪些内容

比较基础主题/浅深 token、组件版本、公共 API/slots/events、默认行为、状态、设计/spec、依赖及弃用信息。
记录新增、修改、删除以及旧/新版本；变更日志只是线索，要与实际 spec、代码修订或内容 hash 核对。
不能只看 npm 包号：同一版本的 spec/设计映射变化也要被检测；缺少快照时明确无法判断差异。

## 项目配置

明确 source（已发布 catalog 或项目现有包/Git/spec 来源）、版本通道、目标项目、定时间隔、
当前基线、已观察修订、已同步索引修订、消费项目已应用修订、已知引用索引和更新策略。
不替用户猜测私有地址或账号。已有来源格式通过现有适配器转换，不把自定义快照格式当作厂商 API。

策略分开：

- notify：拉取元数据并提示差异，不修改消费项目。
- sync-index：更新本地可检索目录/spec 元数据，不能称为已升级页面代码。
- upgrade-consumers：按项目已授权范围生成依赖或组件迁移修改，经相关构建/交互/主题/适配验证后按项目策略应用。
  代码复制型组件需要基线/上游/本地三方比较；包依赖型组件走版本与 lockfile 更新，不混用覆盖方式。

默认没有消费项目和升级策略时只检查和提示；用户已明确授权的自动兼容升级可继续执行，
无需每次重复确认，但不能覆盖本地冲突或把 API 破坏性变更当作兼容补丁。

## Agent 执行链路

1. 拉取不可变修订的快照，校验来源和组件 ID，保留上次可用基线；失败不推进已应用版本。
2. 比较版本及实际内容，输出受影响组件、变化字段、旧新值/修订及原因。主题变更需考虑更广影响。
3. 用真实项目引用定位受影响页面/组合；引用索引不完整时标影响未知，不宣称没有使用方。
4. 提示新增/修改/删除、支持范围/API/spec 变化、已知消费者、建议处理和当前是否已同步/应用。
   相同修订不要重复提醒；通知只用已配置并授权的渠道，未配置时输出本次报告。
5. 按策略同步目录或调用 component-authoring 生成迁移修改；从更新处理中调用时只处理指定迁移，
   不重新发起轮询或交叉调用形成循环。
6. 验证通过后更新代码/spec/示例/索引与消费项目应用记录；记录回退点。失败或冲突保留原内容和待处理报告。

仅修改 Figma 不等于已更新代码；需要已发布设计修订与组件映射，以及可访问的实现和验证环境。
删除组件先标弃用/替代及引用影响，不能静默清除消费者代码。

## 随 Skill 提供的可执行检查器

`scripts/check_component_updates.py` 仅使用 Python 标准库，可读取本地 JSON 或 HTTP(S) catalog，
检测版本和任意元数据字段变化，输出 JSON 报告；可持续轮询、对同一内容去重，或同步目录。
它不运行 Agent、不自动升级业务源码、不创建后台定时服务，也没有厂商/Figma 专用连接器。
私有来源可由项目已有认证工具导出本地快照；脚本不管理凭据。

自定义最小快照格式（不是现有 registry.json；后者登记的是库，前者列出具体组件）：

```json
{
  "revision": "release-or-commit-r1",
  "components": [
    {"id": "project.component-id", "version": "1.0.0", "api": {}, "specRevision": "s1"}
  ]
}
```

快照应带实际源码/spec/主题修订或 hash，只有链接且内容未反映到快照时，检查器无法检测链接目标内部变化。

初始化需用当前已知组件库的快照，勿把未经应用的最新远端误记成当前基线：

```bash
python scripts/check_component_updates.py --source catalog.json --state .component-sync/state.json --init
python scripts/check_component_updates.py --source catalog.json --state .component-sync/state.json
python scripts/check_component_updates.py --source catalog.json --state .component-sync/state.json --watch --interval-seconds 900
```

命令在本 Skill 目录中运行；900 秒只是显式示例。进程停止后不再检查，间隔由项目配置。
切换本地初始化文件到远端 URL 时应先用同一 source 标识建立正确基线，不复用不匹配的 state。
需要同步目录时加 `--sync-index .component-sync/catalog.json`；已知引用可用 `--usage-index usage.json`，
其格式为组件 ID 到页面路径数组。该映射不是完整依赖扫描。

外部调度器可定时执行单次命令；Webhook 可触发同一单次流程。频率、来源和通知渠道未提供前，
本仓库仅交付能力与接入方式，不宣称已有定时任务在运行。

技术依据：[GitHub Webhooks](https://docs.github.com/en/webhooks/about-webhooks)、[GitHub Actions schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)。
