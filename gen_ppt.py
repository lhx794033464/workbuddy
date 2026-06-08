# -*- coding: utf-8 -*-
"""
金蝶AI星辰交付集成平台 - 竞赛演示PPT生成器
主题: 权限差异化设计 + AI驱动的流程优化
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Cm, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.chart.data import CategoryChartData
import os

# ============================================================
# 全局配色方案 (科技蓝 + 企业紫)
# ============================================================
PRIMARY = RGBColor(0x1A, 0x56, 0xDB)       # 主色 - 科技蓝
PRIMARY_DARK = RGBColor(0x0D, 0x3B, 0xA5)   # 深蓝
SECONDARY = RGBColor(0x7C, 0x3A, 0xED)      # 辅助色 - 紫罗兰
ACCENT = RGBColor(0x00, 0xD4, 0xFF)         # 强调色 - 青蓝
SUCCESS = RGBColor(0x10, 0xB9, 0x81)        # 成功绿
WARNING = RGBColor(0xF5, 0x9E, 0x0B)        # 警告橙
DANGER = RGBColor(0xEF, 0x44, 0x44)          # 危险红
BG_DARK = RGBColor(0x0F, 0x17, 0x2A)         # 深色背景
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)        # 浅色背景
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)      # 深色文字
TEXT_LIGHT = RGBColor(0xF1, 0xF5, 0xF9)     # 浅色文字
GRAY = RGBColor(0x94, 0xA3, 0xB8)            # 灰色
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x00, 0x00, 0x00)

# 幻灯片尺寸 16:9
W = Emu(12192000)  # 13.333 inches in EMU
H = Emu(6858000)   # 7.5 inches in EMU

prs = Presentation()
prs.slide_width = W
prs.slide_height = H


def add_bg(slide, color=BG_LIGHT):
    """添加纯色背景"""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_gradient_bar(slide, top=False, height=Cm(2)):
    """添加渐变装饰条"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0, 0 if top else prs.slide_height - height,
        prs.slide_width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY if top else PRIMARY_DARK
    shape.line.fill.background()
    return shape


def add_text(slide, left, top, width, height, text, font_size=18,
             font_color=TEXT_DARK, bold=False, alignment=PP_ALIGN.LEFT,
             font_name='Microsoft YaHei', italic=False):
    """添加文本框"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    p.font.italic = italic
    p.alignment = alignment
    return txBox


def add_shape_with_text(slide, shape_type, left, top, width, height,
                        text='', fill_color=WHITE, font_color=TEXT_DARK,
                        font_size=14, bold=False, align=PP_ALIGN.CENTER):
    """添加带文字的形状"""
    shape = slide.shapes.add_shape(shape_type, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = GRAY
    shape.line.width = Pt(1)
    # 文字
    tf = shape.text_frame
    tf.word_wrap = True
    tf.paragraphs[0].alignment = align
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = 'Microsoft YaHei'
    try:
        shape.text_frame.paragraphs[0].space_before = Pt(0)
        shape.text_frame.paragraphs[0].space_after = Pt(0)
    except:
        pass
    return shape


def add_rounded_rect(slide, left, top, width, height, text='',
                     fill_color=WHITE, font_color=TEXT_DARK,
                     font_size=12, bold=False, border_color=None):
    """添加圆角矩形卡片"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()

    # 调整圆角
    shape.adjustments[0] = 0.08

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Cm(0.4)
    tf.margin_right = Cm(0.4)
    tf.margin_top = Cm(0.25)
    tf.margin_bottom = Cm(0.25)

    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = font_color
    run.font.bold = bold
    run.font.name = 'Microsoft YaHei'
    return shape


def add_icon_text_card(slide, left, top, width, height, icon_emoji, title,
                      desc_lines, accent_color=PRIMARY):
    """添加带图标和描述的卡片"""
    # 卡片背景
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    card.line.width = Pt(1)
    card.adjustments[0] = 0.06

    # 左侧彩色条
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                  left, top + Cm(0.15), Cm(0.08), height - Cm(0.3))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent_color
    bar.line.fill.background()

    # 图标区域
    icon_box = add_text(slide, left + Cm(0.25), top + Cm(0.15),
                        Cm(1.2), Cm(1), icon_emoji, font_size=28,
                        font_color=accent_color, alignment=PP_ALIGN.CENTER)

    # 标题
    title_box = add_text(slide, left + Cm(1.35), top + Cm(0.18),
                         width - Cm(1.55), Cm(0.5), title,
                         font_size=14, font_color=TEXT_DARK, bold=True)

    # 描述
    y_offset = top + Cm(0.65)
    for line in desc_lines:
        desc_box = add_text(slide, left + Cm(0.25), y_offset,
                            width - Cm(0.5), Cm(0.4), f"• {line}",
                            font_size=10, font_color=RGBColor(0x64, 0x74, 0x87))
        y_offset += Cm(0.38)


