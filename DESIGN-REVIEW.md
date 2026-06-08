# 金蝶AI星辰交付集成平台 — 前端设计全面审查报告

> **审查范围**: 全部前端源码 | **技术栈**: Next.js 16 + shadcn/ui + Tailwind CSS v4 + TypeScript  
> **审查日期**: 2026-06-08 | **审查人**: AI Design Reviewer

---

## 📊 设计现状总览 (Current State Summary)

| 维度 | 现状 | 成熟度 |
|------|------|--------|
| **组件库** | shadcn/ui 60+ 组件（Button, Card, Dialog, Select, Sheet, Chart 等） | ⭐⭐⭐⭐ |
| **CSS 变量体系** | oklch 色彩空间，完整的 `:root` / `.dark` 双主题变量 | ⭐⭐⭐⭐ |
| **字体系统** | PingFang SC / Hiragino Sans GB 三级回退链 | ⭐⭐⭐ |
| **图标系统** | Lucide React 统一使用（无混用） | ⭐⭐⭐⭐⭐ |
| **动画体系** | globals.css 内含 8 套关键帧动画（待办/消息/流式） | ⭐⭐⭐⭐ |
| **品牌色/主色** | ❌ 未定义。`--primary: oklch(0.205 0 0)` 近乎纯黑 | ⭐ |
| **状态色语义化** | ❌ 分散在各页面硬编码，无统一映射 | ⭐⭐ |
| **暗色模式** | CSS 变量已定义但无切换入口（Toaster 固定 light） | ⭐ |
| **响应式** | 断点存在但不一致（sm:hidden/floating nav） | ⭐⭐⭐ |
| **设计 Token 文件** | 仅 globals.css，无独立 token 文档 | ⭐⭐ |

**总体成熟度: ★★★☆☆ (2.5/5)** — 组件基础扎实，但缺乏统一的设计语言和品牌表达。

---

## 🔴 关键配色问题 (Critical Color Issues)

### C1. 无品牌主色 — 整体灰白调
- **文件**: `src/app/globals.css:65`
- **问题**: `--primary: oklch(0.205 0 0)` 是近乎纯黑的颜色，没有任何品牌特征。金蝶作为企业级 SaaS 产品应有明确的品牌色。
- **严重度**: 🔴 致命
- **现状**:
  ```css
  --primary: oklch(0.205 0 0);      /* ≈ #222 */
  --primary-foreground: oklch(0.985 0 0); /* ≈ #FFF */
  ```
- **建议**: 引入金蝶品牌蓝或定义一个有辨识度的主色，例如:
  ```css
  --primary: oklch(0.45 0.18 250);       /* 品牌蓝 */
  --primary: oklch(0.55 0.2 260);        /* 活力蓝 */
  ```

### C2. Sidebar 激活态硬编码蓝色 — 与 CSS 变量脱节
- **文件**: `src/components/sidebar.tsx:177`
- **问题**: 侧边栏导航激活态使用 `bg-blue-50 text-blue-600` 硬编码 Tailwind 类，而不是使用 `bg-primary/10 text-primary` CSS 变量。
- **严重度**: 🔴 高
- **代码**:
  ```tsx
  className={`flex items-center rounded-lg transition-colors ${
    isActive
      ? 'bg-blue-50 text-blue-600'           // ← 硬编码
      : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
  }`}
  ```
- **建议**:
  ```tsx
  ? 'bg-primary/10 text-primary font-medium'
  ```

### C3. Dashboard 页面颜色完全失控
- **文件**: `src/app/(main)/dashboard/page.tsx`
- **问题**: 数据看板页面使用了大量硬编码颜色值，与设计系统完全脱节。至少发现 **7 种不同** 的硬编码颜色：
  - `text-green-600` (line 240, 319, 336, 339)
  - `text-red-600` (line 241, 321, 342)
  - `text-blue-600` (line 359)
  - `text-emerald-600` (line 382)
  - `text-orange-500` (line 395)
  - `text-slate-500` (line 260)
  - `text-gray-900` (line 259)
- **严重度**: 🔴 致命
- **具体案例 — KPI 卡片图标颜色混乱**:

  | 指标 | 图标颜色 | 问题 |
  |------|----------|------|
  | 客户总数 | `text-gray-400` | 中性 ✅ |
  | 上线率 | `text-green-500` | 语义绿 ✅ |
  | 验收率 | `text-blue-500` | 为什么是蓝？❌ |
  | 1月上线率 | `text-emerald-500` | 又一个绿色变体？❌ |
  | 4月上线率 | `text-orange-500` | 语义橙 ✅ 但与其他不协调 |
