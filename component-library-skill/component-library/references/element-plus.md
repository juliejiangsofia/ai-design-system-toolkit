# Element Plus：Vue 3 Web 基础

优先项目已有组件/页面模板，核对真实代码、依赖、导出与用例，不假定 Art 等名称全局可用。
缺基础能力时使用 Element Plus，并沿用现有导入、样式和主题方案。
基础 API 查安装版本对应的 [官方文档](https://element-plus.org/en-US/component/overview)，
业务 spec 重点维护新增数据契约、组合和状态，不重新抄写整个组件库。

- 品牌来自项目规范，不默认暖白/黄色旧 token。
- 手机/H5 查已有移动实现，补缺可评估 Vant，不直接缩小既有页面。
- [locale](https://element-plus.org/en-US/guide/i18n)只处理组件内置语言，业务文案与日期库另管。
- [Config Provider](https://element-plus.org/en-US/component/config-provider)无全局 direction 属性，不能编造用法。
- 相关任务读取 [国际化](internationalization.md)、[RTL](rtl.md)与[适配](adaptation.md)，
  补丁集中维护，实际验证后再标注组件支持范围。

## 将原有设计变量接到 Element Plus

已有变量文档先作为设计事实源读取。保留其语义、命名和业务域/浅深关系，通过适配层连接 Element Plus；
不要求把所有变量改成 `--el-*`，也不强行把整套设计体系压缩到 Element Plus 的变量数量。
没有原文档时只给映射方法和示意，不宣称已完成逐项对齐。

先检查目标项目实际安装版本、namespace、CSS/SCSS 导入方式和最终样式；下述 `--el-*` 为默认命名空间示例。
按本次组件消费范围建立映射表，每行记录：原变量及含义/单位/状态→目标变量或主题入口→转换规则→
业务域/浅深覆盖→接入文件→验证结果。分类处理：

| 情况 | 处理 |
|---|---|
| 语义、类型和粒度一致 | 直接别名映射，例如系统主操作色到 `--el-color-primary`、控件基础圆角到 `--el-border-radius-base` |
| 粒度不同/一对多 | 按实际部位、状态、尺寸拆映射；如原系统区分按钮与卡片圆角，就分别接入组件级入口，不能都合并为一个全局圆角 |
| Element Plus 没有对应项 | 自有页面/组件直接消费原变量；若确实要改变基础组件，核对组件级变量、SCSS 定制或集中样式适配是否可实现 |
| Element Plus 需要但原文档没定义 | 从已有语义/标尺按明确规则派生，或提出待补设计项；不得在业务组件里临时写固定值掩盖缺口 |

以下是映射关系示意；`--ds-*` 是假设的项目变量，须由原系统真实变量替换并在全部承诺主题中定义：

```css
/* 应在 Element Plus 明暗主题之后加载；html 是全局主题作用域的示例。 */
html[data-domain], html[data-domain].dark {
  --el-color-primary: var(--ds-action-primary);
  --el-text-color-primary: var(--ds-text-primary);
  --el-bg-color-page: var(--ds-surface-page);
  --el-border-radius-base: var(--ds-radius-control);
}
```

只用于展示连接方向，不能作为完整主题补丁直接交付。特别检查：

- **主色和状态色**：预编译主题含 `primary-light-*`/`primary-dark-*` 等色阶；只覆盖主色不保证 hover、active、禁用等同步。
  原系统已定义状态色时按语义映射实际组件级变量；采用库色阶策略时，从原变量源生成所需各阶并验证。
  不假定浏览器会因主色改变而重新运行 Sass，不把自定义语义状态机械等同于某个色阶编号。
- **运行时与构建期**：实际源码中部分尺寸/间距来自 Sass 或固定规则，未必有对应运行时 CSS 变量。
  先判断要运行时切域还是按域构建；前者需可继承变量或集中、可验证的样式适配，后者可用原变量源生成 Sass 定制。
  Sass 的编译期颜色运算需要真实颜色，不能把任意 CSS `var()` 填进去期待自动混色。
- **圆角与覆盖位置**：核对组件级变量定义在根、容器还是组件节点；仅在祖先定义同名组件变量可能被组件自身定义遮盖。
  需要更细语义时，在准确目标/作用域接入，保持样式优先级明确，不散落页面补丁。
- **浅深模式与浮层**：按库的暗色入口加载并切换 `html.dark`，自定义映射排在其后；
  如果项目另有模式状态，集中同步它与库开关。弹层挂到 body 时要能取得同一主题，不能只验证页面容器。

组件 Spec 引用真实映射文件和当前版本限制；自有代码的设计参数必须变量化，
第三方库未开放的设计点则明确记录定制方式或尚未覆盖，不能声称上游全部已变量化/可实时换肤。
接入后至少按实际使用组件验证默认/交互/禁用状态、适用业务域与浅深主题，不能凭变量名相似判定完成。

依据：[主题定制](https://element-plus.org/en-US/guide/theming)、
[暗色模式](https://element-plus.org/en-US/guide/dark-mode)、
[主题变量源](https://github.com/element-plus/element-plus/blob/dev/packages/theme-chalk/src/common/var.scss)、
[按钮样式源](https://github.com/element-plus/element-plus/blob/dev/packages/theme-chalk/src/button.scss)。
核查日期 2026-12-06；dev 分支用于说明接入机制，实施时须对应目标项目锁定版本重新核对。