def add_comparison_table(slide, left, top, width, height,
                         headers, rows, col_widths=None):
    """添加对比表格"""
    table_width = min(width, Cm(16))
    cols = len(headers)
    rows_count = len(rows) + 1

    table_shape = slide.shapes.add_table(rows_count, cols, left, top, table_width, height)
    table = table_shape.table

    # 设置列宽
    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    # 表头
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_DARK
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)
            p.font.color.rgb = WHITE
            p.font.bold = True
            p.font.name = 'Microsoft YaHei'
            p.alignment = PP_ALIGN.CENTER

    # 数据行
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.text = str(val)
            # 交替背景
            if i % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xF1, 0xF5, 0xF9)
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10)
                p.font.name = 'Microsoft YaHei'
                if j == 0:
                    p.font.bold = True
                    p.alignment = PP_ALIGN.LEFT
                else:
                    p.alignment = PP_ALIGN.CENTER

    return table_shape


# ============================================================
# 第1页：封面
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_bg(slide, BG_DARK)

# 装饰性大圆形背景
for cx, cy, r, alpha in [(Cm(-2), Cm(-2), Cm(10), 30),
                          (Cm(20), Cm(6), Cm(14), 20)]:
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, cx, cy, r, r)
    circle.fill.solid()
    circle.fill.fore_color.rgb = RGBColor(alpha, alpha + 40, 80)
    circle.line.fill.background()

# 主标题
add_text(slide, Cm(1.5), Cm(2.2), Cm(22), Cm(1.8),
         "金蝶AI星辰交付集成平台",
         font_size=48, font_color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# 副标题
add_text(slide, Cm(1.5), Cm(4.1), Cm(22), Cm(0.8),
         "基于 AI 的 ERP 实施顾问全栈 SaaS 解决方案",
         font_size=22, font_color=ACCENT, alignment=PP_ALIGN.CENTER, italic=True)

# 分隔线
line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                               Cm(7), Cm(5.05), Cm(11), Cm(0.04))
line.fill.solid()
line.fill.fore_color.rgb = SECONDARY
line.line.fill.background()

# 关键词标签
keywords = ["权限差异化设计", "AI 智能工作流", "流程自动化", "数据驱动决策"]
kw_start_x = Cm(3)
kw_y = Cm(5.5)
for kw in keywords:
    tag = add_rounded_rect(slide, kw_start_x, kw_y, Cm(4), Cm(0.75),
                           kw, fill_color=RGBColor(0x1E, 0x29, 0x3B),
                           font_color=ACCENT, font_size=13, bold=True,
                           border_color=RGBColor(0x33, 0x41, 0x55))
    kw_start_x += Cm(4.5)

# 底部信息
add_text(slide, Cm(1.5), Cm(6.6), Cm(22), Cm(0.5),
         "Next.js 16 · Supabase · Coze Agent · DeepSeek-V3 · 腾讯文档集成",
         font_size=11, font_color=GRAY, alignment=PP_ALIGN.CENTER)

# ============================================================
# 第2页：产品定位 — 从痛点出发
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "01  产品定位与核心价值", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

# 左侧：传统痛点
pain_title = add_text(slide, Cm(0.8), Cm(1.6), Cm(9), Cm(0.6),
                       "传统 ERP 交付的痛点", font_size=20,
                       font_color=DANGER, bold=True)

pains = [
    ("📊", "数据散落", "客户信息在 Excel / 微信群 / 腾讯文档间反复复制粘贴"),
    ("💰", "提成混乱", "Excel 公式计算易出错，人天统计靠回忆估算"),
    ("📅", "排期冲突", "多项目并行时靠人工协调，超期无人预警"),
    ("🤖", "工具割裂", "切换 5+ 个软件才能完成一天的工作流"),
]

y = Cm(2.3)
for emoji, title, desc in pains:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                   Cm(0.8), y, Cm(9.5), Cm(1.1))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0xFE, 0xF2, 0xF2)
    card.line.color.rgb = RGBColor(0xFD, 0xE4, 0xE4)
    card.line.width = Pt(1)
    card.adjustments[0] = 0.08

    add_text(slide, Cm(1), y + Cm(0.15), Cm(0.8), Cm(0.8),
             emoji, font_size=24)
    add_text(slide, Cm(1.85), y + Cm(0.12), Cm(8), Cm(0.45),
             title, font_size=14, font_color=DANGER, bold=True)
    add_text(slide, Cm(1.85), y + Cm(0.55), Cm(8), Cm(0.5),
             desc, font_size=11, font_color=RGBColor(0x99, 0x1B, 0x1B))
    y += Cm(1.2)

# 右侧：解决方案 → 中间箭头
arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                Cm(10.5), Cm(3.5), Cm(1.5), Cm(0.8))
arrow.fill.solid()
arrow.fill.fore_color.rgb = SECONDARY
arrow.line.fill.background()

# 右侧：解决方案
sol_title = add_text(slide, Cm(12.3), Cm(1.6), Cm(9), Cm(0.6),
                       "本平台的解决方案", font_size=20,
                       font_color=SUCCESS, bold=True)

solutions = [
    ("🔗", "一键同步", "从腾讯文档智能表格批量导入客户，Single Source of Truth"),
    ("🧮", "自动计提", "双模式引擎（按比例/按天），人天实时追踪，防超额"),
    ("📈", "热力图预警", "团队排期容量可视化，每人每天上限 2 个，超期红色告警"),
    ("🚀", "一体化工作台", "看板 + 客户 + 提成 + 日程 + 待办 + AI 助手，一站搞定"),
]

