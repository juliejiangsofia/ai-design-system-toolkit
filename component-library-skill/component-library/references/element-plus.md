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