- **图表硬编码 hex 值** (line 218-228):
  ```tsx
  const onlinePieData = [
    { name: '已上线', value: ..., fill: '#86efac' },   // ← 硬编码
    { name: '未上线', value: ..., fill: '#fca5a5' },
    { name: '延期上线', value: ..., fill: '#93c5fd' },
  ];
  ```
- **顾问排行条形图动态 RGB 计算** (line 701-706):
  ```tsx
  const r = Math.round(34 + t * (239 - 34));
  const g = Math.round(197 + t * (68 - 197));
  const b = Math.round(94 + t * (68 - 94));
  const barColor = `rgb(${r}, ${g}, ${b})`;  // ← 运行时计算，无法保证可访问性
  ```
- **建议**: 定义语义色 CSS 变量并全局引用：
  ```css
  :root {
    --status-success: oklch(0.72 0.19 149);
    --status-warning: oklch(0.75 0.18 55);
    --status-error: oklch(0.63 0.24 27);
    --status-info: oklch(0.62 0.20 251);
    --chart-success: oklch(0.72 0.19 149);
    --chart-warning: oklch(0.78 0.15 65);
    --chart-error: oklch(0.63 0.24 27);
    --chart-info: oklch(0.62 0.20 251);
  }
  ```

### C4. Home 聊天页独立色彩体系
- **文件**: `src/app/(main)/home/page.tsx`
- **问题**: 智能助手页面使用了完全独立的色彩方案 (`slate-*`, `blue-500`, `blue-400`)，与其他页面风格割裂。
- **严重度**: 🟠 中
- **具体表现**:
  - 背景: `bg-gradient-to-b from-slate-50 to-white` (line 490) — 其他页面用 `bg-gray-50`
  - 用户消息气泡: `bg-blue-500 text-white` (line 600) — 独立硬编码
  - 模式切换激活态: `text-blue-600` (line 509, 521)
  - 发送按钮: `bg-blue-500 hover:bg-blue-600` (line 700)

### C5. 登录按钮硬编码蓝色
- **文件**: `src/app/login/page.tsx:95`
- **问题**: `<Button className="w-full bg-blue-600 hover:bg-blue-700">` 直接覆盖样式而非使用 Button variant
- **严重度**: 🟠 中

### C6. Toaster 固定亮色主题
- **文件**: `src/app/layout.tsx:38`
- **问题**: `<Toaster position="top-center" richColors duration={2000} theme="light" />` 强制 light 主题，即使定义了 `.dark` CSS 变量也无法使用
- **严重度**: 🟠 中

---

## 🔴 关键布局问题 (Critical Layout Issues)

### L1. 双侧边栏实现并存 — 架构冗余
- **涉及文件**:
  - `src/components/sidebar.tsx` (286行，自定义实现)
  - `src/components/ui/sidebar.tsx` (725行，shadcn/ui 完整版)
- **问题**: 项目中同时存在两套侧边栏组件。实际使用的是自定义的 `sidebar.tsx`，而 shadcn/ui 的 `sidebar.tsx` 完全闲置。造成：
  1. 代码维护成本翻倍
  2. 新开发者会混淆该用哪个
  3. shadcn/ui sidebar 提供的 `SidebarProvider`、cookie 记忆、键盘快捷键等高级功能全部浪费
- **严重度**: 🔴 高
- **建议**: 迁移到 shadcn/ui sidebar 或删除未使用的 `ui/sidebar.tsx`

### L2. 主内容区 margin-left 偏移方案脆弱
- **文件**: `src/app/(main)/layout.tsx:82-84`
- **问题**: 使用 `ml-0 sm:ml-16/sm:ml-[200px]` 来为侧边栏让出空间，而非使用 padding-left 或 proper sidebar-inset 模式
  ```tsx
  <main className={`flex-1 overflow-auto transition-all duration-300 ${
    sidebarCollapsed ? 'sm:ml-16' : 'sm:ml-[200px]'
  } ml-0`}>
  ```
- **问题**:
  - 断点变化时布局跳变（mobile 用 ml-0，desktop 才突变到 ml-200）
  - 无法利用 CSS grid 的 intrinsic 能力
  - 侧边栏宽度变化时需要 JS 协调