y = Cm(2.3)
for emoji, title, desc in solutions:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                   Cm(12.3), y, Cm(9.5), Cm(1.1))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0xEC, 0xFD, 0xF5)
    card.line.color.rgb = RGBColor(0xDC, 0xFC, 0xC7)
    card.line.width = Pt(1)
    card.adjustments[0] = 0.08

    add_text(slide, Cm(12.5), y + Cm(0.15), Cm(0.8), Cm(0.8),
             emoji, font_size=24)
    add_text(slide, Cm(13.35), y + Cm(0.12), Cm(8), Cm(0.45),
             title, font_size=14, font_color=SUCCESS, bold=True)
    add_text(slide, Cm(13.35), y + Cm(0.55), Cm(8), Cm(0.5),
             desc, font_size=11, font_color=RGBColor(0x06, 0x5F, 0x46))
    y += Cm(1.2)

# 底部一句话总结
summary_box = add_rounded_rect(slide, Cm(1), Cm(7), Cm(21), Cm(0.55),
                                "核心理念：将分散在微信群、Excel、腾讯文档中的交付工作流，收敛为一个结构化的数字工作台",
                                fill_color=RGBColor(0xEF, 0xF5, 0xFD),
                                font_color=PRIMARY_DARK, font_size=13,
                                border_color=PRIMARY)

# ============================================================
# 第3页：系统架构总览
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "02  系统架构总览", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

# 架构层次
layers = [
    ("前端展示层", ["Next.js 16 App Router", "shadcn/ui 组件库", "Tailwind CSS v4", "Recharts 数据可视化"],
     ACCENT, Cm(0.8)),
    ("业务逻辑层", ["API Routes (50+ 接口)", "Drizzle ORM 数据访问", "Zod 表单校验", "JWT + bcrypt 认证"],
     SECONDARY, Cm(4.5)),
    ("AI 能力层", ["Coze Agent 答疑智能体", "DeepSeek-V3 意图识别", "语音 ASR/TTS 双向转换", "SSE 流式对话"],
     WARNING, Cm(8.2)),
    ("数据存储层", ["Supabase (PostgreSQL)", "AWS S3 文件存储", "Tencent Docs MCP 集成", "Row-Level Security"],
     SUCCESS, Cm(11.9)),
]

for layer_name, items, color, y_pos in layers:
    # 层标题
    label = slide.shapes.add_shape(MSO_SHAPE.CHEVRON,
                                    Cm(0.5), y_pos, Cm(3.5), Cm(1.1))
    label.fill.solid()
    label.fill.fore_color.rgb = color
    label.line.fill.background()
    tf = label.text_frame
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = layer_name
    run.font.size = Pt(12)
    run.font.color.rgb = WHITE
    run.font.bold = True
    run.font.name = 'Microsoft YaHei'

    # 技术项
    x = Cm(4.2)
    for item in items:
        pill = add_rounded_rect(slide, x, y_pos + Cm(0.1), Cm(3.8), Cm(0.9),
                                 item, fill_color=RGBColor(0xF8, 0xFA, 0xFC),
                                 font_color=TEXT_DARK, font_size=10,
                                 border_color=color)
        x += Cm(4)

# 底部外部集成
ext_title = add_text(slide, Cm(0.8), Cm(6.35), Cm(5), Cm(0.5),
                     "外部系统集成:", font_size=13, font_color=TEXT_DARK, bold=True)

integrations = [("腾讯文档 MCP", "数据同步"), ("Coze 平台", "AI 答疑"),
               ("腾讯会议", "日程联动"), ("KBC 云之家", "解散审批")]
x = Cm(4)
for name, purpose in integrations:
    box = add_rounded_rect(slide, x, Cm(6.3), Cm(4), Cm(0.7),
                           f"{name} → {purpose}",
                           fill_color=RGBColor(0xED, 0xF2, 0xF7),
                           font_color=PRIMARY, font_size=10,
                           border_color=PRIMARY)
    x += Cm(4.3)

# ============================================================
# 第4页：权限体系架构（重点！）
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "03  权限差异化体系设计", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

add_text(slide, Cm(1), Cm(1.5), Cm(22), Cm(0.5),
         "四角色分层 × 五层防护 × 数据隔离", font_size=16,
         font_color=GRAY, alignment=PP_ALIGN.LEFT)

# 角色定义区
roles_data = [
    ("admin", "管理员", "全局视角、审核审批、用户管理、报表生成", DANGER),
    ("delivery", "交付顾问", "个人客户管理、实施日志、提成申报、日程排期", PRIMARY),
    ("qa", "答疑顾问", "答疑记录查看、客户跟进、待办管理", SECONDARY),
    ("other", "其他角色", "受限视图、只读部分模块", GRAY),
]

rx = Cm(0.6)
for role_key, role_name, desc, color in roles_data:
    # 角色卡片
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                   rx, Cm(2.1), Cm(4.9), Cm(1.6))
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = color
    card.line.width = Pt(2)
    card.adjustments[0] = 0.08

    # 角色图标圆圈
    icon_circle = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                         rx + Cm(0.2), Cm(2.25), Cm(0.7), Cm(0.7))
    icon_circle.fill.solid()
    icon_circle.fill.fore_color.rgb = color
    icon_circle.line.fill.background()
    add_text(slide, rx + Cm(0.2), Cm(2.33), Cm(0.7), Cm(0.54),
             {"admin": "👑", "delivery": "🛠️", "qa": "❓", "other": "👤"}.get(role_key, "•"),
             font_size=18, alignment=PP_ALIGN.CENTER)

    add_text(slide, rx + Cm(1), Cm(2.28), Cm(3.6), Cm(0.42),
             role_name, font_size=15, font_color=color, bold=True)
    add_text(slide, rx + Cm(1), Cm(2.72), Cm(3.6), Cm(0.9),
             desc, font_size=10, font_color=RGBColor(0x64, 0x74, 0x87))

    rx += Cm(5.1)

