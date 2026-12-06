# 默认设计系统

默认配色使用 Sunset，圆角和间距使用 Modern，字号/行高使用提供的 20 种文字样式。组件和页面均引用变量，不在组件里写固定颜色、圆角或字体尺寸。

## 文件和使用

- `tokens.json` 保存原始变量路径、数值及本次补充的暗色配置，是修改默认值的入口。
- `theme.css` 提供设计变量和 20 种文字样式类。
- `element-plus.css` 将变量对应到 Element Plus，含按钮状态和卡片/弹窗圆角。
- 本文和 CSS 由 `scripts/build_default_design.py` 生成；修改 JSON 后重新生成，避免多处手工改值。

复制这四个文件到目标项目的设计样式目录。已有 DESIGN.md 和变量时优先使用项目定义，不覆盖现有文件。

```ts
import 'element-plus/dist/index.css'
import 'element-plus/theme-chalk/dark/css-vars.css'
import './styles/design/theme.css'
import './styles/design/element-plus.css'

// 切换暗色；浅色时移除 dark。
document.documentElement.classList.toggle('dark', true)
```

默认值对应 Element Plus 的默认 `el` 命名空间；控件高度、字体家族、层级和未指定的原生细节沿用 Element Plus。阴影也直接沿用库变量，浅深模式随库切换。

## 颜色

原始颜色包含 101 个基础色阶与 55 个用途变量。浅色保留输入颜色；暗色按文字、背景、边框、按钮和状态分别配置，不整体反色。暗色值为本次新增，未冒充原 Figma 导出。