- **严重度**: 🔴 高
- **建议**: 使用 shadcn/ui 的 `SidebarInset` 组件或改用 `pl-[--sidebar-width]` CSS 变量方案

### L3. 移动端 FloatingNav 体验隐患
- **文件**: `src/components/floating-nav.tsx`
- **问题**: 
  - FAB 悬浮按钮 z-index 为 `z-[70]`，可能遮挡其他固定元素
  - 拖拽吸附逻辑复杂（~170 行），增加了维护成本
  - 菜单宽度固定 `220px`（line 287），在小屏设备上可能过宽
  - 无 ARIA label 标识拖拽区域
- **严重度**: 🟠 中

### L4. 页面容器宽度/内边距不一致
- **涉及文件**: 所有 page.tsx

| 页面 | 外层容器 | 内边距 | 最大宽度 |
|------|---------|--------|--------|
| Dashboard | `min-h-screen p-4 sm:p-6` | 16px/24px | 无限制 |
| Customers | `min-h-screen p-4 sm:p-6` | 16px/24px | 无限制 |
| Commissions | `h-full p-6` | 24px | 无限制 |
| Workbench | `p-4 md:p-6` | 16px/24px | 无限制 |
| Schedule | `h-full flex flex-col bg-gray-50` | 无（内部 px-6） | max-w-6xl |
| Todos | `px-6 pt-6 pb-6` | 24px | 无限制 |
| Home (Chat) | `max-w-3xl mx-auto` | 自定义 | 48rem |

- **问题**: 无统一的页面容器组件，每个页面自行决定 padding 和 max-width，导致视觉节奏不一致。
- **严重度**: 🟠 中

### L5. 同步弹窗手写 DOM 实现
- **文件**: `src/app/(main)/customers/page.tsx:594-725`
- **问题**: 客户同步弹窗使用原生 `<div class="fixed inset-0">` 手写实现，而非复用已有的 Dialog 组件。缺少：
  - 键盘焦点陷阱（focus trap）
  - Escape 关闭
  - 背景点击关闭（仅部分实现）
  - 动画一致性
- **严重度**: 🟠 中

### L6. Dashboard 手写下拉菜单绕过组件系统
- **文件**: `src/app/(main)/dashboard/page.tsx:579-632`
- **问题**: "未上线项目分布" 的两个筛选下拉菜单完全手动实现：
  ```tsx
  <button onClick={() => {
    const el = document.getElementById('unlaunched-impl-dropdown');
    if (el) el.classList.toggle('hidden');  // ← 直接操作 DOM
  }} />
  <div id="unlaunched-impl-dropdown" className="hidden absolute ...">...</div>
  ```
  这绕过了 Select/DropdownMenu 组件，丢失了：
  - 键盘导航
  - 点击外部自动关闭
  - 无障碍访问
- **严重度**: 🟠 中

---

## 🟡 组件一致性问题 (Component Consistency)

### CC1. 加载状态实现方式不统一
- **问题**: 全项目至少存在 **4 种不同的加载模式**：

  | 方式 | 文件 | 代码 |
  |------|------|------|
  | 原生 div spinner | dashboard:249, customers:251, commissions:730 | `<div className="animate-spin rounded-full h-8 w-8 border-b-2 border-gray-900"></div>` |
  | Lucide Loader2 icon | layout.tsx:61, home:703, todos:450 | `<Loader2 className="w-6 h-6 animate-spin ...">` |
  | 简单文本 | login:49, page.tsx:16 | `<p className="text-slate-500">正在加载...</p>` |
  | Skeleton 组件 | `ui/skeleton.tsx` 已定义但**几乎未被任何页面使用** |
  | Sonner toast.loading | 部分场景使用 |

- **严重度**: 🟠 中高
- **建议**: 统一使用 `<Skeleton />` 或封装 `<PageLoading />` 组件

### CC2. 空状态处理碎片化
- **问题**: Empty 组件已定义（`ui/empty.tsx`），含 Empty/EmptyHeader/EmptyTitle/EmptyDescription/EmptyMedia/EmptyContent 完整语义结构，但实际页面中空状态五花八门：

  | 页面 | 空状态实现 |
  |------|-----------|
  | Dashboard (line 460, 520) | `<p className="text-sm text-gray-400 text-center py-8">暂无数据</p>` |
  | Customers (line 387-391) | Card 包裹的 "暂无客户数据..." |
  | Commissions (line 857, 1073) | Card 包裹的 "本月暂无..." / "未找到匹配的客户" |
  | Workbench (line 480-482) | `<div className="text-center py-12 text-muted-foreground">暂无待办流程</div>` |
  | Todos (line 512-516, 707-717) | `<p className="text-sm text-muted-foreground py-6 text-center">暂无待办事项</p>` |
  | Login | 无空状态（不适用） |