# 五层安全防护
sec_title = add_text(slide, Cm(0.6), Cm(3.9), Cm(22), Cm(0.5),
                     "五层安全防护机制", font_size=16, font_color=PRIMARY_DARK, bold=True)

security_layers = [
    ("L1", "Token 认证", "JWT + Bcrypt 12轮", "请求必须携带有效令牌"),
    ("L2", "二次验证", "DB is_active 校验", "token 解析后查库确认账号有效"),
    ("L3", "角色网关", "admin/user 分支", "服务端强制校验 role 字段"),
    ("L4", "所有权检查", "user_id 匹配", "PUT/DELETE 操作验证归属权"),
    ("L5", "RLS 数据隔离", "PostgreSQL 行级策略", "数据库层拦截跨租户查询"),
]

lx = Cm(0.6)
for level, name, tech, detail in security_layers:
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                  lx, Cm(4.4), Cm(3.95), Cm(1.85))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xF0, 0xF9, 0xFF)
    box.line.color.rgb = PRIMARY
    box.line.width = Pt(1)
    box.adjustments[0] = 0.06

    # 层级标签
    lvl_tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                      lx + Cm(0.15), Cm(4.52), Cm(0.65), Cm(0.36))
    lvl_tag.fill.solid()
    lvl_tag.fill.fore_color.rgb = PRIMARY
    lvl_tag.line.fill.background()
    add_text(slide, lx + Cm(0.15), Cm(4.53), Cm(0.65), Cm(0.34),
             level, font_size=9, font_color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

    add_text(slide, lx + Cm(0.9), Cm(4.53), Cm(2.9), Cm(0.38),
             name, font_size=12, font_color=PRIMARY_DARK, bold=True)
    add_text(slide, lx + Cm(0.15), Cm(4.95), Cm(3.65), Cm(0.32),
             tech, font_size=9, font_color=SECONDARY, bold=True)
    add_text(slide, lx + Cm(0.15), Cm(5.3), Cm(3.65), Cm(0.85),
             detail, font_size=9, font_color=RGBColor(0x64, 0x74, 0x87))

    lx += Cm(4.1)

# 数据隔离说明
iso_box = add_rounded_rect(slide, Cm(0.6), Cm(6.4), Cm(21.3), Cm(0.65),
                             "数据隔离范围：customers / follow_up_records / schedules / implementation_logs / commission_records "
                             "— 所有业务表按 user_id 过滤，管理员可跨用户查询",
                             fill_color=RGBColor(0xFF, 0xFB, 0xEB),
                             font_color=RGBColor(0x9A, 0x34, 0x12), font_size=11,
                             border_color=WARNING)

# ============================================================
# 第5页：管理员 vs 普通用户功能对比（核心亮点）
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "04  权限功能对比矩阵", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

add_text(slide, Cm(1), Cm(1.45), Cm(22), Cm(0.45),
         "同一个系统，两种完全不同的操作体验",
         font_size=15, font_color=GRAY, alignment=PP_ALIGN.LEFT)

# 对比表格
headers = ["功能模块", "管理员 (Admin)", "普通用户 (User)"]
rows = [
    ["数据看板", "全团队 KPI + 人天分布 + 顾问排行 + 未上线分布\n(管理层驾驶舱)", "仅显示个人 5 大 KPI + 上线/验收饼图\n(个人绩效仪表盘)"],
    ["提成管理", "审核工作台：待审核/已审核 tab 切换\n一键通过/驳回 + 备注反馈", "计提申报：输入人天 → 计算 → 提交审核\n补充申报 + 延期申请"],
    ["日程排期", "团队热力图：颜色编码容量\n余N个/满载 + 每人详情 ≥2标红", "个人日历：月历网格 + 每日日程标签\n添加日程 + 一键预订腾讯会议"],
    ["客户管理", "全量客户 CRUD + 重新分配归属\n导出全部数据 + 超期预警", "仅自己的客户列表 + 跟进记录\n同步腾讯文档 + 陈旧预警(>7天未跟进)"],
    ["用户管理", "完整 CRUD + 角色修改 + 启用/禁用\n禁止删除最后一个 Admin", "无入口 (重定向到 unauthorized 页面)"],
    ["流程中心", "审批端：查看所有申请\n通过/驳回群聊解散 + 排期协调", "发起端：提交解散申请(KBC截图)\n排期协调申请 + 提成跳转链接"],
    ["报表导出", "生成汇总报表(按顾问/月份)\n导出 Excel 全量数据", "无权限"],
    ["工具集", "全部工具可用", "可用（除管理员专属报表）"],
]

table_width = Cm(23)
col_widths = [Cm(4.5), Cm(9), Cm(9)]
add_comparison_table(slide, Cm(0.3), Cm(2), table_width, Cm(5),
                     headers, rows, col_widths)

# 底部高亮
hl = add_rounded_rect(slide, Cm(0.3), Cm(7.15), Cm(23), Cm(0.45),
                       "设计原则：同一页面根据 isAdmin 动态渲染不同组件 — dashboard:527 行条件分支 | sidebar:69 行菜单过滤 | commissions:1013 行审核面板",
                       fill_color=RGBColor(0xEB, 0xF5, 0xFF),
                       font_color=PRIMARY_DARK, font_size=11, border_color=PRIMARY)

# ============================================================
# 第6页：AI 驱动的流程优化（核心创新点）
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "05  AI 驱动的工作流革命", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

# 三大 AI 能力
ai_features = [
    {
        "title": "小蝶 AI 语音助手",
        "emoji": "🎤",
        "color": SECONDARY,
        "flow": ["按下空格键开始录音", "ASR 语音→文字转码",
                 "DeepSeek-V3 意图解析(300+行Prompt)",
                 "结构化 JSON: action + params",
                 "自动创建 待办/日程/日志",
                 "可选 TTS 语音确认反馈"],
        "highlight": "支持 5 类指令：\n创建待办 | 创建日程 | 记录人天\n查询客户 | 查询日程\n\n关键区分：\n'记一下'→待办\n'安排培训'→日程"
    },
    {
        "title": "Coze 答疑智能体",
        "emoji": "🤖",
        "color": PRIMARY,
        "flow": ["输入金蝶星辰产品问题",
                 "调用 Coze QA Agent API",
                 "知识库检索(productLineId=35)",
                 "SSE 流式输出回答内容",
                 "前端实时渲染 Markdown"],
        "highlight": "独立部署的 Coze 智能体\n对接金蝶云社区在线知识库\n覆盖星辰全模块使用场景\n\n每次仅发送当前问题\n避免历史缓存导致答非所问"
    },
    {
        "title": "腾讯文档自动同步",
        "emoji": "🔄",
        "color": SUCCESS,
        "flow": ["点击「同步」按钮触发",
                 "MCP 协议读取智能表格",
                 "分批获取(500条/批翻页)",
                 "新增/更新/重新分配/跳过",
                 "批量写入 customers 表"],
        "highlight": "MCP (Model Context Protocol)\n官方协议对接腾讯文档\n支持 query_space_node\nsearch_space_file\nsmartsheet.* 等 10+ 操作\n\nVIP 权限保障数据完整性"
    },
]

fx = Cm(0.5)
for feat in ai_features:
    # 卡片外框
    outer = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                    fx, Cm(1.55), Cm(7.3), Cm(5.6))
    outer.fill.solid()
    outer.fill.fore_color.rgb = WHITE
    outer.line.color.rgb = feat["color"]
    outer.line.width = Pt(2)
    outer.adjustments[0] = 0.04

    # 标题栏
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                     fx, Cm(1.55), Cm(7.3), Cm(0.85))
    header.fill.solid()
    header.fill.fore_color.rgb = feat["color"]
    header.line.fill.background()

    add_text(slide, fx + Cm(0.2), Cm(1.62), Cm(1), Cm(0.72),
             feat["emoji"], font_size=24, alignment=PP_ALIGN.CENTER)
    add_text(slide, fx + Cm(1.2), Cm(1.68), Cm(5.8), Cm(0.6),
             feat["title"], font_size=15, font_color=WHITE, bold=True)

    # 流程步骤 (左侧)
    step_y = Cm(2.5)
    for i, step in enumerate(feat["flow"]):
        # 步骤编号圆圈
        num = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                      fx + Cm(0.25), step_y, Cm(0.38), Cm(0.38))
        num.fill.solid()
        num.fill.fore_color.rgb = feat["color"]
        num.line.fill.background()
        add_text(slide, fx + Cm(0.25), step_y + Cm(0.03), Cm(0.38), Cm(0.34),
                 str(i + 1), font_size=10, font_color=WHITE,
                 bold=True, alignment=PP_ALIGN.CENTER)

        # 连接线
        if i < len(feat["flow"]) - 1:
            conn = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                           fx + Cm(0.42), step_y + Cm(0.36),
                                           Cm(0.02), Cm(0.38))
            conn.fill.solid()
            conn.fill.fore_color.rgb = RGBColor(0xCD, 0xCD, 0xCD)
            conn.line.fill.background()

        # 步骤文本
        add_text(slide, fx + Cm(0.72), step_y, Cm(6.3), Cm(0.4),
                 step, font_size=9.5, font_color=TEXT_DARK)
        step_y += Cm(0.43)

    # 高亮框 (右侧下方)
    hl_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                     fx + Cm(0.15), Cm(5), Cm(7), Cm(2))
    hl_box.fill.solid()
    hl_box.fill.fore_color.rgb = RGBColor(0xFA, 0xF5, 0xFF) if feat["color"] == SECONDARY else \
                                   RGBColor(0xEF, 0xF5, 0xFF) if feat["color"] == PRIMARY else \
                                   RGBColor(0xF0, 0xFD, 0xF4)
    hl_box.line.color.rgb = feat["color"]
    hl_box.line.width = Pt(1)
    hl_box.adjustments[0] = 0.06

    add_text(slide, fx + Cm(0.3), Cm(5.1), Cm(6.7), Cm(1.85),
             feat["highlight"], font_size=9.5, font_color=TEXT_DARK)

    fx += Cm(7.6)