| 原变量 | CSS 变量 | 浅色 | 暗色 |
|---|---|---|---|
| sys_color.brand（品牌）.primary | `--ds-brand-primary` | `#FF5841` | `#FF7A62` |
| sys_color.brand（品牌）.primary-hover | `--ds-brand-primary-hover` | `#FF7A62` | `#FF9A84` |
| sys_color.brand（品牌）.primary-pressed | `--ds-brand-primary-pressed` | `#D23628` | `#FF5841` |
| sys_color.brand（品牌）.primary-active | `--ds-brand-primary-active` | `#FFEFE8` | `#432721` |
| sys_color.brand（品牌）.on-primary | `--ds-brand-on-primary` | `#FFFFFF` | `#0F0F0F` |
| sys_color.brand（品牌）.secondary | `--ds-brand-secondary` | `#0F0F0F` | `#F5F6F7` |
| sys_color.brand（品牌）.secondary-hover | `--ds-brand-secondary-hover` | `#3C3C3C` | `#FFFFFF` |
| sys_color.brand（品牌）.secondary-pressed | `--ds-brand-secondary-pressed` | `#000000` | `#DBDBDB` |
| sys_color.brand（品牌）.secondary-active | `--ds-brand-secondary-active` | `#EBEBEB` | `#343434` |
| sys_color.brand（品牌）.on-secondary | `--ds-brand-on-secondary` | `#FFFFFF` | `#0F0F0F` |
| sys_color.text (文字).text-primary | `--ds-text-primary` | `#0F0F0F` | `#F5F6F7` |
| sys_color.text (文字).text-secondary | `--ds-text-secondary` | `#4A4A4A` | `#DBDBDB` |
| sys_color.text (文字).text-tertiary | `--ds-text-tertiary` | `#939393` | `#B2B2B2` |
| sys_color.text (文字).text-disabled | `--ds-text-disabled` | `#B2B2B2` | `#666666` |
| sys_color.text (文字).link | `--ds-link` | `#FF5841` | `#FF7A62` |
| sys_color.text (文字).link-hover | `--ds-link-hover` | `#FF7A62` | `#FF9A84` |
| sys_color.text (文字).link-pressed | `--ds-link-pressed` | `#D23628` | `#FF5841` |
| sys_color.text (文字).link-visited | `--ds-link-visited` | `#3738B4` | `#938BE6` |
| sys_color.text (文字).link-disabled | `--ds-link-disabled` | `#B2B2B2` | `#666666` |
| sys_color.border (线条).border-primary | `--ds-border-primary` | `#CCCCCC` | `#4F4F4F` |
| sys_color.border (线条).border-secondary | `--ds-border-secondary` | `#DBDBDB` | `#3A3A3A` |
| sys_color.border (线条).border-disabled | `--ds-border-disabled` | `rgb(15 15 15 / 0.0800)` | `rgb(255 255 255 / 0.0800)` |
| sys_color.border (线条).divider-primary | `--ds-divider-primary` | `#EBEBEB` | `#303030` |
| sys_color.border (线条).divider-secondary | `--ds-divider-secondary` | `#F5F6F7` | `#272727` |
| sys_color.background (填充).bg-primary | `--ds-bg-primary` | `#FFFFFF` | `#141414` |
| sys_color.background (填充).bg-secondary | `--ds-bg-secondary` | `#F5F6F7` | `#0A0A0A` |
| sys_color.background (填充).bg-tertiary | `--ds-bg-tertiary` | `#FFFFFF` | `#1D1E1F` |
| sys_color.background (填充).bg-quaternary | `--ds-bg-quaternary` | `#F5F6F7` | `#141414` |
| sys_color.background (填充).bg-hover | `--ds-bg-hover` | `rgb(15 15 15 / 0.0600)` | `rgb(255 255 255 / 0.0600)` |
| sys_color.background (填充).bg-pressed | `--ds-bg-pressed` | `rgb(15 15 15 / 0.1200)` | `rgb(255 255 255 / 0.1200)` |
| sys_color.background (填充).bg-disabled | `--ds-bg-disabled` | `rgb(15 15 15 / 0.0800)` | `rgb(255 255 255 / 0.0800)` |
| sys_color.background (填充).container-primary | `--ds-container-primary` | `#EBEBEB` | `#1D1E1F` |
| sys_color.background (填充).container-secondary | `--ds-container-secondary` | `#CCCCCC` | `#303030` |
| sys_color.background (填充).container-tertiary | `--ds-container-tertiary` | `#FFFFFF` | `#141414` |
| sys_color.background (填充).container-quaternary | `--ds-container-quaternary` | `#F5F6F7` | `#1D1E1F` |
| sys_color.background (填充).overlay-primary | `--ds-overlay-primary` | `rgb(0 0 0 / 0.5000)` | `rgb(0 0 0 / 0.5000)` |
| sys_color.background (填充).overlay-secondary | `--ds-overlay-secondary` | `rgb(0 0 0 / 0.7000)` | `rgb(0 0 0 / 0.7000)` |
| sys_color.background (填充).overlay-tertiary | `--ds-overlay-tertiary` | `rgb(0 0 0 / 0.3000)` | `rgb(0 0 0 / 0.3000)` |
| sys_color.background (填充).overlay-loading | `--ds-overlay-loading` | `rgb(255 255 255 / 0.6000)` | `rgb(0 0 0 / 0.6000)` |
| sys_color.support (功能).info | `--ds-info` | `#3E5FE5` | `#5276EA` |
| sys_color.support (功能).info-hover | `--ds-info-hover` | `#5276EA` | `#7596EF` |
| sys_color.support (功能).info-pressed | `--ds-info-pressed` | `#243EBF` | `#3E5FE5` |
| sys_color.support (功能).info-active | `--ds-info-active` | `#E8F0FF` | `#202746` |
| sys_color.support (功能).success | `--ds-success` | `#23A847` | `#41B95D` |
| sys_color.support (功能).success-hover | `--ds-success-hover` | `#41B95D` | `#63CC78` |
| sys_color.support (功能).success-pressed | `--ds-success-pressed` | `#17913B` | `#23A847` |
| sys_color.support (功能).success-active | `--ds-success-active` | `#E8FFEA` | `#203525` |
| sys_color.support (功能).warning | `--ds-warning` | `#F89402` | `#F9AC31` |
| sys_color.support (功能).warning-hover | `--ds-warning-hover` | `#F9AC31` | `#FBC45D` |
| sys_color.support (功能).warning-pressed | `--ds-warning-pressed` | `#CD7202` | `#F89402` |
| sys_color.support (功能).warning-active | `--ds-warning-active` | `#FFF9E8` | `#463622` |
| sys_color.support (功能).danger | `--ds-danger` | `#D2211E` | `#DC4A41` |
| sys_color.support (功能).danger-hover | `--ds-danger-hover` | `#DC4A41` | `#E47167` |
| sys_color.support (功能).danger-pressed | `--ds-danger-pressed` | `#B11416` | `#D2211E` |
| sys_color.support (功能).danger-active | `--ds-danger-active` | `#FFECE8` | `#422822` |

基础色阶完整保留在 tokens.json，源变量到 CSS 名称的对应也在其中；原始 Figma 变量 ID 未写入代码。透明色保留 alpha，不能只取 hex 丢失透明度。

### 按钮和链接的字色

原始品牌主色配白色小字的对比度不足。原色和原始 on-primary 值保留；默认 Element Plus 实心按钮按各状态的实际背景选择深色或白色文字，并生成对应文字变量。主色普通文本链接使用 `--ds-link-readable`；不要把原始品牌色直接当作所有小字的颜色。