- **严重度**: 🟡 中
- **建议**: 统一使用 `<Empty>` 组件

### CC3. Badge 状态色用法混乱
- **Badge 组件定义了 4 个 variant**: default, secondary, destructive, outline**
- **但页面中大量使用内联类覆盖**:

  | 场景 | 用法 | 应改为 |
  |------|------|--------|
  | 上线状态 `customers/page:416` | `className="bg-green-100 text-green-700"` | variant + 语义色变量 |
  | 未上线 `customers/page:416` | `className="bg-red-100 text-red-600"` | variant + 语义色变量 |
  | 已验收 `customers/page:420` | `className="bg-purple-100 text-purple-700"` | 新增 status-accepted |
  | 版本号 `customers/page:428` | `className="bg-blue-50 text-blue-700 border-blue-200"` | variant="outline" |
  | 待审核 `commissions:676` | `className="bg-yellow-100 text-yellow-800 border-yellow-300"` | 内联 |
  | 已通过 `commissions:678` | `className="bg-green-100 text-green-800 border-green-300"` | 内联 |
  | 已驳回 `commissions:680` | `className="bg-red-100 text-red-800 border-red-300"` | 内联 |
  | 流程类型 `workbench:59-61` | `color: 'bg-orange-100 text-orange-700'` | 配置对象驱动 |

- **严重度**: 🟠 中高
- **建议**: 扩展 Badge variant 或创建 `status-badge` 工具函数

### CC4. 分页控件原生 select 元素
- **文件**: `src/app/(main)/customers/page.tsx:351-360`
- **问题**: "每页显示数量" 使用原生 `<select>` 而非项目的 Select 组件：
  ```tsx
  <select
    className="text-sm border rounded-md px-2 py-1.5 bg-background text-foreground"
    value={pageSize}
    onChange={(e) => { ... }}
  >
    <option value={50}>每页50</option>
  </select>
  ```
- **严重度**: 🟡 低（功能可用但视觉不统一）

### CC5. 按钮尺寸/风格随意覆盖
- **问题**: 多处直接通过 className 覆盖 Button 组件的预设样式：

  | 位置 | 覆盖内容 | 问题 |
  |------|-----------|------|
  | login:95 | `bg-blue-600 hover:bg-blue-700` | 应定义 variant="brand" |
  | commissions:761 | `border-orange-300 text-orange-600 hover:bg-orange-50` | 临时样式 |
  | commissions:897 | `bg-green-600 hover:bg-green-700 h-7` | 尺寸/颜色都自定义 |
  | commissions:910 | `variant="destructive"` | 这个是对的 ✅ |
  | dashboard:577-584 | `text-xs h-7` | 尺寸非标准 |
  | workbench:781 | `bg-green-600` | 硬编码 |

- **严重度**: 🟡 中

---

## 🟡 交互体验优化建议 (UX Improvements)

### U1. 缺少骨架屏 (Skeleton Loading)
- **现状**: 所有列表页首次加载只显示一个旋转 spinner，内容加载后突然出现，造成布局偏移（CLS）
- **影响页面**: Dashboard, Customers, Commissions, Workbench, Schedule, Todos
- **建议优先级**: 高
- **工作量**: M
- **方案**: 在数据加载期间渲染与真实 UI 结构一致的 Skeleton 占位符：
  ```tsx
  // 替换现有的 <div className="animate-spin...">
  {loading && (
    <div className="space-y-4">
      {[1,2,3,4,5].map(i => (
        <Card key={i}><CardContent className="h-24 animate-pulse bg-muted/30" /></Card>
      ))}
    </div>
  )}
  ```

### U2. Dashboard Tooltip 样式硬编码
- **文件**: `dashboard/page.tsx:435, 449, 548`
- **问题**: Recharts Tooltip 的 `contentStyle` 直接写 inline style：
  ```tsx
  contentStyle={{ borderRadius: '8px', border: '1px solid #e5e7eb', fontSize: '13px' }}
  ```
  而非使用已安装的 `ChartTooltipContent` 组件