# ============================================================
# 第7页：核心业务流程优化详解
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "06  四大核心业务流程优化", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

flows = [
    {
        "name": "提成计算引擎",
        "icon": "🧮",
        "before": "Excel 手工公式\n手动输入天数\n公式易出错\n无法追溯",
        "after": "双模式自动计算:\n• 比例模式: 总提成×(计提天/总天)\n• 按天模式: 财务100元/天 + 其他200元/天\n剩余可提控制 + 补充申报 + 延期调度",
        "color": DANGER,
    },
    {
        "name": "客户生命周期",
        "icon": "📋",
        "before": "信息散落各处\n跟进靠记忆\n超期无预警\n验收状态模糊",
        "after": "7维筛选体系\n超期红色告警\n陈旧跟进预警(>7天)\n腾讯文档一键同步\n上线率/验收率实时统计",
        "color": PRIMARY,
    },
    {
        "name": "审批工作流",
        "icon": "✅",
        "before": "口头沟通\n截图发微信\n状态不可追踪\n容易遗漏处理",
        "after": "三类型申请在线化:\n群聊解散(KBC截图)\n排期协调(期望日期)\n提成申报(跳转链接)\n管理员审核面板 tab 切换",
        "color": SECONDARY,
    },
    {
        "name": "团队排期可视化",
        "icon": "📅",
        "before": "人工协调排期\n冲突靠发现\n容量不透明\n忙闲不均衡",
        "after": "管理员热力图:\n绿色=空缺 / 红色=满载\n每人上限 2 个/天\n≥2 标红预警\n点击展开每位顾问详情",
        "color": SUCCESS,
    },
]

