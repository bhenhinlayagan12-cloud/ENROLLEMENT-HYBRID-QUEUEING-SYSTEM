from pathlib import Path
from xml.sax.saxutils import escape
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"C:\Users\Mandabon\Desktop\ENROLLEMENT HYBRID QUEUEING SYSTEM")
OUT = ROOT / "manuscript"
ASSETS = OUT / "assets"
OUT.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)

GREEN = "476457"
PALE = "EAF1ED"
INK = "23312B"
MUTED = "5D6B63"
LINE = "D6E0DA"


def svg_wrap(width, height, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#ffffff"/>
<style>
 text {{ font-family: Arial, Helvetica, sans-serif; fill: #{INK}; }}
 .label {{ font-size: 15px; font-weight: 700; letter-spacing: .4px; fill: #{GREEN}; }}
 .body {{ font-size: 17px; }} .small {{ font-size: 14px; fill: #{MUTED}; }}
 .node {{ fill: #F5F8F6; stroke: #{GREEN}; stroke-width: 2; rx: 14; }}
 .decision {{ fill: #F0F5F1; stroke: #{GREEN}; stroke-width: 2; }}
 .arrow {{ fill: none; stroke: #{GREEN}; stroke-width: 2.5; marker-end: url(#arrow); }}
</style>
<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#{GREEN}"/></marker></defs>
<text x="40" y="40" font-size="24" font-weight="700">{escape(title)}</text>
{body}
</svg>'''


def rect_node(x, y, w, h, lines, label=None, fill=None, font=17):
    color = fill or "#F5F8F6"
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{color}" stroke="#{GREEN}" stroke-width="2"/>']
    all_lines = ([label] if label else []) + lines
    heights = 23
    y0 = y + h / 2 - ((len(all_lines) - 1) * heights) / 2 + 6
    for i, text in enumerate(all_lines):
        klass = 'label' if label and i == 0 else 'body'
        size = 15 if klass == 'label' else font
        weight = 700 if klass == 'label' else 400
        out.append(f'<text x="{x+w/2}" y="{y0+i*heights}" text-anchor="middle" class="{klass}" font-size="{size}px" font-weight="{weight}">{escape(text)}</text>')
    return ''.join(out)


def arrow(x1, y1, x2, y2, label=None, lx=None, ly=None):
    extra = ''
    if label:
        extra = f'<text x="{lx if lx is not None else (x1+x2)/2}" y="{ly if ly is not None else (y1+y2)/2-8}" text-anchor="middle" class="small">{escape(label)}</text>'
    return f'<path d="M{x1},{y1} L{x2},{y2}" class="arrow"/>{extra}'


def save_svg(name, svg):
    path = ASSETS / name
    path.write_text(svg, encoding="utf-8")
    return path


# Figure 1: actual student and staff workflow, with eligibility advisory correctly
# represented as a human check rather than a system-enforced grade calculation.
flow = []
flow.append(rect_node(390, 80, 420, 78, ["Student or parent starts kiosk"], "START", "#EAF1ED"))
flow.append(arrow(600, 158, 600, 205))
flow.append(rect_node(390, 205, 420, 96, ["Confirm document check and orientation"], "PREREQUISITES", "#F5F8F6"))
flow.append(arrow(600, 301, 600, 348))
flow.append(rect_node(390, 348, 420, 86, ["Choose incoming Grade 11 or Grade 12"], "GRADE", "#F5F8F6"))
flow.append(arrow(500, 434, 310, 493, "Grade 11", 400, 459))
flow.append(arrow(700, 434, 890, 493, "Grade 12", 800, 459))
flow.append(rect_node(70, 493, 480, 110, ["Choose Academic or TechPro, then select a track"], "GRADE 11", "#F5F8F6"))
flow.append(rect_node(650, 493, 480, 110, ["Select the track followed previously"], "GRADE 12", "#F5F8F6"))
flow.append(arrow(310, 603, 310, 632))
flow.append('<polygon points="310,632 405,682 310,732 215,682" class="decision"/>')
flow.append('<text x="310" y="676" text-anchor="middle" class="label">STEM SELECTED?</text>')
flow.append('<text x="310" y="697" text-anchor="middle" class="small">Grade 11 only</text>')
flow.append(arrow(260, 708, 220, 780, "Yes", 225, 742))
flow.append(arrow(405, 682, 650, 827, "No", 515, 736))
flow.append(rect_node(70, 780, 480, 94, ["90 minimum in every Grade 10 subject.", "Below 90 or unsure? Consult the teacher."], "MANUAL STEM GUIDANCE", "#F0F5F1", 16))
flow.append(arrow(550, 827, 650, 827))
flow.append(arrow(890, 603, 890, 780))
flow.append(rect_node(650, 780, 480, 94, ["Review selection and request a ticket"], "TICKET REQUEST", "#F5F8F6"))
flow.append(arrow(890, 874, 890, 930))
flow.append(rect_node(650, 930, 480, 100, ["Shared database validates the session and", "assigns the next FIFO order and ticket code"], "SHARED QUEUE", "#EAF1ED", 16))
flow.append(arrow(890, 1030, 890, 1078))
flow.append(rect_node(650, 1078, 480, 90, ["Show ticket code and Step 1 waiting status"], "TICKET", "#F5F8F6"))
flow.append(arrow(890, 1168, 890, 1216))
flow.append(rect_node(650, 1216, 480, 100, ["Teacher calls, serves, and records the", "Brigada slip as a Step 1 sub-requirement"], "STEP 1", "#F5F8F6", 16))
flow.append(arrow(890, 1316, 890, 1364))
flow.append(rect_node(650, 1364, 480, 100, ["System displays the mapped placeholder room", "for the student's selected track"], "STEP 2 ROUTING", "#EAF1ED", 16))
flow.append(arrow(890, 1464, 890, 1512))
flow.append(rect_node(650, 1512, 480, 86, ["Teacher in destination room assigns classroom"], "END", "#F5F8F6"))
student_flow = save_svg("student_flow.svg", svg_wrap(1200, 1660, ''.join(flow), "Student and enrollment workflow"))


# Figure 2: system architecture based on current code and schema, simplified.
arch = []
cols = [(40, "USERS"), (345, "WEB APPLICATION"), (650, "SECURITY AND API"), (955, "SHARED DATABASE"), (1260, "OUTPUTS")]
for x, label in cols:
    arch.append(f'<text x="{x+120}" y="92" text-anchor="middle" class="label">{escape(label)}</text>')
arch.append(rect_node(40, 130, 240, 130, ["Student or parent", "Kiosk, no account"], "PUBLIC USER", "#EAF1ED", 15))
arch.append(rect_node(40, 330, 240, 130, ["Teacher or staff", "Authenticated account"], "STAFF USER", "#F0F5F1", 15))
arch.append(rect_node(40, 530, 240, 130, ["Administrator", "Session controls"], "ADMIN USER", "#FFF4E8", 15))
arch.append(rect_node(345, 130, 240, 130, ["Responsive student kiosk", "Ticket request form"], "PUBLIC INTERFACE", "#F5F8F6", 15))
arch.append(rect_node(345, 330, 240, 130, ["Staff queue dashboard", "Step 1 and room panel"], "STAFF INTERFACE", "#F5F8F6", 15))
arch.append(rect_node(345, 530, 240, 130, ["Admin session panel", "Pause, resume, labels"], "ADMIN INTERFACE", "#FFF8E8", 15))
arch.append(rect_node(650, 130, 240, 130, ["Public ticket RPC", "Validation and rate limit"], "TICKET ENDPOINT", "#EAF1ED", 15))
arch.append(rect_node(650, 330, 240, 130, ["Supabase Auth", "Staff role checks and RPC"], "STAFF SECURITY", "#F0F5F1", 15))
arch.append(rect_node(650, 530, 240, 130, ["Row level security", "Restricted data access"], "DATABASE SECURITY", "#F0F5F1", 15))
arch.append(rect_node(955, 130, 240, 130, ["Sessions and queue tickets", "Unique order per session"], "POSTGRESQL", "#EAF1ED", 15))
arch.append(rect_node(955, 330, 240, 130, ["Queue events and roles", "Track to room mappings"], "POSTGRESQL", "#EAF1ED", 15))
arch.append(rect_node(955, 530, 240, 130, ["Session row lock", "Concurrent ticket issuance"], "FIFO ASSIGNMENT", "#EAF1ED", 15))
arch.append(rect_node(1260, 130, 240, 130, ["Ticket number", "Step 1 status"], "STUDENT", "#EAF1ED", 15))
arch.append(rect_node(1260, 330, 240, 130, ["Teacher call display", "Limited public snapshot"], "STEP 1 DISPLAY", "#F5F8F6", 15))
arch.append(rect_node(1260, 530, 240, 130, ["Track room display", "Placeholder room label"], "STEP 2 DISPLAY", "#F5F8F6", 15))
for y in (195, 395, 595):
    arch.append(arrow(280, y, 345, y))
    arch.append(arrow(585, y, 650, y))
    arch.append(arrow(890, y, 955, y))
for y1, y2 in ((195,195),(395,395),(595,595)):
    arch.append(arrow(1195, y1, 1260, y2))
arch.append('<text x="40" y="735" class="small">Separate devices use the same Supabase project when URL, publishable key, and database schema are configured.</text>')
architecture = save_svg("architecture.svg", svg_wrap(1540, 790, ''.join(arch), "Enrollment Hybrid Queueing System architecture"))


# Figure 3: redraw the stale supplied sketch into current app-aligned wireframes.
wire = []
def screen(x, y, w, h, title, rows, accent="#476457"):
    wire.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#FFFFFF" stroke="#7F9085" stroke-width="2"/>')
    wire.append(f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="#EAF1ED"/>')
    wire.append(f'<path d="M{x},{y+36} h{w}" stroke="#D6E0DA" stroke-width="1.5"/>')
    wire.append(f'<text x="{x+18}" y="{y+24}" font-size="13" font-weight="700" fill="#{accent}">DCDNHS  •  ENROLLMENT</text>')
    wire.append(f'<text x="{x+18}" y="{y+67}" font-size="20" font-weight="700">{escape(title)}</text>')
    yy=y+91
    for row in rows:
        if row.startswith("[button]"):
            caption=row[8:]
            wire.append(f'<rect x="{x+18}" y="{yy}" width="{w-36}" height="38" rx="8" fill="#EAF1ED" stroke="#{accent}" stroke-width="1.3"/>')
            wire.append(f'<text x="{x+w/2}" y="{yy+24}" text-anchor="middle" font-size="14" font-weight="700">{escape(caption)}</text>')
            yy+=50
        elif row.startswith("[selected]"):
            caption=row[10:]
            wire.append(f'<rect x="{x+18}" y="{yy}" width="{w-36}" height="38" rx="8" fill="#F5F8F6" stroke="#{accent}" stroke-width="1.5"/>')
            wire.append(f'<text x="{x+32}" y="{yy+24}" font-size="14">✓  {escape(caption)}</text>')
            yy+=47
        else:
            wire.append(f'<text x="{x+18}" y="{yy}" font-size="14" fill="#{MUTED}">{escape(row)}</text>')
            yy+=28

screen(45, 85, 330, 400, "Before your ticket", ["Complete these steps first", "[selected] Document check complete", "[selected] Orientation complete", "[button] Continue" ])
screen(405, 85, 330, 400, "Choose your details", ["Incoming grade", "[selected] Grade 11", "Track family", "[button] Academic", "[button] TechPro", "[button] Select a track" ])
screen(765, 85, 330, 400, "Review and get a ticket", ["Grade 11  ·  Academic", "Selected track: STEM", "Check the details before continuing.", "[button] Get Step 1 ticket" ])
screen(1125, 85, 330, 400, "Your ticket", ["Ticket code", "EN-123456", "Status: Waiting for teacher", "Step 1: Teacher meeting", "Brigada slip is still required", "[button] Print ticket" ])
screen(45, 535, 430, 350, "Staff queue", ["Now serving  EN-123456", "Waiting  08", "[button] Call next", "[button] Recall", "[button] Complete meeting", "[button] Skip as no-show" ])
screen(515, 535, 430, 350, "Public displays", ["Step 1: ticket called to teacher station", "Step 2: ticket and track room label", "Ticket code and queue status only", "[button] Enable spoken announcement" ])
screen(985, 535, 470, 350, "Session controls", ["Staff sign-in required", "Admin role controls session", "[button] Pause ticket requests", "[button] Resume ticket requests", "[button] Update session label" ])
wireframe = save_svg("wireframes.svg", svg_wrap(1500, 930, ''.join(wire), "Wireframes for student, staff, and administrator views"))


def set_cell_fill(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn('w:' + m))
        if node is None:
            node = OxmlElement('w:' + m)
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')


def set_font(run, size=11, bold=False, color=INK, italic=False, name='Arial'):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn('w:ascii'), name)
    run._element.get_or_add_rPr().rFonts.set(qn('w:hAnsi'), name)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    trPr.append(tblHeader)


def add_field(run, instruction):
    begin = OxmlElement('w:fldChar'); begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = instruction
    separate = OxmlElement('w:fldChar'); separate.set(qn('w:fldCharType'), 'separate')
    text = OxmlElement('w:t'); text.text = '1'
    end = OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'), 'end')
    for element in (begin, instr, separate, text, end): run._r.append(element)


def add_body(doc, text, bold_lead=None):
    p = doc.add_paragraph(style='Normal')
    p.paragraph_format.first_line_indent = Inches(.32)
    p.paragraph_format.keep_together = True
    if bold_lead and text.startswith(bold_lead):
        r = p.add_run(bold_lead); set_font(r, bold=True)
        r = p.add_run(text[len(bold_lead):]); set_font(r)
    else:
        r = p.add_run(text); set_font(r)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); set_font(r, size=16 if level == 1 else 12, bold=True, color='000000')
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(.45)
    p.paragraph_format.first_line_indent = Inches(-.22)
    set_font(p.add_run(text), size=10.5)
    return p


def add_caption(doc, label, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = False
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(12)
    set_font(p.add_run(label + ". "), size=9, bold=True, color=GREEN)
    set_font(p.add_run(text), size=9, italic=True, color=MUTED)


def add_figure(doc, path, width=6.3, label="Figure", caption=""):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    png_path = path.with_suffix('.png')
    p.add_run().add_picture(str(png_path), width=Inches(width))
    add_caption(doc, label, caption)


def add_source(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(.35)
    p.paragraph_format.first_line_indent = Inches(-.35)
    p.paragraph_format.space_after = Pt(7)
    p.paragraph_format.keep_together = True
    set_font(p.add_run(text), size=9.5)


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(.8)
section.bottom_margin = Inches(.75)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.header_distance = Inches(.35)
section.footer_distance = Inches(.35)

normal = doc.styles['Normal']
normal.font.name = 'Arial'; normal._element.rPr.rFonts.set(qn('w:ascii'), 'Arial'); normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
normal.font.size = Pt(11); normal.font.color.rgb = RGBColor.from_string(INK)
normal.paragraph_format.line_spacing = 1.15
normal.paragraph_format.space_after = Pt(6)
for name, size in [('Title', 24), ('Heading 1', 16), ('Heading 2', 12), ('Heading 3', 11)]:
    st=doc.styles[name]; st.font.name='Arial'; st._element.rPr.rFonts.set(qn('w:ascii'),'Arial'); st._element.rPr.rFonts.set(qn('w:hAnsi'),'Arial'); st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string('000000')

header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
set_font(header.add_run('DONA CARMEN DENIA NATIONAL HIGH SCHOOL  |  CAPSTONE MANUSCRIPT'), size=8, color=MUTED)
footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_font(footer.add_run('ENROLLEMENT HYBRID QUEUEING SYSTEM  •  '), size=8, color=MUTED)
add_field(footer.add_run(), 'PAGE')

# Cover page
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(75); p.paragraph_format.space_after=Pt(14)
set_font(p.add_run('DONA CARMEN DENIA NATIONAL HIGH SCHOOL'), size=13, bold=True, color=GREEN)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(40); p.paragraph_format.space_after=Pt(10)
set_font(p.add_run('ENROLLEMENT HYBRID\nQUEUEING SYSTEM'), size=25, bold=True, color='000000')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(4)
set_font(p.add_run('Capstone Manuscript\nChapters 1–3'), size=14, color=MUTED)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(35); p.paragraph_format.space_after=Pt(7)
set_font(p.add_run('Prepared by'), size=11, bold=True, color=GREEN)
for name in ['Bhen Anthony M. Hinlayagan', 'Andrei Mei Villanueva', 'Decy Mae V. Engcoy', 'Raizza Bolivar Balingasa']:
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(4); set_font(p.add_run(name), size=12)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(55)
set_font(p.add_run('Dona Carmen Denia National High School'), size=11, color=MUTED)
doc.add_page_break()

# Contents, limited to requested chapters
add_heading(doc, 'Contents', 1)
for line in [
    'Chapter 1  Introduction', '1.1 Background of the Study', '1.2 Statement of the Problem', '1.3 Objectives of the Study', '1.4 Significance of the Study', '1.5 Scope and Limitations', '1.6 Definition of Terms',
    'Chapter 2  Review of Related Literature and Systems', '2.1 Related Literature', '2.2 Related Systems', '2.3 Synthesis',
    'Chapter 3  Technical Background and Methodology', '3.1 System Overview', '3.2 Development Model', '3.3 Tools and Technologies', '3.4 System Design', '3.5 Testing Plan', 'References']:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(4)
    set_font(p.add_run(line), size=10.5, bold=line.startswith('Chapter'))
doc.add_page_break()

add_heading(doc, 'Chapter 1', 1)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; set_font(p.add_run('INTRODUCTION'), size=14, bold=True, color='000000')
add_heading(doc, '1.1 Background of the Study', 2)
for t in [
    'Enrollment brings students and parents to several school services within a limited period. At Dona Carmen Denia National High School, students entering Grades 11 and 12 need to complete preliminary requirements, meet with enrollment staff, and proceed to the room that handles their selected track. When many families arrive at once, staff must keep the order of service clear, tell each person where to go, and record which steps have been completed. A paper list or a verbal call can work for a small group, but it becomes harder to coordinate when several service points are operating at the same time.',
    'The ENROLLEMENT HYBRID QUEUEING SYSTEM was built to organize this movement while keeping the decisions that require school staff in their hands. A student or parent uses a public kiosk to confirm that the document check and orientation are complete, choose an incoming grade, and select the relevant track information. Grade 11 users choose Academic or TechPro before choosing a track. The tracks shown by the app are STEM, Business and Entrepreneurship, ASSH, Programming, Visual Graphic Design, Animation, and Bakery. Grade 12 users choose the track they followed previously.',
    'The app issues a ticket for the first teacher meeting, called Step 1. The staff dashboard allows an authorized teacher or staff member to call the earliest eligible ticket, start the meeting, recall a call, or mark a called student as a no-show. The Brigada slip is recorded as a sub-requirement of Step 1. After staff record it, the system routes the ticket to a placeholder room associated with the selected track and announces the ticket code and room on a separate Step 2 display. The teacher in that destination room, rather than the software, assigns the student’s classroom.',
    'The project uses a shared Supabase database when configured for online use, so kiosks and staff devices can work with the same queue. PostgreSQL database transactions and a lock on the current enrollment session are used in the ticket-issuing function to coordinate concurrent requests. A unique queue order per session adds a database constraint against repeated order values. The public kiosk does not require a student account and the application does not ask for a student name or student number. Staff actions require sign-in and are checked by database roles and policies.',
    'The project is intended to make queue order and next steps easier to follow. It is a queue coordination tool, not a complete enrollment records system. The kiosk checkboxes are attestations from the student or parent. They do not prove that a staff member performed a document review or orientation. The STEM minimum grade rule is presented as guidance for students to consult the teacher in charge when they do not meet the stated threshold; the app does not collect report cards or calculate grades.'
]: add_body(doc,t)

add_heading(doc, '1.2 Statement of the Problem', 2)
add_body(doc, 'The school’s enrollment process involves multiple service points and decisions that depend on staff. Without a shared, visible queue and consistent records of ticket status, students and staff may have difficulty knowing who should be served next and where a student should proceed after the teacher meeting. This project addresses the following questions:')
for t in [
    'How can an incoming Grade 11 or Grade 12 student or parent request a Step 1 ticket through a simple kiosk flow?',
    'How can the system preserve one shared ticket order when requests may come from more than one device?',
    'How can staff call, recall, complete, and skip a ticket while recording the teacher meeting and Brigada slip requirement?',
    'How can the system direct a student to the placeholder room associated with the selected track and show that direction on a separate public display?',
    'How can staff-only and administrator-only actions be restricted while the student kiosk and public displays remain usable without student accounts?'
]: add_bullet(doc,t)

add_heading(doc, '1.3 Objectives of the Study', 2)
add_heading(doc, 'General Objective', 3)
add_body(doc, 'To develop a hybrid enrollment queueing system that organizes ticket issuance, staff-managed Step 1 service, and track-based room routing for Dona Carmen Denia National High School.')
add_heading(doc, 'Specific Objectives', 3)
for t in [
    'Create a public kiosk flow that collects the incoming grade, the pathway or previous track information required by grade level, and the prerequisite attestations before ticket issuance.',
    'Issue uniquely ordered tickets through one shared database so separate configured devices use a common queue.',
    'Provide authenticated staff controls for calling, recalling, serving, completing, and skipping Step 1 tickets, with the Brigada slip recorded as part of Step 1.',
    'Route completed Step 1 tickets to configurable placeholder rooms based on the selected track and publish the room direction on a separate display.',
    'Apply role checks and database policies to staff and administrator functions, while limiting public views to ticket codes, queue status, and room direction.'
]: add_bullet(doc,t)

add_heading(doc, '1.4 Significance of the Study', 2)
for lead, text in [
    ('Students and parents. ', 'The kiosk provides a guided way to request a ticket and see the next service step. A public display gives ticket and room directions without requiring a personal account.'),
    ('Enrollment teachers and staff. ', 'The dashboard presents the queue in order and supports controlled call, recall, completion, and skip actions. It also records the Brigada slip requirement and provides track-based room directions.'),
    ('School administrators. ', 'The session controls support opening, pausing, resuming, and closing ticket requests and setting the session and teacher-station labels. Placeholder room mappings can be updated to the school’s actual locations.'),
    ('Future student developers. ', 'The project provides a concrete example of connecting a browser interface to a shared database while separating public queue information from authenticated staff operations. Its stated limitations also identify areas for further work, including staff verification of prerequisites and elective-specific routing.')
]: add_body(doc, lead+text, bold_lead=lead)

add_heading(doc, '1.5 Scope and Limitations', 2)
add_body(doc, 'The system covers a limited enrollment queue workflow. Public users can complete the kiosk flow and request a Step 1 ticket. Grade 11 users select Academic or TechPro and then one of the app’s listed tracks. Grade 12 users select the track they previously followed. The database stores the grade, pathway, track, ticket code, queue order, ticket status, progress, timestamps, and room label needed for queue processing. Staff can manage the active ticket and record Step 1 progress. After the Brigada slip is recorded, the system maps the track to a destination room label. A separate display shows Step 1 teacher calls, and another shows Step 2 room routing. An administrator can manage session labels and request status.')
add_body(doc, 'The application does not replace the school’s official enrollment records, assess admission eligibility, inspect documents, verify attendance at orientation, or store report-card grades. The kiosk’s document and orientation controls are user attestations, not verified staff approvals. Although the school’s STEM rule requires a grade of at least 90 in every Grade 10 subject, the software does not display, calculate, or validate that rule. Students who do not meet it, or are unsure, must speak with the teacher in charge under the school’s separate guidance process.')
add_body(doc, 'Room 1 through Room 7 are placeholders for STEM, Business and Entrepreneurship, ASSH, Programming, Visual Graphic Design, Animation, and Bakery, respectively. Actual room labels must be configured for deployment. The app directs a student to the track room but does not assign the final classroom. A teacher in the destination room performs that decision. The present kiosk captures a track and does not request a separate elective choice, so it cannot route by elective-specific room. The system also does not establish student identity, guarantee network availability, or prevent a person from submitting inaccurate prerequisite attestations.')
add_body(doc, 'The shared queue behavior depends on applying the supplied database schema and configuring the project URL and publishable key. If run without that connection, the app uses browser-local demo data, which is not shared across devices. This manuscript describes the implemented design and its configuration path; it does not claim that a production Supabase deployment or schoolwide user evaluation has been completed.')

add_heading(doc, '1.6 Definition of Terms', 2)
terms = [
    ('ASSH', 'Arts, Social Sciences, and Humanities, represented as one track option in the system.'),
    ('Brigada slip', 'A required sub-requirement recorded during Step 1. Recording it completes the Step 1 workflow and triggers routing to a mapped destination room.'),
    ('FIFO queue', 'First-in, first-out order. In this project the database assigns each ticket a sequential order within the current enrollment session.'),
    ('Hybrid queue', 'A queue that uses a digital ticket and shared database while students still attend in person for staff meetings and classroom assignment.'),
    ('Kiosk', 'The public student or parent interface used to attest to prerequisites, choose grade and track information, and request a ticket.'),
    ('Pathway', 'The Grade 11 choice between Academic and TechPro. Grade 12 users instead report the track followed previously.'),
    ('Public display', 'A screen that shows a limited queue announcement. Step 1 shows the ticket called to the teacher station; Step 2 shows the ticket code and mapped destination room.'),
    ('Shared database', 'The configured Supabase PostgreSQL database used by multiple system devices to store the current session and ticket state.'),
    ('Step 1', 'The teacher meeting stage. The meeting and Brigada slip requirement must both be recorded for the app to finish this stage.'),
    ('Step 2', 'The room-routing stage after Step 1. The app identifies a placeholder destination room, and a teacher there assigns the student’s classroom.'),
    ('TechPro', 'The technical and professional pathway containing Programming, Visual Graphic Design, Animation, and Bakery.'),
    ('Ticket code', 'A short public identifier issued for a queue request and shown to the student and on public displays, instead of the student’s name.')
]
table=doc.add_table(rows=1, cols=2); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.style='Table Grid'
for i, title in enumerate(['Term','Operational meaning in this project']):
    cell=table.rows[0].cells[i]; cell.text=title; set_cell_fill(cell,GREEN); set_cell_margins(cell)
    for run in cell.paragraphs[0].runs: set_font(run,size=9.5,bold=True,color='FFFFFF')
set_repeat_table_header(table.rows[0])
for term, definition in terms:
    cells=table.add_row().cells
    for i, text in enumerate([term,definition]):
        cells[i].text=text; cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; set_cell_margins(cells[i])
        for run in cells[i].paragraphs[0].runs: set_font(run,size=9)
    set_cell_fill(cells[0],PALE)
doc.add_page_break()

add_heading(doc, 'Chapter 2', 1)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; set_font(p.add_run('REVIEW OF RELATED LITERATURE AND SYSTEMS'), size=14, bold=True)
add_heading(doc, '2.1 Related Literature', 2)
add_heading(doc, 'Queue order and perceived fairness', 3)
for t in [
    'Queue design affects more than the time a person spends waiting. Larson (1987) described how people may judge a queue by whether its order appears fair, particularly when first-in, first-out service is expected. His discussion also identifies the environment and information about delay as factors that shape the experience. This is relevant to enrollment because students need a visible and explainable order while staff serve one person at a time. The system therefore assigns queue order in the database and displays a ticket code when a student is called. Staff may skip a no-show, but the ticket is retained in the event history instead of silently disappearing.',
    'Nah (2004) studied how long Web users were willing to wait for information retrieval. That study concerns online response time rather than in-person school enrollment, so its numerical findings should not be transferred directly to this project. It does support treating waiting as part of the user experience. In this application, a ticket and public call display provide a status cue; they do not estimate or promise a specific waiting time.'
]: add_body(doc,t)
add_heading(doc, 'Usability and user acceptance', 3)
for t in [
    'Davis (1989) developed and validated measures for perceived usefulness and perceived ease of use as factors associated with acceptance of information technology. The study provides a theoretical reason to keep a kiosk flow understandable and to make the queue function useful to both families and school staff. It does not demonstrate that this particular app has been accepted by its intended users. The project’s planned evaluation should therefore ask students, parents, teachers, and staff whether they can complete their intended tasks and whether the tool helps them follow the process.',
    'ISO 9241-11:2018 frames usability in terms of specified users achieving specified goals with effectiveness, efficiency, and satisfaction in a context of use. For this system, the users include students and parents interacting with a public kiosk, staff handling queue tickets, and administrators managing a session. The context includes a busy school enrollment area, shared devices, and public displays. This framing supports testing the real tasks and environment rather than judging the interface from appearance alone.'
]: add_body(doc,t)
add_heading(doc, 'Shared data, concurrency, and access control', 3)
for t in [
    'A queue shared by several devices must have one source of truth for ticket order. PostgreSQL documents explicit row locking as a way to coordinate transactions that access the same data. In the project schema, ticket issuance locks the current session row before finding the next order and inserting a ticket. A unique constraint on the session and queue-order pair supplies an additional integrity check. This design is intended to prevent separate kiosks from independently assigning the same next queue number. Actual behavior still depends on the schema being applied to the intended database and should be confirmed in multi-device acceptance testing.',
    'Supabase documentation describes PostgreSQL Row Level Security as a database mechanism for controlling which rows clients can access, used together with grants and policies. The project enables row-level security on its public data tables and exposes ticket and staff actions through database functions. Staff sign-in and role checks restrict queue management, and administrator checks protect session controls. Public snapshots are intentionally limited to ticket codes, statuses, order, and room labels. These controls reduce unnecessary exposure, although they do not establish the real-world identity of a student using an anonymous kiosk.'
]: add_body(doc,t)

add_heading(doc, '2.2 Related Systems', 2)
for t in [
    'Chamilco, Pacheco, Peñaranda, Felix, and Ruiz (2023) presented a digital enrollment system for educational institutions in Materials Today: Proceedings. Their work is related through its focus on using a digital system to support institutional enrollment processes. The present project has a narrower operational goal: it coordinates ticket order and movement between a teacher meeting and track-based room destinations. It does not attempt to replace student registration, course enrollment, or official records.',
    'Himo, Medina, Santos, Servito, and Alegado (2022) described a Community Request Queue Management System for the Local Government Unit of Cabanatuan City. The system addresses queue and request handling through a digital workflow. Its public-service context differs from senior high school enrollment, but it demonstrates a related design pattern: users submit requests, staff process them, and the system preserves a retrievable status. The enrollment app adds grade-specific track selection, two service stages, a Brigada slip requirement, and track-to-room directions.',
    'Commercial queue platforms also commonly separate ticket entry, staff consoles, and customer-facing displays. Such products provide useful examples of these interface roles, but the project’s functional description is based on the school’s own workflow and the inspected application rather than on claims about a particular vendor’s performance. Its main local requirement is to use one shared queue across devices and keep the staff decisions that require school knowledge under teacher control.'
]: add_body(doc,t)

add_heading(doc, '2.3 Synthesis', 2)
for t in [
    'The literature connects queue fairness to an understandable service order, waiting experience to useful status information, and system acceptance to perceived usefulness and ease of use. Research on digital enrollment and service queues shows that these ideas can be applied to institutional processes, while database documentation explains how a shared queue can coordinate concurrent requests and restrict access. Together, these sources support a hybrid design with a public ticket flow, a staff-operated dashboard, a shared database, and limited public displays.',
    'The ENROLLEMENT HYBRID QUEUEING SYSTEM is tailored to Dona Carmen Denia National High School’s two-step process. It uses grade-specific selection, an ordered Step 1 queue, staff-managed call and no-show actions, recording of the Brigada slip, and track-based routing to placeholder rooms. It leaves document verification, orientation verification, the STEM grade decision, and classroom assignment to school personnel. These boundaries keep the app from presenting itself as an automated admissions decision-maker. User acceptance, time saved, error rates, and production readiness remain matters for later testing rather than established outcomes of this manuscript.'
]: add_body(doc,t)
doc.add_page_break()

add_heading(doc, 'Chapter 3', 1)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; set_font(p.add_run('TECHNICAL BACKGROUND AND METHODOLOGY'), size=14, bold=True)
add_heading(doc, '3.1 System Overview', 2)
for t in [
    'The application is a browser-based enrollment queue with four user-facing roles: student or parent, teacher or staff, administrator, and public-display viewer. Students and parents use the kiosk without creating an account. Staff sign in through Supabase Auth to manage queue actions. Administrator role checks protect session controls. Public displays request a limited snapshot and show the teacher call or track room direction without exposing student names or student numbers.',
    'When connected to Supabase, kiosk requests call a database function that validates the selected values and current session, applies request throttling, assigns the next order while locking the session row, and stores a ticket. The database records session, ticket, queue-event, staff-role, and track-room mapping data. Staff actions are handled through a role-checked function that enforces allowed state changes. Staff views refresh through Supabase Realtime. Public displays poll a limited snapshot at intervals. A local demonstration mode stores data in the current browser and is not a shared multi-device deployment.'
]: add_body(doc,t)
add_figure(doc, architecture, width=6.35, label='Figure 1', caption='System architecture based on the current application and Supabase schema. Public and authenticated operations use the same configured database.')

add_heading(doc, '3.2 Development Model', 2)
for t in [
    'The project followed an iterative development approach. The team refined the user flow as the enrollment requirements became clearer, including the Grade 11 and Grade 12 choices, the STEM guidance, the Brigada slip requirement, separate displays, and placeholder room routing. The browser interface, database schema, and operating instructions were adjusted to reflect those workflow decisions.',
    'Each iteration can be described in four practical activities: clarify the school task and roles; update the interface or queue behavior; connect or revise the database function and access rules; and review the flow against the expected staff procedure. This approach fits a workflow where teachers need to confirm that the screen labels and transitions match their process. The manuscript does not report measured iteration outcomes or a completed formal usability study.'
]: add_body(doc,t)

add_heading(doc, '3.3 Tools and Technologies', 2)
rows = [
    ('HTML', 'Structures the public kiosk, staff dashboard, administrator controls, and display views.'),
    ('CSS', 'Provides responsive layout and visual styling for desktop and kiosk-sized screens.'),
    ('JavaScript', 'Handles view navigation, input checks, queue rendering, staff interactions, display polling, and browser speech announcements.'),
    ('Supabase JavaScript client', 'Connects the browser application to Supabase Auth, database functions, and Realtime when configured.'),
    ('Supabase PostgreSQL', 'Stores the shared enrollment session, queue tickets, queue events, staff roles, and track-to-room mappings.'),
    ('Supabase Auth and Row Level Security', 'Authenticate staff and enforce role-based access to protected queue and session actions.'),
    ('Browser speech synthesis', 'Optionally reads a newly announced teacher call or Step 2 room direction on a display device.'),
    ('Web browser and networked devices', 'Run the kiosk, staff dashboard, and public displays on separate devices that point to the same configured project.')
]
table=doc.add_table(rows=1, cols=2); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.style='Table Grid'
for i, title in enumerate(['Tool or technology','Use in the project']):
    c=table.rows[0].cells[i]; c.text=title; set_cell_fill(c,GREEN); set_cell_margins(c)
    for r in c.paragraphs[0].runs: set_font(r,size=9.5,bold=True,color='FFFFFF')
set_repeat_table_header(table.rows[0])
for a,b in rows:
    cs=table.add_row().cells
    cs[0].text=a; cs[1].text=b
    for c in cs:
        set_cell_margins(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in c.paragraphs:
            for r in p.runs: set_font(r,size=9)
    set_cell_fill(cs[0],PALE)

add_heading(doc, '3.4 System Design', 2)
add_heading(doc, 'User flow', 3)
add_body(doc, 'The student flow starts with the document and orientation attestations, followed by the grade-specific track choices. The database issues a ticket only while the session is active and after the required fields are selected. The Grade 11 STEM grade rule is a school guidance checkpoint, not an automated rule in the application. Staff call the ticket for the teacher meeting, then record the Brigada slip. Once Step 1 is complete, the app announces the mapped room. At that room, the teacher assigns the classroom. The staff process supports recall and skip actions for a student who is delayed or absent when called.')
add_figure(doc, student_flow, width=6.1, label='Figure 2', caption='Student and enrollment workflow. The manual STEM checkpoint is a school procedure outside the app.')
add_heading(doc, 'Interface design', 3)
add_body(doc, 'The kiosk uses a short sequence of screens so students can enter the required information before requesting a ticket. The staff interface centers on the current ticket and the ordered waiting list, with distinct controls for calling, recalling, completing, and skipping. The two public displays separate the teacher call from the later room direction. The administrator view contains session status and labels. The wireframes below summarize these roles and screen content; they are design illustrations and do not replace the running application.')
add_figure(doc, wireframe, width=6.35, label='Figure 3', caption='Role-based wireframe summary aligned with the implemented student, staff, administrator, and display flows.')
add_heading(doc, 'Data design', 3)
add_body(doc, 'The shared database is organized around the current enrollment session and the tickets issued within it. A session stores its name, teacher station label, status, and current-session indicator. Each queue ticket stores a public code, session identifier, unique queue order, grade, pathway, track, progress, status, event timestamps, and optional room label. Queue events preserve actions such as ticket creation, teacher calls, completion, skips, and Brigada recording. Staff roles associate an authenticated user with staff or administrator access. Track-room mappings translate a track selection into a room label. The current setup uses Room 1 through Room 7 as placeholders.')
add_body(doc, 'The kiosk records no student name or number in this queue schema. The public display reads only the snapshot fields required for a ticket announcement. Direct anonymous table reads and writes are restricted; ticket issuance and staff actions use database functions. If the project is configured for local demo mode, browser storage replaces this shared database and queue state remains local to that browser.')

add_heading(doc, '3.5 Testing Plan', 2)
add_body(doc, 'Testing should verify expected behavior in both the browser and the configured shared database. The test setup should use nonproduction sample records, at least two kiosk devices or independent browser sessions, one staff account, one administrator account, and two public display screens. No real student names or grades should be entered into test tickets.')
test_rows = [
    ('Kiosk prerequisites', 'Ticket request is blocked until document check and orientation are acknowledged; valid choices can proceed.'),
    ('Grade and track choices', 'Grade 11 pathway and track choices, plus Grade 12 previous-track choice, match allowed values.'),
    ('STEM guidance', 'For Grade 11 STEM, the separate school procedure refers students who do not meet or are unsure of the 90-per-subject Grade 10 rule to a teacher; the app does not claim to verify grades.'),
    ('Concurrent ticket requests', 'Two devices requesting tickets at nearly the same time receive different public codes and unique queue orders in the same session.'),
    ('FIFO call behavior', 'Staff call the earliest eligible waiting ticket; recall refreshes the announcement without changing its place.'),
    ('Skip and service actions', 'A called ticket can be marked no-show; invalid status transitions are rejected and the next eligible ticket can be called.'),
    ('Step 1 completion', 'Teacher meeting and Brigada completion are recorded as required; the room route appears after the Brigada slip is recorded.'),
    ('Room routing', 'Each of the seven configured tracks maps to its expected placeholder room; the room display shows ticket code and room label.'),
    ('Role and privacy checks', 'Signed-out users cannot run staff actions; staff cannot change administrator-only session settings; public snapshots do not include student names or numbers.'),
    ('Session controls', 'Pause prevents new requests, resume reopens requests, and closing follows the rule for an active ticket.'),
    ('Usability review', 'Representative students or parents and staff complete assigned tasks; record completion, observed errors, and feedback without claiming results before the review.')
]
table=doc.add_table(rows=1, cols=2); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.style='Table Grid'
for i,title in enumerate(['Test area','Expected result']):
    c=table.rows[0].cells[i]; c.text=title; set_cell_fill(c,GREEN); set_cell_margins(c)
    for r in c.paragraphs[0].runs: set_font(r,size=9.5,bold=True,color='FFFFFF')
set_repeat_table_header(table.rows[0])
for a,b in test_rows:
    cs=table.add_row().cells; cs[0].text=a; cs[1].text=b
    for c in cs:
        set_cell_margins(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in c.paragraphs:
            for r in p.runs: set_font(r,size=8.5)
    set_cell_fill(cs[0],PALE)

doc.add_page_break()
add_heading(doc, 'References', 1)
sources = [
    'Chamilco, M., Pacheco, A., Peñaranda, C., Felix, E., & Ruiz, M. (2023). Materials and methods on digital enrollment system for educational institutions. Materials Today: Proceedings, 81, 718–722. https://doi.org/10.1016/j.matpr.2021.04.213',
    'Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. MIS Quarterly, 13(3), 319–340. https://doi.org/10.2307/249008',
    'Himo, A. J. J., Medina, A. G. M., Santos, J. M., Servito, J. G., & Alegado, R. T. (2022). Community request queue management system for Local Government Unit of Cabanatuan City. International Journal of Advanced Trends in Computer Science and Engineering, 11(6), 285–293. https://doi.org/10.30534/IJATCSE/2022/091162022',
    'International Organization for Standardization. (2018). Ergonomics of human-system interaction: Part 11: Usability: Definitions and concepts (ISO Standard No. 9241-11:2018). https://www.iso.org/standard/63500.html',
    'Larson, R. C. (1987). Perspectives on queues: Social justice and the psychology of queueing. Operations Research, 35(6), 895–905. https://doi.org/10.1287/opre.35.6.895',
    'Nah, F. F.-H. (2004). A study on tolerable waiting time: How long are Web users willing to wait? Behaviour & Information Technology, 23(3), 153–163. https://doi.org/10.1080/01449290410001669914',
    'PostgreSQL Global Development Group. (2025). Explicit locking. PostgreSQL 18 documentation. https://www.postgresql.org/docs/18/explicit-locking.html',
    'Supabase. (2026). Row level security. Supabase documentation. Retrieved November 18, 2026, from https://supabase.com/docs/guides/database/postgres/row-level-security',
    'Supabase. (2026). Database functions. Supabase documentation. Retrieved November 18, 2026, from https://supabase.com/docs/guides/database/functions'
]
for source in sources: add_source(doc,source)

# Remove any em dash glyphs introduced by source text or typographic citations.
for p in doc.paragraphs:
    for r in p.runs:
        if '\u2014' in r.text: r.text = r.text.replace('\u2014', ':')
        if '\u2013' in r.text: r.text = r.text.replace('\u2013', '-')
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs:
                    if '\u2014' in r.text: r.text = r.text.replace('\u2014', ':')
                    if '\u2013' in r.text: r.text = r.text.replace('\u2013', '-')

doc.core_properties.title = 'ENROLLEMENT HYBRID QUEUEING SYSTEM'
doc.core_properties.subject = 'Capstone manuscript, Chapters 1–3'
doc.core_properties.author = 'Bhen Anthony M. Hinlayagan; Andrei Mei Villanueva; Decy Mae V. Engcoy; Raizza Bolivar Balingasa'
doc.core_properties.keywords = 'enrollment, queueing system, capstone, Chapters 1-3'
path = OUT / 'ENROLLEMENT_HYBRID_QUEUING_SYSTEM_Chapters_1-3.docx'
doc.save(path)
print(path)
print('figure sources:', student_flow, architecture, wireframe)