- **建议优先级**: 中
- **工作量**: S

### U3. 缺少键盘快捷键提示
- **现状**: 仅 shadcn/ui sidebar 定义了 `Ctrl+B` 切换侧边栏（sidebar.tsx:97-110），其他页面无快捷键
- **缺失**:
  - Dashboard: 无快捷键筛选
  - Todos: 无快捷键新增待办 (`Cmd/Ctrl+N`)
  - Customers: 无快捷键聚焦搜索
  - Chat: 已有空格录音（创新 👍）
- **建议优先级**: 低
- **工作量**: M

### U4. 表格无排序/列宽调整/列固定
- **文件**: Customers 页面使用 Card 网格而非 Table 组件
- **问题**:
  - 无法按列排序
  - 无法调整列宽
  - 无法固定关键列
  - 大量数据时性能不如 table 布局
- **建议优先级**: 中（视数据量而定）
- **工作量**: L

### U5. 对话页面空格键冲突风险
- **文件**: `home/page.tsx:178-244`
- **问题**: 全局监听 Space 键作为语音输入触发器，但：
  - 与输入框内空格输入冲突（已有判断 line 191，但逻辑脆弱）
  - 无法在聊天中使用多词空格分隔的语言（如英文）
  - 屏幕阅读器用户无法通过空格翻页
- **建议优先级**: 中
- **工作量**: M（改为专用按钮触发）

### U6. 缺少错误边界 (Error Boundary)
- **现状**: API 请求失败时仅有 `console.error` 和局部 toast，无页面级错误降级 UI
- **影响**: 网络异常/接口报错时用户体验差
- **建议优先级**: 中
- **工作量**: S（Next.js error boundary + fallback UI）

### U7. 进度条/动画过度使用 JS 控制
- **文件**: `globals.css` 定义了 310 行动画
- **问题**: 过多的 JavaScript 动画（待办的 slide-down/shrink/completed-in/reopening）虽然精致但增加了包体积和维护成本。部分动画可通过 CSS `@starting-style` 或 `view-transition-name` 简化
- **建议优先级**: 低
- **工作量**: S

---

## 📋 设计系统改进路线图 (Design System Roadmap)

### P0 — 紧急修复 (1-2天 each)

| # | 改进项 | 工作量 | 影响 | 说明 |
|---|--------|------|------|------|
| P0-1 | **引入品牌主色** | S | 🔴致命 | 在 `globals.css` 的 `:root` 中定义 `--primary` 为品牌蓝色（推荐 oklch 0.45~0.55 色相 220~270） |
| P0-2 | **统一 Sidebar 激活色** | S | 🔴高 | 将 `sidebar.tsx:177` 的 `bg-blue-50 text-blue-600` 改为 `bg-primary/10 text-primary` |
| P0-3 | **Dashboard 颜色重构** | M | 🔴致命 | 创建 semantic color CSS 变量（success/warning/error/info），替换所有硬编码的 `text-*-600` 和图表 `#hex` 值 |
| P0-4 | **登录按钮标准化** | S | 🟠中 | 移除 `className="bg-blue-600..."`，改用 `variant` 或新增 `"brand"` variant |

### P1 — 短期改进 (2-3天 each)

| # | 改进项 | 工作量 | 影响 | 说明 |
|---|--------|------|------|------|
| P1-1 | **统一 Loading 状态** | M | 🟠中高 | 封装 `<PageSkeleton>` 和 `<TableSkeleton>` 组件，替换所有 spinner |
| P1-2 | **统一空状态** | S | 🟡中 | 所有页面使用 `<Empty>` 组件，保持一致的空状态插图和文案语气 |
| P1-3 | **Status Badge 语义化** | M | 🟠中高 | 扩展 Badge variant 或创建 `getStatusBadge(status)` 工具函数，集中管理 10+ 种状态色 |
| P1-4 | **迁移到手写 Dropdown** | S | 🟠中 | Dashboard 的两个手写下拉替换为 Select/DropdownMenu；Customers 同步弹窗替换为 Dialog |
| P1-5 | **容器组件化** | S | 🟠中 | 创建 `<PageContainer>` 统一 padding/max-width/标题区模式 |

### P2 — 中期优化 (3-5天 each)