flow_x = Cm(0.4)
flow_idx = 0
for flow in flows:
    # 流程卡片
    fc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 flow_x, Cm(1.55), Cm(5.8), Cm(5.55))
    fc.fill.solid()
    fc.fill.fore_color.rgb = WHITE
    fc.line.color.rgb = flow["color"]
    fc.line.width = Pt(1.5)
    fc.adjustments[0] = 0.04

    # 图标+标题
    add_text(slide, flow_x + Cm(0.2), Cm(1.65), Cm(0.6), Cm(0.6),
             flow["icon"], font_size=26)
    add_text(slide, flow_x + Cm(0.85), Cm(1.72), Cm(4.6), Cm(0.48),
             flow["name"], font_size=15, font_color=flow["color"], bold=True)

    # Before 区域
    before_label = add_rounded_rect(slide, flow_x + Cm(0.15), Cm(2.25),
                                    Cm(5.5), Cm(0.38), "Before ❌",
                                    fill_color=RGBColor(0xFE, 0xF2, 0xF2),
                                    font_color=DANGER, font_size=10, bold=True)
    add_text(slide, flow_x + Cm(0.2), Cm(2.7), Cm(5.4), Cm(1.15),
             flow["before"], font_size=10, font_color=RGBColor(0x99, 0x1B, 0x1B))

    # 箭头
    arr = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW,
                                  flow_x + Cm(2.55), Cm(3.92), Cm(0.7), Cm(0.45))
    arr.fill.solid()
    arr.fill.fore_color.rgb = flow["color"]
    arr.line.fill.background()

    # After 区域
    after_label = add_rounded_rect(slide, flow_x + Cm(0.15), Cm(4.45),
                                   Cm(5.5), Cm(0.38), "After ✅",
                                   fill_color=RGBColor(0xEC, 0xFD, 0xF5),
                                   font_color=SUCCESS, font_size=10, bold=True)
    add_text(slide, flow_x + Cm(0.2), Cm(4.9), Cm(5.4), Cm(2.1),
             flow["after"], font_size=10, font_color=RGBColor(0x06, 0x5F, 0x46))

    flow_x += Cm(6)
    flow_idx += 1

# ============================================================
# 第8页：技术亮点与创新点
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "07  技术亮点与创新点", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

innovations = [
    ("双模 AI 对话", "交付助手模式(业务数据上下文)\nvs 答疑模式(Coze 知识库)\n一个界面两种能力",
     "同一 Chat UI 下,\nsystem prompt 自动注入\n不同上下文源"),
    ("意图解析引擎", "300+ 行 System Prompt\n日期规则 + 客户模糊匹配\n操作类型严格分类",
     "LLM 输出结构化 JSON\nswitch(action) 执行\n非硬编码关键词匹配"),
    ("SSE 流式桥接", "Coze 自定义 SSE 格式\n→ 统一 data: 格式\n→ 前端统一消费",
     "ReadableStream 转码\nsafeEnqueue/safeClose\n异常路径完整关闭"),
    ("MCP 协议集成", "官方 Tencent Docs MCP\nJSON-RPC over HTTP\n分批翻页 500 条/批",
     "行业首个 ERP 交付\n场景 MCP 应用案例"),
    ("Optimistic UI", "待办完成即时动画\n撤销完成恢复原状\n延迟操作感知为零",
     "setState 先更新后 API\n错误回滚 + toast 提示"),
    ("安全头全覆盖", "X-Content-Type-Options nosniff\nX-Frame-Options DENY\nPermissions-Policy 全限制",
     "next.config.ts headers()\n全路径统一施加\n无遗漏"),
]

