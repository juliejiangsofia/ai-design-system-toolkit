# Vant：有赞移动 Web 基础

用于 Vue 手机 Web 和 App 内嵌 H5；Vue 3 新接入候选为 Vant 4，已有版本以 lockfile 为准。
Vue 2 的 Vant 2、Vant Weapp 及社区 React 实现分别管理，不视为同一依赖。
优先目标项目已存在的移动业务封装，不假定任何公司的内部实现或可用 API。

确认导入、样式、主题和宿主配置后再用。项目若无依赖，沿用其包管理/授权规则选择兼容版本并锁定。
基础导入示意，已有自动导入或按需样式方案时沿用它：

```vue
<script setup lang="ts">
import { ref } from 'vue'
import { Search } from 'vant'
import 'vant/lib/index.css'
const keyword = ref('')
</script>
<template>
  <Search v-model="keyword" />
</template>
```

这仅说明绑定与导入，不含搜索服务；业务文案从项目翻译资源传入。

| 需求例子 | 基础候选，按安装版本核对 API |
|---|---|
| 搜索 | Search |
| 日期/范围选择 | Calendar；库存、价格和可售限制需业务规则或封装 |
| 选项/筛选 | Picker、Popup，按任务组合 |
| 操作面板 | ActionSheet / Popup |
| 触底加载/下拉刷新 | List / PullRefresh，正确回写加载/结束/错误状态 |
| 表单 | Form + Field |
| 导航 | NavBar / Tabbar，返回职责由路由或宿主确定 |

结果卡片等优先业务组件，不把任意商品组件直接等同于旅行产品组件。

- 内置文案用 Locale，业务翻译另管；参见 [国际化](internationalization.md)。
- 不宣称全库 RTL 支持；按 [RTL 模式](rtl.md)逐组件适配和验证。
- Popup 提供 safe-area-inset-bottom 等配置，但仍需和宿主确认，不能重复加安全区。
- 按 [适配要求](adaptation.md)检查真实 WebView 的键盘、滚动、弹层与返回。
- 本参考接入的是 Agent 使用规则，未安装业务项目依赖、未完成真机验证。

官方依据：[仓库/版本说明](https://github.com/youzan/vant)、[Locale](https://github.com/youzan/vant/blob/main/packages/vant/src/locale/README.md)、[Calendar](https://github.com/youzan/vant/blob/main/packages/vant/src/calendar/README.md)、[Popup](https://github.com/youzan/vant/blob/main/packages/vant/src/popup/README.md)。Vant 声明 MIT；文档 main 会更新，实施时对应安装版本。