| # | 改进项 | 工作量 | 影响 | 说明 |
|---|--------|------|------|------|
| P2-1 | **侧边栏架构统一** | L | 🔴高 | 决策：保留自定义 sidebar 并补齐功能 vs 全面迁移到 shadcn/ui sidebar。推荐后者 |
| P2-2 | **暗色模式启用** | M | 🟠中 | 引入 `next-themes` 或简单 toggle，Toaster 改为 `theme="system"` |
| P2-3 | **Chart 组件深度集成** | M | 🟠中 | 全面使用 `ChartContainer` + `ChartConfig` 替代手写 `fill="#"` 和 `contentStyle={{}}` |
| P2-4 | **Typography 规范化** | S | 🟡低 | 补充 heading scale（text-xl ~ text-xs 的 line-height/letter-spacing/weight），建立 `--spacing-*` 间距标尺 |
| P2-5 | **表单页重构为 Table** | L | 🟡中 | Customers 页面增加 Table 视图模式（可选切换），支持排序/列宽/固定列 |

### P3 — 锦上添花 (可选)

| # | 改进项 | 工作量 | 影响 | 说明 |
|---|--------|------|------|------|
| P3-1 | **View Transition API** | M | 🟡低 | 页面切换/路由变化时的平滑过渡动画 |
| P3-2 | **微交互打磨** | M | 🟡低 | 按钮 ripple 效果、卡片 hover lift、list item stagger animation |
| P3-3 | **无障碍审计** | S | 🟡中 | 键盘导航链、ARIA labels、屏幕阅读器测试、对比度达标（WCAG 2.1 AA） |
| P3-4 | **设计 Token 文档** | S | 🟡低 | 从 globals.css 提取为 `tokens.css` 或 design-tokens.json，供团队参考 |

---

## 附录：文件清单索引

| 类别 | 文件路径 | 行数 |
|------|----------|------|
| **设计核心** | `src/app/globals.css` | 310 |
| **根布局** | `src/app/layout.tsx` | 43 |
| **主布局** | `src/app/(main)/layout.tsx` | 94 |
| **自定义侧边栏** | `src/components/sidebar.tsx` | 286 |
| **shadcn 侧边栏** | `src/components/ui/sidebar.tsx` | 725 |
| **悬浮导航** | `src/components/floating-nav.tsx` | 348 |
| **Dashboard** | `src/app/(main)/dashboard/page.tsx` | 749 |
| **智能助手** | `src/app/(main)/home/page.tsx` | 714 |
| **客户列表** | `src/app/(main)/customers/page.tsx` | 728 |
| **提成管理** | `src/app/(main)/commissions/page.tsx` | 1620 |
| **流程中心** | `src/app/(main)/workbench/page.tsx` | 857 |
| **日程排期** | `src/app/(main)/schedule/page.tsx` | 719 |
| **待办事项** | `src/app/(main)/todos/page.tsx` | 946 |
| **登录** | `src/app/login/page.tsx` | 109 |
| **首页重定向** | `src/app/page.tsx` | 19 |
| **UI/Button** | `src/components/ui/button.tsx` | 62 |
| **UI/Card** | `src/components/ui/card.tsx` | 92 |
| **UI/Input** | `src/components/ui/input.tsx` | 21 |
| **UI/Table** | `src/components/ui/table.tsx` | 116 |
| **UI/Badge** | `src/components/ui/badge.tsx` | 46 |
| **UI/Tabs** | `src/components/ui/tabs.tsx` | 66 |
| **UI/Select** | `src/components/ui/select.tsx` | 190 |
| **UI/Dropdown** | `src/components/ui/dropdown-menu.tsx` | 258 |
| **UI/Sheet** | `src/components/ui/sheet.tsx` | 139 |
| **UI/Dialog** | `src/components/ui/dialog.tsx` | 143 |
| **UI/Tooltip** | `src/components/ui/tooltip.tsx` | 61 |
| **UI/Chart** | `src/components/ui/chart.tsx` | 357 |
| **UI/Empty** | `src/components/ui/empty.tsx` | 104 |
| **UI/Skeleton** | `src/components/ui/skeleton.tsx` | 13 |
| **工具函数** | `src/lib/utils.ts` | 6 |

---

> **总结**: 项目拥有良好的组件基础（shadcn/ui 60+）和 CSS 变量框架，但在「**品牌表达**」和「**设计语言一致性**」上存在明显断层。最关键的三个行动项是：**(1) 定义品牌主色** → **(2) Dashboard 颜色重构** → **(3) 统一 loading/empty/status 组件**。完成这三项即可将设计成熟度从 2.5 提升至 3.5+。