ix = Cm(0.5)
iy = Cm(1.55)
count = 0
for title, main_desc, highlight in innovations:
    # 小卡片
    ic = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, ix, iy, Cm(7.5), Cm(1.68))
    ic.fill.solid()
    ic.fill.fore_color.rgb = WHITE
    ic.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    ic.line.width = Pt(1)
    ic.adjustments[0] = 0.06

    colors_cycle = [SECONDARY, PRIMARY, WARNING, SUCCESS, DANGER, PRIMARY_DARK]
    c_color = colors_cycle[count % len(colors_cycle)]

    # 彩色左条
    lbar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, ix, iy + Cm(0.12), Cm(0.09), Cm(1.44))
    lbar.fill.solid()
    lbar.fill.fore_color.rgb = c_color
    lbar.line.fill.background()

    add_text(slide, ix + Cm(0.25), iy + Cm(0.12), Cm(7), Cm(0.4),
             title, font_size=13, font_color=c_color, bold=True)
    add_text(slide, ix + Cm(0.25), iy + Cm(0.52), Cm(4.5), Cm(1),
             main_desc, font_size=9.5, font_color=TEXT_DARK)

    # 高亮标注 (右侧)
    hl_bg = RGBColor(0xF5, 0xF3, 0xFF)
    hl_pill = add_rounded_rect(slide, ix + Cm(4.85), iy + Cm(0.55),
                               Cm(2.45), Cm(1), highlight,
                               fill_color=hl_bg,
                               font_color=c_color, font_size=8.5, border_color=c_color)

    count += 1
    ix += Cm(7.7)
    if count % 3 == 0:
        ix = Cm(0.5)
        iy += Cm(1.82)

# ============================================================
# 第9页：数据模型与实体关系
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "08  数据模型与业务闭环", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

# 核心 ER 简化展示 (用形状模拟)
entities = [
    # (名称, x, y, 字段摘要, 颜色)
    ("users", Cm(10), Cm(1.7), "id, username, role\nis_active, password_hash", PRIMARY),
    ("customers", Cm(3), Cm(3.6), "name, status, acceptance_status\nimplementation_fee, days\nremaining_days, deadline", DANGER),
    ("follow_ups", Cm(0.3), Cm(5.6), "customer_id, user_id\ncontent, next_follow_up_at", SECONDARY),
    ("logs", Cm(5.7), Cm(5.6), "customer_id, user_id\ndate, finance_days, other_days", WARNING),
    ("commissions", Cm(11.1), Cm(3.6), "customer_id, total_commission\nfinance_days, other_days\ncommission_status", SUCCESS),
    ("schedules", Cm(19), Cm(3.6), "customer_id, user_id\ndate, remark", ACCENT),
    ("todos", Cm(19), Cm(5.6), "user_id, customer_id\ntitle, priority, due_date", GRAY),
    ("applications", Cm(11.1), Cm(5.6), "applicant_id, type\nstatus, customerIds[]", PRIMARY_DARK),
]

for name, ex, ey, fields, color in entities:
    ent = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, ex, ey, Cm(4.2), Cm(1.6))
    ent.fill.solid()
    ent.fill.fore_color.rgb = WHITE
    ent.line.color.rgb = color
    ent.line.width = Pt(1.8)
    ent.adjustments[0] = 0.08

    add_text(slide, ex + Cm(0.15), ey + Cm(0.08), Cm(3.9), Cm(0.38),
             name.upper(), font_size=11, font_color=color, bold=True)
    add_text(slide, ex + Cm(0.15), ey + Cm(0.5), Cm(3.9), Cm(1.05),
             fields, font_size=9, font_color=RGBColor(0x64, 0x74, 0x87))

# 关系连线 (用箭头表示)
relations = [
    # (from_center_x, from_center_y, to_center_x, to_center_y)
    (Cm(12.1), Cm(2.5), Cm(5.1), Cm(3.5)),   # users -> customers
    (Cm(5.1), Cm(4.4), Cm(2.2), Cm(5.5)),     # customers -> follow_ups
    (Cm(7.2), Cm(4.4), Cm(7.8), Cm(5.5)),     # customers -> logs
    (Cm(7.2), Cm(4.4), Cm(13.2), Cm(3.5)),    # customers -> commissions
    (Cm(15.3), Cm(4.4), Cm(21.1), Cm(3.5)),   # customers -> schedules
    (Cm(12.1), Cm(2.5), Cm(21.1), Cm(5.5)),   # users -> todos
    (Cm(15.3), Cm(4.4), Cm(13.2), Cm(5.5)),   # customers -> applications
]

for fx_, fy_, tx_, ty_ in relations:
    arrow = slide.shapes.add_connector(1, int(fx_), int(fy_), int(tx_), int(ty_))  # straight
    arrow.line.color.rgb = RGBColor(0xCA, 0xCB, 0xCF)
    arrow.line.width = Pt(1.5)

# 业务闭环说明
cycle_text = """
销售到财务的业务闭环：
开通客户 → 实施跟进(日志+人天) → 验收通过 → 自动进入提成池 → 顾问计提(人天×费率) → 申报审核 → 发放
                                                                                         ↓
                                                                              项目结束 → 解散申请(KBC截图) → 审批通过 → 群聊解散
"""
add_rounded_rect(slide, Cm(0.3), Cm(7.2), Cm(23), Cm(0.55),
                  cycle_text.strip().replace('\n', '  ').strip(),
                  fill_color=RGBColor(0xEF, 0xF5, 0xFD), font_color=PRIMARY_DARK,
                  font_size=11, border_color=PRIMARY)

