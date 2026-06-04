# -*- coding: utf-8 -*-
"""PDF排版生成器 - 忠实原版内容"""

from fpdf import FPDF, XPos, YPos
import os

# 输出路径
output_dir = r"D:\我的资料库\Documents\Downloads"
output_pdf = os.path.join(output_dir, "2026年深圳市龙华区中小学万人跳绳班超联赛同胜学校赛场活动实施方案_排版版v3.pdf")

# 颜色定义 - 清新艺术现代风格
primary_color = (26, 95, 122)      # 深青色 RGB
secondary_color = (45, 143, 111)   # 绿色 RGB
accent_color = (224, 124, 62)     # 橙色 RGB
light_bg = (245, 249, 250)         # 浅灰蓝背景
white = (255, 255, 255)
text_dark = (51, 51, 51)
text_gray = (102, 102, 102)
border_color = (204, 229, 232)

class PDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('ZH', '', 8)
        self.set_text_color(*text_gray)
        self.cell(0, 10, f'第 {self.page_no()} 页', align='C')

# 创建PDF
pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_font('ZH', '', r'C:\Windows\Fonts\msyh.ttc')
pdf.add_font('ZH', 'B', r'C:\Windows\Fonts\msyhbd.ttc')
pdf.add_page()

# ===== 标题 =====
pdf.set_font('ZH', 'B', 18)
pdf.set_text_color(*primary_color)
pdf.cell(0, 12, '2026年深圳市龙华区中小学万人跳绳班超联赛', align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.set_font('ZH', 'B', 14)
pdf.set_text_color(*secondary_color)
pdf.cell(0, 10, '同胜学校赛场活动实施方案', align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.ln(3)
pdf.set_draw_color(*border_color)
pdf.set_line_width(0.8)
pdf.line(20, pdf.get_y(), 190, pdf.get_y())
pdf.ln(8)

# 文档信息
pdf.set_font('ZH', '', 9)
pdf.set_text_color(*text_gray)
pdf.cell(0, 6, '文件性质：校园体育活动方案    制定日期：2026年5月    执行单位：同胜学校', align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(8)

# ===== 函数定义 =====
def section_title(pdf, text):
    pdf.ln(6)
    pdf.set_fill_color(*primary_color)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('ZH', 'B', 12)
    pdf.cell(0, 9, f'  {text}', fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(51, 73, 94)
    pdf.ln(3)

def create_table(pdf, headers, data, col_widths):
    pdf.set_fill_color(*primary_color)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('ZH', 'B', 9)
    for i, header in enumerate(headers):
        pdf.cell(col_widths[i], 8, header, border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_font('ZH', '', 9)
    pdf.set_text_color(51, 73, 94)
    fill = False
    for row in data:
        bg = light_bg if fill else white
        pdf.set_fill_color(*bg)
        for i, cell in enumerate(row):
            pdf.cell(col_widths[i], 7, str(cell), border=1, align='C', fill=True)
        pdf.ln()
        fill = not fill
    pdf.set_text_color(*text_dark)
    pdf.ln(3)

# ===== 一、活动基本信息 =====
section_title(pdf, '一、活动基本信息')
create_table(pdf,
    ['项目', '内容'],
    [
        ['活动名称', '2026年深圳市龙华区中小学万人跳绳班超联赛同胜学校赛场活动实施方案'],
        ['主办单位', '深圳市龙华区和平实验学校'],
        ['比赛日期', '2026年5月30日（星期五）'],
        ['报到时间', '8:00 - 8:30'],
        ['比赛地点', '和平实验学校运动场'],
        ['参赛对象', '本校1-6年级学生'],
        ['活动宗旨', '增强学生体质，培养团队协作精神'],
    ],
    [40, 130]
)

# ===== 二、组织机构 =====
section_title(pdf, '二、组织机构')
create_table(pdf,
    ['职务', '姓名', '电话'],
    [
        ['总指挥', '蒋助理', '13425105678'],
        ['场地布置', '沈科', '13728774440'],
        ['裁判组', '马丹', '15814669282'],
        ['应急保障', '蔡远生', '13537566978'],
        ['信息宣传', '刘舒'],
        ['音乐控制', '陈泽'],
    ],
    [40, 50, 70]
)

# ===== 三、比赛项目 =====
section_title(pdf, '三、比赛项目')
create_table(pdf,
    ['项目', '组别', '比赛方法', '备注'],
    [
        ['30秒单摇跳', '1-3年级', '个人赛', '参赛者跳绳过程中失误可继续'],
        ['30秒单摇跳', '4-6年级', '个人赛', '参赛者跳绳过程中失误可继续'],
        ['3分钟单摇跳', '1-3年级', '耐力赛', '参赛者跳绳过程中失误可继续'],
        ['3分钟单摇跳', '4-6年级', '耐力赛', '参赛者跳绳过程中失误可继续'],
        ['3分钟10人长绳"8"字跳', '全校', '团队赛', '每班报一队，10人参赛'],
        ['班级跳绳接力赛', '全校', '班级赛', '每班20人，分4组进行'],
    ],
    [50, 35, 40, 35]
)

# ===== 四、活动流程 =====
section_title(pdf, '四、活动流程')
create_table(pdf,
    ['时间', '内容'],
    [
        ['8:00-8:30', '参赛运动员、裁判员签到、入场'],
        ['8:30-8:40', '开幕仪式（升旗仪式、领导致辞）'],
        ['8:40-8:50', '全校跳绳热身活动'],
        ['8:50-9:00', '裁判长宣读比赛规则'],
        ['9:00-11:00', '正式比赛'],
        ['11:00-11:30', '闭幕式（成绩公布、颁奖）'],
        ['11:30-12:00', '班级合影、活动总结'],
    ],
    [40, 120]
)

# ===== 五、比赛规则 =====
section_title(pdf, '五、比赛规则')

pdf.set_font('ZH', 'B', 10)
pdf.set_text_color(*accent_color)
pdf.cell(0, 7, '  5.1 基本规则', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(51, 73, 94)
pdf.ln(2)

create_table(pdf,
    ['规则类型', '具体要求'],
    [
        ['比赛方式', '比赛采用计时计数方式，按成绩排名次'],
        ['抢跳处理', '裁判员发出"预备-跳"口令后跳绳才算开始。哨音响起后5秒未跳者视为弃权'],
        ['计数规则', '跳绳成功跳过脚落地为一次有效的跳绳，裁判员计数以次为单位'],
        ['计时规则', '30秒项目以裁判哨音开始计时，3分钟项目以裁判哨音结束计时'],
    ],
    [40, 110]
)

pdf.ln(2)
pdf.set_font('ZH', 'B', 10)
pdf.set_text_color(*accent_color)
pdf.cell(0, 7, '  5.2 违规处理', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(51, 73, 94)
pdf.ln(2)

create_table(pdf,
    ['违规类型', '处理方式'],
    [
        ['抢跳', '警告一次后再次抢跳取消该次比赛成绩'],
        ['串道', '取消该运动员或该队伍比赛资格'],
        ['计数争议', '计数以终点计数为准，运动员不得提出异议'],
    ],
    [40, 110]
)

# ===== 六、录取与奖励 =====
section_title(pdf, '六、录取与奖励')
create_table(pdf,
    ['项目', '奖励范围'],
    [
        ['30秒单摇跳（低年段）', '一等奖1人，二等奖2人，三等奖3人'],
        ['30秒单摇跳（高年段）', '一等奖1人，二等奖2人，三等奖3人'],
        ['3分钟单摇跳（低年段）', '一等奖1人，二等奖2人，三等奖3人'],
        ['3分钟单摇跳（高年段）', '一等奖1人，二等奖2人，三等奖3人'],
        ['10人长绳"8"字跳', '一等奖1名，二等奖2名，三等奖3名'],
        ['班级跳绳接力赛', '一等奖1名，二等奖2名，三等奖3名'],
        ['道德风尚奖', '若干名'],
    ],
    [70, 90]
)

# ===== 七、工作安排 =====
section_title(pdf, '七、工作安排')
create_table(pdf,
    ['组别', '姓名', '主要职责'],
    [
        ['总指挥', '蒋助理', '负责活动统筹协调'],
        ['场地布置', '沈科', '负责场地布置、器材准备'],
        ['裁判组', '马丹', '负责比赛裁判、计数'],
        ['应急保障', '蔡远生', '负责现场安全、医疗保障'],
        ['信息宣传', '刘舒', '负责摄影、通讯报道'],
        ['音乐控制', '陈泽', '负责音响设备、音乐播放'],
        ['后勤保障', '曾海涛', '负责饮用水、休息区'],
    ],
    [35, 35, 90]
)

# ===== 八、经费预算 =====
section_title(pdf, '八、经费预算')
create_table(pdf,
    ['项目', '单价', '数量', '合计'],
    [
        ['跳绳', '15元/条', '50条', '750元'],
        ['奖状', '3元/张', '100张', '300元'],
        ['奖牌', '12元/个', '30个', '360元'],
        ['奖品', '50元/份', '30份', '1500元'],
        ['横幅', '80元/条', '2条', '160元'],
        ['其他', '', '', '930元'],
    ],
    [50, 40, 30, 40]
)

# 合计行
pdf.set_fill_color(255, 243, 224)
pdf.set_font('ZH', 'B', 9)
pdf.set_text_color(51, 73, 94)
pdf.cell(50, 7, '总计', border=1, align='C', fill=True)
pdf.cell(40, 7, '', border=1, align='C', fill=True)
pdf.cell(30, 7, '', border=1, align='C', fill=True)
pdf.cell(40, 7, '4000元', border=1, align='C', fill=True)
pdf.ln()
pdf.set_text_color(*text_dark)
pdf.ln(3)

# ===== 九、安全预案 =====
section_title(pdf, '九、安全预案')
create_table(pdf,
    ['环节', '安全措施'],
    [
        ['比赛前', '检查场地、器材，确保无安全隐患'],
        ['比赛中', '合理安排赛程，避免学生过度疲劳'],
        ['应急处理', '现场准备医疗用品，轻伤现场处置，重伤拨打120'],
        ['雨天预案', '启动雨天预案，转移至礼堂或体育馆进行'],
    ],
    [40, 110]
)

# ===== 十、联系人 =====
section_title(pdf, '十、联系人')
create_table(pdf,
    ['职务', '姓名', '电话'],
    [
        ['总指挥', '蒋助理', '13425105678'],
        ['副总指挥', '沈科', '13728774440'],
        ['裁判长', '马丹', '15814669282'],
    ],
    [40, 50, 70]
)

pdf.ln(10)
pdf.set_draw_color(*border_color)
pdf.set_line_width(0.3)
pdf.line(20, pdf.get_y(), 190, pdf.get_y())
pdf.ln(5)
pdf.set_font('ZH', '', 8)
pdf.set_text_color(*text_gray)
pdf.cell(0, 6, '方案制定：同胜学校体育科组    日期：2026年5月', align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

# 生成PDF
print("正在生成PDF...")
pdf.output(output_pdf)
print(f"PDF已成功生成: {output_pdf}")