本规则只检查实心按钮文字和主色链接的颜色配对，不代表整套组件已通过无障碍验收。

## 圆角和间距

Modern 的数字按 px 使用，布局 theme 为 modern。rounded-r/rounded-rm 保留原名，不猜测其专属部位。

| 原变量 | CSS 变量 | 数值 |
|---|---|---|
| sys_radius.pill | `--ds-radius-pill` | 999px |
| sys_radius.rounded-s | `--ds-radius-rounded-s` | 8px |
| sys_radius.rounded-m | `--ds-radius-rounded-m` | 16px |
| sys_radius.rounded-L | `--ds-radius-rounded-l` | 24px |
| sys_radius.rounded-r | `--ds-radius-rounded-r` | 8px |
| sys_radius.rounded-rm | `--ds-radius-rounded-rm` | 16px |
| sys_padding.padding-s | `--ds-padding-s` | 12px |
| layout (页面布局).layout-vertical-m | `--ds-layout-vertical-m` | 16px |
| layout (页面布局).layout-horizontal-m | `--ds-layout-horizontal-m` | 20px |
| layout (页面布局).layout-content-vertical | `--ds-layout-content-vertical` | 16px |
| layout (页面布局).layout-content-horizontal | `--ds-layout-content-horizontal` | 20px |
| layout (页面布局).padding-0-12 | `--ds-padding-0-12` | 12px |

基础控件圆角使用 rounded-s（8px）；卡片和弹窗使用 rounded-m（16px）；较大容器可用 rounded-L（24px）；胶囊使用 pill（999px）。布局和内边距按对应变量使用，不把圆角标尺混作间距。

## 字体

表中为字号/行高，单位 px，数值来自两张截图。regular 按 400、medium 按 500 实现；未注明字重的 label/body/display 按 regular。字体家族沿用 Element Plus。

| 样式 | 字号/行高 | 字重 |
|---|---|---|
| label-s | 12/16 | 400 |
| label-m | 14/18 | 400 |
| body-s | 12/20 | 400 |
| body-m | 14/22 | 400 |
| body-l | 16/24 | 400 |
| title-s-regular | 14/22 | 400 |
| title-s-medium | 14/22 | 500 |
| title-m-regular | 16/24 | 400 |
| title-m-medium | 16/24 | 500 |
| title-l-regular | 20/28 | 400 |
| title-l-medium | 20/28 | 500 |
| headline-s-regular | 24/32 | 400 |
| headline-s-medium | 24/32 | 500 |
| headline-m-regular | 28/36 | 400 |
| headline-m-medium | 28/36 | 500 |
| headline-l-regular | 32/40 | 400 |
| headline-l-medium | 32/40 | 500 |
| display-s | 36/44 | 400 |
| display-m | 46/54 | 400 |
| display-l | 58/66 | 400 |

每种样式提供 `.ds-样式名` 类和 `--ds-样式名-font-size / line-height / font-weight` 变量；例如正文用 `.ds-body-m`。不把 display-m 的 46 改成 48，也不修改截图中的行高。

## 阴影

| 设计变量 | 使用的 Element Plus 变量 |
|---|---|
| `--ds-shadow-default` | `--el-box-shadow` |
| `--ds-shadow-light` | `--el-box-shadow-light` |
| `--ds-shadow-lighter` | `--el-box-shadow-lighter` |
| `--ds-shadow-dark` | `--el-box-shadow-dark` |

映射文件不重写这些库阴影值，也不将设计阴影反向映射回库变量，避免循环引用。

## 修改和适配

调整配色、圆角或文字参数时修改 tokens.json 并重新生成；颜色的 hover/pressed 等状态及浅深值一起维护。较新浏览器使用 color-mix 动态计算库色阶；不支持时使用生成的固定色阶，改色后需要重新生成。

库颜色、文字、背景、边框、圆角与字号映射在 element-plus.css；库未提供的运行时尺寸入口不声称已经覆盖。多端、国际化和 RTL 仍按相应 Skill 的规则实现及验证；本包不将 Vue 代码当作 React 或原生实现。

## 来源

- 颜色：Sunset.tokens.json。
- 圆角和布局：Modern.tokens.json。
- 字号与行高：用户提供的 label/body/title/headline/display 两张截图。
- 暗色表面层级和阴影接入：[Element Plus 暗色模式](https://element-plus.org/en-US/guide/dark-mode)。
- 主题接入：[Element Plus 主题定制](https://element-plus.org/en-US/guide/theming)。
- 本次核对的 Element Plus 版本：2.14.9；原始 Figma 文件/节点链接未提供，不编造链接。