# ============================================================
# 第10页：竞品对比 & 优势总结
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_gradient_bar(slide, top=True, height=Cm(1.3))

add_text(slide, Cm(1), Cm(0.35), Cm(22), Cm(0.8),
         "09  竞品定位与竞争优势", font_size=32,
         font_color=WHITE, bold=True, alignment=PP_ALIGN.LEFT)

comp_headers = ["能力维度", "通用 PM 工具", "钉钉/飞书", "本平台"]
comp_rows = [
    ["领域深度", "通用场景，无 ERP 行业逻辑", "泛协作，无提成引擎", "垂直于金蝶 ERP 交付全链路"],
    ["AI 能力", "无 / 弱 AI", "简单问答机器人", "语音助手 + 答疑Agent + 意图解析三层AI"],
    ["数据来源", "手动录入", "表单填写", "腾讯文档MCP一键同步，零重复录入"],
    ["薪酬管理", "无 / 第三方插件", "需对接薪资系统", "内置双模式提成引擎 + 审核 + 报表"],
    ["权限体系", "基础 RBAC", "企业级但配置复杂", "四角色五层防护 + RLS数据隔离"],
    ["交付特色", "无", "无", "KBC截图审批 + 腾讯会议联动 + 超期预警"],
]

add_comparison_table(slide, Cm(0.5), Cm(1.6), Cm(23), Cm(3.6),
                     comp_headers, comp_rows,
                     [Cm(4), Cm(6.5), Cm(6), Cm(6)])

# 三大核心竞争力
core_title = add_text(slide, Cm(0.5), Cm(5.4), Cm(22), Cm(0.45),
                      "三大核心竞争力", font_size=16, font_color=PRIMARY_DARK, bold=True)

cores = [
    ("垂直深度", "每一个功能都对应ERP实施顾问的一个真实操作习惯，不是通用工具的适配", SECONDARY),
    ("AI 原生", "语音交互不是噱头，而是真正替代键盘输入的核心交互方式", PRIMARY),
    ("数据闭环", "从销售开通到项目解散，全链路数据打通，零孤岛", SUCCESS),
]

cx = Cm(0.5)
for ct, desc, color in cores:
    cc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, Cm(5.9), Cm(7.5), Cm(1.25))
    cc.fill.solid()
    cc.fill.fore_color.rgb = WHITE
    cc.line.color.rgb = color
    cc.line.width = Pt(1.5)
    cc.adjustments[0] = 0.06

    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                    cx + Cm(0.15), Cm(6.02), Cm(2), Cm(0.4))
    badge.fill.solid()
    badge.fill.fore_color.rgb = color
    badge.line.fill.background()
    add_text(slide, cx + Cm(0.15), Cm(6.05), Cm(2), Cm(0.36),
             ct, font_size=11, font_color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text(slide, cx + Cm(0.15), Cm(6.5), Cm(7.2), Cm(0.6),
             desc, font_size=10.5, font_color=TEXT_DARK)
    cx += Cm(7.7)

# ============================================================
# 第11页：致谢 / 结束页
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_bg(slide, BG_DARK)

# 装饰圆
for cx2, cy2, r2, a2 in [(Cm(18), Cm(-3), Cm(12), 25),
                          (Cm(-3), Cm(4), Cm(10), 20)]:
    c2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, cx2, cy2, r2, r2)
    c2.fill.solid()
    c2.fill.fore_color.rgb = RGBColor(a2, a2 + 30, 70)
    c2.line.fill.background()

add_text(slide, Cm(1.5), Cm(2.3), Cm(22), Cm(1.2),
         "感谢聆听", font_size=52, font_color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# 分隔线
line2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                Cm(7.5), Cm(3.65), Cm(8), Cm(0.04))
line2.fill.solid()
line2.fill.fore_color.rgb = SECONDARY
line2.line.fill.background()

add_text(slide, Cm(1.5), Cm(4), Cm(22), Cm(0.7),
         "金蝶AI星辰交付集成平台", font_size=24,
         font_color=ACCENT, alignment=PP_ALIGN.CENTER, italic=True)

add_text(slide, Cm(1.5), Cm(4.8), Cm(22), Cm(0.5),
         "让每一位实施顾问都拥有属于自己的数字工作台",
         font_size=14, font_color=GRAY, alignment=PP_ALIGN.CENTER, italic=True)

# 底部技术栈标签
tech_tags = ["Next.js 16", "TypeScript", "Supabase", "Coze Agent", "DeepSeek-V3",
             "shadcn/ui", "Tailwind CSS v4", "MCP Protocol"]
tx2 = Cm(3.5)
ty2 = Cm(5.8)
for t in tech_tags:
    tg = add_rounded_rect(slide, tx2, ty2, Cm(2.8), Cm(0.55),
                           t, fill_color=RGBColor(0x1E, 0x29, 0x3B),
                           font_color=ACCENT, font_size=10,
                           border_color=RGBColor(0x33, 0x41, 0x55))
    tx2 += Cm(3)

# ============================================================
# 保存文件
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            '金蝶AI星辰交付集成平台-竞赛演示.pptx')
prs.save(output_path)
print(f"PPT saved: {output_path}")
print(f"Total slides: {len(prs.slides)}")
