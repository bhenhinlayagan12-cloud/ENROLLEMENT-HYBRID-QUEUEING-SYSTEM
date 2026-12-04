from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

COLORS = {
    "admin": {"fill": "#FFEDD5", "stroke": "#EA580C", "font": "#431407"},
    "teacher": {"fill": "#EDE9FE", "stroke": "#7C3AED", "font": "#2E1065"},
    "staff": {"fill": "#CCFBF1", "stroke": "#0F766E", "font": "#134E4A"},
    "student": {"fill": "#DCFCE7", "stroke": "#16A34A", "font": "#14532D"},
    "decision": {"fill": "#FEF3C7", "stroke": "#D97706", "font": "#422006"},
    "error": {"fill": "#FEE2E2", "stroke": "#DC2626", "font": "#450A0A"},
    "note": {"fill": "#F1F5F9", "stroke": "#64748B", "font": "#0F172A"},
    "server": {"fill": "#DBEAFE", "stroke": "#2563EB", "font": "#172554"},
    "data": {"fill": "#E0F2FE", "stroke": "#0284C7", "font": "#082F49"},
    "neutral": {"fill": "#F8FAFC", "stroke": "#94A3B8", "font": "#1E293B"},
}


def new_model(width, height):
    model = ET.Element("mxGraphModel", {
        "dx": str(width), "dy": str(height), "grid": "1", "gridSize": "10",
        "guides": "1", "tooltips": "1", "connect": "1", "arrows": "1",
        "fold": "1", "page": "1", "pageScale": "1", "pageWidth": str(width),
        "pageHeight": str(height), "math": "0", "shadow": "0",
    })
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})
    return model, root


def node(root, cell_id, label, x, y, width, height, kind, palette, font_size=14, align="center"):
    c = COLORS[palette]
    label = label.replace("\n", "<br>")
    shapes = {
        "start": "ellipse;",
        "end": "ellipse;",
        "io": "shape=parallelogram;",
        "process": "rounded=0;",
        "decision": "rhombus;",
        "note": "shape=note;",
        "container": "rounded=1;",
        "cylinder": "shape=cylinder3;boundedLbl=1;backgroundOutline=1;",
        "text": "text;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;spacing=0;",
    }
    style = shapes[kind]
    if kind != "text":
        style += "whiteSpace=wrap;html=1;align=center;verticalAlign=middle;spacing=8;"
        style += f"fillColor={c['fill']};strokeColor={c['stroke']};fontColor={c['font']};"
    else:
        style += f"html=1;fontColor={c['font']};"
    if kind == "note":
        style += "align=left;verticalAlign=middle;"
    style += f"fontSize={font_size};"
    cell = ET.SubElement(root, "mxCell", {
        "id": cell_id, "value": label, "style": style, "vertex": "1", "parent": "1"
    })
    ET.SubElement(cell, "mxGeometry", {
        "x": str(x), "y": str(y), "width": str(width), "height": str(height), "as": "geometry"
    })
    return cell


def title(root, label, width):
    node(root, "title", label, 38, 18, width - 76, 42, "text", "neutral", 22, "left")


def edge(root, edge_id, source, target, label="", start=(0.5, 1), end=(0.5, 0), points=None,
         color="#475569", dashed=False, both=False):
    style = (
        "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        f"strokeColor={color};strokeWidth=1.6;fontColor=#334155;fontSize=12;"
        "labelBackgroundColor=#FFFFFF;endArrow=block;endFill=1;"
    )
    if dashed:
        style += "dashed=1;"
    if both:
        style += "startArrow=block;startFill=1;"
    style += f"exitX={start[0]};exitY={start[1]};entryX={end[0]};entryY={end[1]};"
    cell = ET.SubElement(root, "mxCell", {
        "id": edge_id, "value": label, "style": style, "edge": "1", "parent": "1",
        "source": source, "target": target,
    })
    geometry = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
    if points:
        array = ET.SubElement(geometry, "Array", {"as": "points"})
        for px, py in points:
            ET.SubElement(array, "mxPoint", {"x": str(px), "y": str(py)})


def add_page(mxfile, page_id, name, width, height, build):
    diagram = ET.SubElement(mxfile, "diagram", {"id": page_id, "name": name})
    model, root = new_model(width, height)
    build(root, width, height)
    diagram.append(model)
    return diagram


def mxfile():
    return ET.Element("mxfile", {
        "host": "app.diagrams.net", "modified": "2026-11-18T00:00:00.000Z",
        "agent": "Codex", "version": "24.7.17", "type": "device"
    })


def write_drawio(path, diagrams):
    out = mxfile()
    for item in diagrams:
        add_page(out, *item)
    ET.indent(out, space="  ")
    ET.ElementTree(out).write(path, encoding="utf-8", xml_declaration=True)


def build_admin(root, width, height):
    title(root, "ADMIN FLOW · SESSION AND ACCESS MANAGEMENT", width)
    p = "admin"
    node(root, "start", "Open admin console", 550, 75, 400, 62, "start", p)
    node(root, "login", "Enter staff email and password", 550, 165, 400, 72, "io", p)
    node(root, "creds", "Credentials valid?", 550, 270, 400, 104, "decision", "decision")
    node(root, "badlogin", "Sign-in failed\nShow a generic error", 70, 280, 370, 84, "process", "error")
    node(root, "retry", "Retry sign-in?", 70, 395, 370, 94, "decision", "decision")
    node(root, "exitlogin", "Leave sign-in", 70, 535, 370, 62, "end", p)
    node(root, "rolecheck", "Assigned role is admin?", 550, 420, 400, 100, "decision", "decision")
    node(root, "denied", "Access denied\nStaff accounts cannot change session settings", 1070, 430, 390, 88, "process", "error")
    node(root, "console", "Admin console\nReview the session and queue activity", 550, 560, 400, 82, "process", p)
    node(root, "available", "Session data available?", 550, 670, 400, 104, "decision", "decision")
    node(root, "connection", "Show connection error", 1070, 680, 390, 84, "process", "error")
    node(root, "connretry", "Retry connection?", 1070, 800, 390, 94, "decision", "decision")
    node(root, "task", "Edit session details or pause / resume / close ticket requests", 550, 810, 400, 92, "process", p)
    node(root, "closing", "Closing ticket requests?", 550, 930, 400, 104, "decision", "decision")
    node(root, "active", "Any ticket called or in service?", 550, 1065, 400, 104, "decision", "decision")
    node(root, "resolve", "Finish or skip the current ticket before closing", 1070, 1075, 390, 84, "process", "error")
    node(root, "save", "Save through the admin-checked database function", 550, 1205, 400, 76, "process", p)
    node(root, "saved", "Save succeeded?", 550, 1310, 400, 96, "decision", "decision")
    node(root, "savefail", "Show save error\nRetry the task", 70, 1320, 370, 82, "process", "error")
    node(root, "updated", "Refresh the admin view and shared queue status", 550, 1440, 400, 74, "process", p)
    node(root, "more", "More admin work?", 550, 1540, 400, 96, "decision", "decision")
    node(root, "logout", "Sign out", 550, 1680, 400, 62, "end", p)
    node(root, "note", "Staff accounts and role assignments are provisioned in Supabase. Room mappings are configured in the database; the Admin console does not edit roles or mappings.", 1070, 1305, 390, 120, "note", "note", 12, "left")

    edge(root, "e1", "start", "login", color=COLORS[p]["stroke"])
    edge(root, "e2", "login", "creds", color=COLORS[p]["stroke"])
    edge(root, "e3", "creds", "badlogin", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e4", "badlogin", "retry", color=COLORS[p]["stroke"])
    edge(root, "e5", "retry", "login", "Yes", (1, .5), (0, .5), [(500, 442), (500, 201)], COLORS[p]["stroke"])
    edge(root, "e6", "retry", "exitlogin", "No", color=COLORS[p]["stroke"])
    edge(root, "e7", "creds", "rolecheck", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e8", "rolecheck", "console", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e9", "rolecheck", "denied", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e10", "denied", "logout", "Sign out", (1, .5), (1, .5), [(1520, 474), (1520, 1711)], COLORS[p]["stroke"])
    edge(root, "e11", "console", "available", color=COLORS[p]["stroke"])
    edge(root, "e12", "available", "task", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e13", "available", "connection", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e14", "connection", "connretry", color=COLORS[p]["stroke"])
    edge(root, "e15", "connretry", "console", "Yes", (1, .5), (1, .5), [(1540, 847), (1540, 601)], COLORS[p]["stroke"])
    edge(root, "e16", "connretry", "logout", "No · sign out", (1, .5), (1, .5), [(1560, 847), (1560, 1711)], COLORS[p]["stroke"])
    edge(root, "e17", "task", "closing", color=COLORS[p]["stroke"])
    edge(root, "e18", "closing", "active", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e19", "closing", "save", "No", (0, .5), (0, .5), [(515, 982), (515, 1243)], COLORS[p]["stroke"])
    edge(root, "e20", "active", "resolve", "Yes", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e21", "active", "save", "No", color=COLORS[p]["stroke"])
    edge(root, "e22", "resolve", "save", "Then save", (0, .5), (1, .5), [(1010, 1117), (1010, 1243)], COLORS[p]["stroke"])
    edge(root, "e23", "save", "saved", color=COLORS[p]["stroke"])
    edge(root, "e24", "saved", "updated", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e25", "saved", "savefail", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e26", "savefail", "task", "Retry", (1, .5), (0, .5), [(500, 1361), (500, 856)], COLORS[p]["stroke"])
    edge(root, "e27", "updated", "more", color=COLORS[p]["stroke"])
    edge(root, "e28", "more", "console", "Yes", (1, .5), (1, .5), [(1580, 1588), (1580, 601)], COLORS[p]["stroke"])
    edge(root, "e29", "more", "logout", "No", color=COLORS[p]["stroke"])


def build_teacher(root, width, height):
    title(root, "TEACHER FLOW · STEP 1 MEETING", width)
    p = "teacher"
    node(root, "start", "Open the teacher station", 550, 75, 400, 62, "start", p)
    node(root, "login", "Enter staff email and password", 550, 165, 400, 72, "io", p)
    node(root, "creds", "Credentials valid?", 550, 270, 400, 104, "decision", "decision")
    node(root, "badlogin", "Sign-in failed\nShow a generic error", 70, 280, 370, 84, "process", "error")
    node(root, "retry", "Retry sign-in?", 70, 395, 370, 94, "decision", "decision")
    node(root, "exitlogin", "Leave sign-in", 70, 535, 370, 62, "end", p)
    node(root, "staffrole", "Account has staff access?", 550, 420, 400, 100, "decision", "decision")
    node(root, "denied", "Access denied\nAsk an admin for the staff role", 1070, 430, 390, 84, "process", "error")
    node(root, "dashboard", "Teacher station queue view", 550, 555, 400, 78, "process", p)
    node(root, "ready", "Prepared Step 1 ticket waiting?", 550, 660, 400, 100, "decision", "decision")
    node(root, "wait", "Wait or refresh the queue", 70, 670, 370, 82, "process", p)
    node(root, "call", "Call the earliest waiting ticket", 550, 790, 400, 76, "process", p)
    node(root, "arrived", "Student arrived?", 550, 895, 400, 96, "decision", "decision")
    node(root, "missed", "Recall the call; mark no-show only before service starts", 1070, 905, 390, 84, "process", "error")
    node(root, "meeting", "Hold the teacher meeting\nReview track, documents, and eligibility", 550, 1025, 400, 90, "process", p)
    node(root, "eligible", "Requirements complete and eligibility approved?", 550, 1145, 400, 104, "decision", "decision")
    node(root, "resolve", "Resolve missing items with enrollment staff, then revisit the meeting", 70, 1155, 370, 92, "process", "error")
    node(root, "complete", "Record teacher-meeting completion\nBrigada remains a Step 1 sub-requirement", 550, 1280, 400, 88, "process", p)
    node(root, "next", "Save the result and call the next eligible Step 1 ticket", 550, 1395, 400, 82, "process", p)
    node(root, "again", "Handle another Step 1 ticket?", 550, 1505, 400, 96, "decision", "decision")
    node(root, "logout", "Sign out", 550, 1645, 400, 62, "end", p)
    node(root, "role-note", "Teachers use staff accounts in the current app. There is no separate Teacher database role.", 1070, 555, 390, 92, "note", "note", 12, "left")
    node(root, "hold-note", "The app does not have a formal hold or rejection status. Staff help resolve missing requirements before the teacher meeting is completed.", 1070, 1280, 390, 100, "note", "note", 12, "left")

    edge(root, "e1", "start", "login", color=COLORS[p]["stroke"])
    edge(root, "e2", "login", "creds", color=COLORS[p]["stroke"])
    edge(root, "e3", "creds", "badlogin", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e4", "badlogin", "retry", color=COLORS[p]["stroke"])
    edge(root, "e5", "retry", "login", "Yes", (1, .5), (0, .5), [(500, 442), (500, 201)], COLORS[p]["stroke"])
    edge(root, "e6", "retry", "exitlogin", "No", color=COLORS[p]["stroke"])
    edge(root, "e7", "creds", "staffrole", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e8", "staffrole", "dashboard", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e9", "staffrole", "denied", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e10", "denied", "logout", "Sign out", (1, .5), (1, .5), [(1520, 472), (1520, 1676)], COLORS[p]["stroke"])
    edge(root, "e11", "dashboard", "ready", color=COLORS[p]["stroke"])
    edge(root, "e12", "ready", "call", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e13", "ready", "wait", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e14", "wait", "dashboard", "Refresh", (1, .5), (0, .5), [(500, 711), (500, 594)], COLORS[p]["stroke"])
    edge(root, "e15", "call", "arrived", color=COLORS[p]["stroke"])
    edge(root, "e16", "arrived", "meeting", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e17", "arrived", "missed", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e18", "missed", "dashboard", "After recall or no-show", (1, .5), (1, .5), [(1500, 947), (1500, 594)], COLORS[p]["stroke"])
    edge(root, "e19", "meeting", "eligible", color=COLORS[p]["stroke"])
    edge(root, "e20", "eligible", "complete", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e21", "eligible", "resolve", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e22", "resolve", "meeting", "Revisit", (1, .5), (0, .5), [(500, 1201), (500, 1070)], COLORS[p]["stroke"])
    edge(root, "e23", "complete", "next", color=COLORS[p]["stroke"])
    edge(root, "e24", "next", "again", color=COLORS[p]["stroke"])
    edge(root, "e25", "again", "dashboard", "Yes", (1, .5), (1, .5), [(1550, 1553), (1550, 594)], COLORS[p]["stroke"])
    edge(root, "e26", "again", "logout", "No", color=COLORS[p]["stroke"])


def build_staff(root, width, height):
    title(root, "STAFF FLOW · SHARED QUEUE, STEP 1, AND STEP 2", width)
    p = "staff"
    node(root, "start", "Open staff queue dashboard", 760, 72, 420, 62, "start", p)
    node(root, "login", "Enter staff email and password", 760, 160, 420, 72, "io", p)
    node(root, "creds", "Credentials valid?", 760, 265, 420, 104, "decision", "decision")
    node(root, "badlogin", "Sign-in failed\nShow a generic error", 70, 275, 400, 84, "process", "error")
    node(root, "retry", "Retry sign-in?", 70, 390, 400, 94, "decision", "decision")
    node(root, "exitlogin", "Leave sign-in", 70, 530, 400, 62, "end", p)
    node(root, "role", "Account has staff or admin access?", 760, 415, 420, 100, "decision", "decision")
    node(root, "denied", "Access denied\nAsk an admin to assign a role", 1320, 425, 400, 84, "process", "error")
    node(root, "dashboard", "Queue dashboard\nShared online + on-site Step 1 queue", 760, 545, 420, 80, "process", p)
    node(root, "ready", "Prepared Step 1 ticket waiting?", 760, 655, 420, 100, "decision", "decision")
    node(root, "wait", "No ticket ready\nWait or refresh", 70, 665, 400, 82, "process", p)
    node(root, "choose", "Choose a queue task", 760, 790, 420, 110, "decision", "decision")
    node(root, "call", "Call the earliest Step 1 ticket\nStep 1 public display updates", 70, 800, 400, 92, "process", p)
    node(root, "manage", "Manage current ticket\nStart, complete meeting, recall, or skip", 760, 930, 420, 88, "process", p)
    node(root, "state", "Does the ticket state allow this action?", 760, 1050, 420, 104, "decision", "decision")
    node(root, "statefail", "Show not-ready error\nSkip only before service starts", 1760, 920, 350, 86, "process", "error")
    node(root, "save", "Save queue transition and activity event", 760, 1185, 420, 76, "process", p)
    node(root, "post", "Choose a post-meeting task", 1320, 800, 400, 92, "process", p)
    node(root, "postkind", "Step 1 Brigada sub-requirement?", 1320, 925, 400, 104, "decision", "decision")
    node(root, "brigready", "Teacher meeting complete and not yet signed?", 1320, 1060, 400, 100, "decision", "decision")
    node(root, "brigfail", "Not ready\nComplete the teacher meeting first", 1760, 1070, 350, 82, "process", "error")
    node(root, "brigsave", "Record Brigada slip/sign-off\nCompletes Step 1", 1320, 1190, 400, 82, "process", p)
    node(root, "roomready", "Step 1 complete and earliest eligible for Step 2?", 1320, 1310, 400, 104, "decision", "decision")
    node(root, "roomfail", "Wait for Step 1 or an earlier ticket", 1760, 1320, 350, 82, "process", "error")
    node(root, "mapping", "Room mapping exists?", 1320, 1445, 400, 100, "decision", "decision")
    node(root, "nomap", "No room mapped\nAsk an admin to configure the track mapping", 1760, 1455, 350, 86, "process", "error")
    node(root, "assign", "Assign the mapped room\nStep 2 public display updates", 1320, 1570, 400, 82, "process", p)
    node(root, "refresh", "Refresh queue and activity history", 760, 1690, 420, 76, "process", p)
    node(root, "again", "Continue queue work?", 760, 1795, 420, 96, "decision", "decision")
    node(root, "logout", "Sign out", 760, 1935, 420, 62, "end", p)
    node(root, "note", "Staff can call and manage Step 1 tickets. A Brigada slip is required to finish Step 1. Step 2 shows the mapped track room on its public display; the teacher there assigns the classroom outside this app.", 1320, 1670, 790, 90, "note", "note", 12, "left")

    edge(root, "e1", "start", "login", color=COLORS[p]["stroke"])
    edge(root, "e2", "login", "creds", color=COLORS[p]["stroke"])
    edge(root, "e3", "creds", "badlogin", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e4", "badlogin", "retry", color=COLORS[p]["stroke"])
    edge(root, "e5", "retry", "login", "Yes", (1, .5), (0, .5), [(700, 437), (700, 196)], COLORS[p]["stroke"])
    edge(root, "e6", "retry", "exitlogin", "No", color=COLORS[p]["stroke"])
    edge(root, "e7", "creds", "role", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e8", "role", "dashboard", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e9", "role", "denied", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e10", "denied", "logout", "Sign out", (1, .5), (1, .5), [(2180, 467), (2180, 1966)], COLORS[p]["stroke"])
    edge(root, "e11", "dashboard", "ready", color=COLORS[p]["stroke"])
    edge(root, "e12", "ready", "choose", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e13", "ready", "wait", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e14", "wait", "dashboard", "Refresh", (1, .5), (0, .5), [(700, 706), (700, 585)], COLORS[p]["stroke"])
    edge(root, "e15", "choose", "call", "Call next", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e16", "choose", "manage", "Manage ticket", color=COLORS[p]["stroke"])
    edge(root, "e17", "choose", "post", "Brigada / room", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e18", "call", "refresh", "After call", (1, .5), (0, .5), [(520, 846), (520, 1728)], COLORS[p]["stroke"])
    edge(root, "e19", "manage", "state", color=COLORS[p]["stroke"])
    edge(root, "e20", "state", "save", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e21", "state", "statefail", "No", (1, .5), (0, .5), [(1200, 1102), (1200, 770), (1935, 770), (1935, 963)], COLORS[p]["stroke"])
    edge(root, "e22", "statefail", "manage", "Choose a valid action", (0, .5), (1, .5), [(1740, 963), (1740, 1045), (1200, 1045), (1200, 974)], COLORS[p]["stroke"])
    edge(root, "e23", "save", "refresh", color=COLORS[p]["stroke"])
    edge(root, "e24", "post", "postkind", color=COLORS[p]["stroke"])
    edge(root, "e25", "postkind", "brigready", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e26", "postkind", "roomready", "No · Step 2", (0, .5), (0, .5), [(1280, 977), (1280, 1362)], COLORS[p]["stroke"])
    edge(root, "e27", "brigready", "brigsave", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e28", "brigready", "brigfail", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e29", "brigfail", "postkind", "Resolve then retry", (.5, 1), (1, .5), [(1935, 1160), (1750, 1160), (1750, 977)], COLORS[p]["stroke"])
    edge(root, "e30", "brigsave", "refresh", "Step 1 complete", (0, .5), (1, .5), [(1260, 1231), (1210, 1231), (1210, 1728)], COLORS[p]["stroke"])
    edge(root, "e31", "roomready", "mapping", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e32", "roomready", "roomfail", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e33", "roomfail", "roomready", "Retry later", (.5, 1), (1, .5), [(1935, 1402), (1750, 1420), (1750, 1362)], COLORS[p]["stroke"])
    edge(root, "e34", "mapping", "assign", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e35", "mapping", "nomap", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e36", "nomap", "mapping", "After admin update", (.5, 1), (1, .5), [(1935, 1541), (1935, 1560), (1750, 1495)], COLORS[p]["stroke"])
    edge(root, "e37", "assign", "refresh", "Step 2 display", (0, .5), (1, .5), [(1280, 1611), (1210, 1611), (1210, 1728)], COLORS[p]["stroke"])
    edge(root, "e38", "refresh", "again", color=COLORS[p]["stroke"])
    edge(root, "e39", "again", "dashboard", "Yes", (1, .5), (1, .5), [(2150, 1843), (2150, 585)], COLORS[p]["stroke"])
    edge(root, "e40", "again", "logout", "No", color=COLORS[p]["stroke"])


def build_student(root, width, height):
    title(root, "STUDENT / PARENT FLOW · ONLINE OR ON-SITE", width)
    p = "student"
    node(root, "start", "Open enrollment in a browser or at the on-site kiosk", 710, 72, 440, 66, "start", p)
    node(root, "public", "Public enrollment\nNo student login in the current app", 710, 165, 440, 76, "io", p)
    node(root, "active", "Step 1 ticket requests open?", 710, 270, 440, 104, "decision", "decision")
    node(root, "closed", "Session paused or closed\nAsk staff or return later", 80, 280, 420, 86, "process", "error")
    node(root, "closed-end", "End for now", 80, 405, 420, 62, "end", p)
    node(root, "prep", "Confirm document check and orientation are complete", 710, 410, 440, 78, "process", p)
    node(root, "requirements", "Both preparation requirements complete?", 710, 520, 440, 104, "decision", "decision")
    node(root, "missing", "Ask staff for help, then complete the missing requirement", 80, 530, 420, 86, "process", "error")
    node(root, "select", "Choose grade, pathway, and track", 710, 660, 440, 78, "io", p)
    node(root, "valid", "Choices valid?", 710, 765, 440, 100, "decision", "decision")
    node(root, "invalid", "Correct the selection\nThe server rejects invalid combinations", 80, 775, 420, 86, "process", "error")
    node(root, "capacity", "Queue full?", 710, 900, 440, 100, "decision", "decision")
    node(root, "full", "Show full-queue message\nAsk staff or try later", 1280, 910, 420, 86, "process", "error")
    node(root, "full-end", "End for now", 1280, 1035, 420, 62, "end", p)
    node(root, "issue", "Submit ticket request\nServer validates fields and assigns FIFO order", 710, 1030, 440, 90, "process", p)
    node(root, "issued", "Ticket issued?", 710, 1150, 440, 96, "decision", "decision")
    node(root, "issuefail", "Show service or rate-limit error\nRetry or ask staff", 80, 1160, 420, 86, "process", "error")
    node(root, "ticket", "Keep or print the Step 1 ticket number", 710, 1280, 440, 76, "io", p)
    node(root, "called", "Ticket called to the teacher station?", 710, 1385, 440, 100, "decision", "decision")
    node(root, "wait", "Wait and watch the separate Step 1 display", 1280, 1395, 420, 86, "process", p)
    node(root, "meeting", "Attend the Step 1 teacher meeting", 710, 1520, 440, 78, "process", p)
    node(root, "approved", "Requirements accepted?", 710, 1625, 440, 100, "decision", "decision")
    node(root, "resolve", "Resolve missing items with enrollment staff, then revisit Step 1", 80, 1635, 420, 90, "process", "error")
    node(root, "brigada", "Complete the Brigada slip / sign-off\nRequired sub-requirement of Step 1", 710, 1760, 440, 90, "process", p)
    node(root, "room", "Go to the mapped track room for classroom assignment", 710, 1885, 440, 76, "process", p)
    node(root, "roomready", "Room assigned in eligible arrival order?", 710, 1990, 440, 100, "decision", "decision")
    node(root, "roomfail", "Wait or ask staff to correct the mapping / order", 1280, 2000, 420, 86, "process", "error")
    node(root, "done", "Check the Step 2 display for ticket number and room", 710, 2125, 440, 78, "io", p)
    node(root, "end", "Enrollment steps complete", 710, 2235, 440, 62, "end", p)
    node(root, "capacity-note", "The current database does not enforce a queue capacity limit. This branch is shown for the intended full-queue behavior.", 1280, 760, 420, 100, "note", "note", 12, "left")
    node(root, "privacy-note", "The two public displays show separate information: Step 1 calls and Step 2 destination rooms after Brigada.", 1280, 1150, 420, 84, "note", "note", 12, "left")

    edge(root, "e1", "start", "public", color=COLORS[p]["stroke"])
    edge(root, "e2", "public", "active", color=COLORS[p]["stroke"])
    edge(root, "e3", "active", "prep", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e4", "active", "closed", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e5", "closed", "closed-end", color=COLORS[p]["stroke"])
    edge(root, "e6", "prep", "requirements", color=COLORS[p]["stroke"])
    edge(root, "e7", "requirements", "select", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e8", "requirements", "missing", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e9", "missing", "prep", "Return", (1, .5), (0, .5), [(650, 573), (650, 449)], COLORS[p]["stroke"])
    edge(root, "e10", "select", "valid", color=COLORS[p]["stroke"])
    edge(root, "e11", "valid", "capacity", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e12", "valid", "invalid", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e13", "invalid", "select", "Correct", (1, .5), (0, .5), [(650, 818), (650, 699)], COLORS[p]["stroke"])
    edge(root, "e14", "capacity", "full", "Yes", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e15", "capacity", "issue", "No", color=COLORS[p]["stroke"])
    edge(root, "e16", "full", "full-end", color=COLORS[p]["stroke"])
    edge(root, "e17", "issue", "issued", color=COLORS[p]["stroke"])
    edge(root, "e18", "issued", "ticket", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e19", "issued", "issuefail", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e20", "issuefail", "issue", "Retry", (1, .5), (0, .5), [(650, 1203), (650, 1075)], COLORS[p]["stroke"])
    edge(root, "e21", "ticket", "called", color=COLORS[p]["stroke"])
    edge(root, "e22", "called", "meeting", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e23", "called", "wait", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e24", "wait", "called", "Check again", (.5, 1), (.5, 1), [(1740, 1495), (1740, 1505), (930, 1505)], COLORS[p]["stroke"])
    edge(root, "e25", "meeting", "approved", color=COLORS[p]["stroke"])
    edge(root, "e26", "approved", "brigada", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e27", "approved", "resolve", "No", (0, .5), (1, .5), color=COLORS[p]["stroke"])
    edge(root, "e28", "resolve", "meeting", "Revisit", (1, .5), (0, .5), [(650, 1680), (650, 1559)], COLORS[p]["stroke"])
    edge(root, "e29", "brigada", "room", color=COLORS[p]["stroke"])
    edge(root, "e30", "room", "roomready", color=COLORS[p]["stroke"])
    edge(root, "e31", "roomready", "done", "Yes", color=COLORS[p]["stroke"])
    edge(root, "e32", "roomready", "roomfail", "No", (1, .5), (0, .5), color=COLORS[p]["stroke"])
    edge(root, "e33", "roomfail", "roomready", "Retry later", (0, .5), (1, .5), [(1240, 2043), (1240, 2080), (1200, 2080), (1200, 2040)], COLORS[p]["stroke"])
    edge(root, "e34", "done", "end", color=COLORS[p]["stroke"])


def build_architecture(root, width, height):
    title(root, "ENROLLMENT HYBRID QUEUEING SYSTEM · ARCHITECTURE", width)
    node(root, "subtitle", "Two enrollment stages use separate public displays. Solid arrows show current app paths; dashed arrows mark optional future messaging.", 40, 62, width - 80, 30, "text", "neutral", 13, "left")
    headers = [(35, "ROLES"), (305, "WEB INTERFACE"), (680, "BACKEND + SECURITY"), (1135, "QUEUEING COMPONENT"), (1510, "DATABASE"), (1890, "PUBLIC OUTPUTS")]
    for i, (x, label) in enumerate(headers):
        node(root, f"head{i}", label, x, 120, 250 if i in (0, 5) else 340, 32, "text", "neutral", 13, "left")

    # Row 1: Student ticket issuance and shared queue order.
    node(root, "student", "Student / Parent\nOnline or on-site", 35, 185, 250, 90, "process", "student")
    node(root, "student-ui", "Enrollment form\nOnline page + on-site kiosk", 305, 185, 340, 90, "process", "student")
    node(root, "student-api", "Public issue RPC\nAllowlist validation · throttling\nNo student account", 680, 175, 390, 110, "process", "server")
    node(root, "queue-issue", "Shared queue engine\nDatabase lock assigns FIFO number", 1135, 175, 340, 110, "process", "staff")
    node(root, "ticket-db", "queue_tickets + sessions\nTicket code and unique order", 1510, 175, 340, 110, "cylinder", "data")
    node(root, "ticket-output", "Ticket number\nStep 1 waiting status", 1890, 185, 250, 90, "process", "student")
    edge(root, "a1", "student", "student-ui", start=(1, .5), end=(0, .5), color=COLORS["student"]["stroke"])
    edge(root, "a2", "student-ui", "student-api", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a3", "student-api", "queue-issue", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a4", "queue-issue", "ticket-db", start=(1, .5), end=(0, .5), color="#0F766E")
    edge(root, "a5", "ticket-db", "ticket-output", start=(1, .5), end=(0, .5), color="#16A34A")

    # Row 2: Teacher and staff work in the same staff queue view.
    node(root, "teacher", "Teacher", 35, 365, 250, 66, "process", "teacher")
    node(root, "staff", "Staff", 35, 455, 250, 66, "process", "staff")
    node(root, "staff-ui", "Staff queue dashboard\nStep 1 calls + ticket work", 305, 385, 340, 110, "process", "staff")
    node(root, "staff-api", "Supabase Auth\nRole check · staff_queue_action\nValid state transitions", 680, 375, 390, 130, "process", "server")
    node(root, "queue-action", "Call earliest Step 1 ticket\nComplete meeting / recall / skip", 1135, 385, 340, 110, "process", "staff")
    node(root, "event-db", "queue_tickets + queue_events\nRLS limits full data to staff", 1510, 385, 340, 110, "cylinder", "data")
    node(root, "step1-display", "Step 1 public display\nTeacher call + browser speech", 1890, 385, 250, 110, "process", "teacher")
    edge(root, "a6", "teacher", "staff-ui", start=(1, .5), end=(0, .35), color=COLORS["teacher"]["stroke"])
    edge(root, "a7", "staff", "staff-ui", start=(1, .5), end=(0, .65), color=COLORS["staff"]["stroke"])
    edge(root, "a8", "staff-ui", "staff-api", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a9", "staff-api", "queue-action", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a10", "queue-action", "event-db", start=(1, .5), end=(0, .5), color="#0F766E")
    edge(root, "a11", "event-db", "step1-display", start=(1, .5), end=(0, .5), color="#7C3AED")

    # Row 3: Staff complete Step 1 and assign a mapped room in Step 2.
    node(root, "step-staff", "Staff\nEnrollment desk", 35, 585, 250, 100, "process", "staff")
    node(root, "step-ui", "Staff post-meeting panel\nBrigada completion + automatic track-room routing", 305, 585, 340, 100, "process", "staff")
    node(root, "step-api", "Supabase Auth + staff role\nstaff_queue_action RPC", 680, 575, 390, 120, "process", "server")
    node(root, "after-steps", "Step 1: record Brigada slip\nStep 2: student goes to mapped track room\nTeacher assigns classroom there", 1135, 575, 340, 120, "process", "staff")
    node(root, "step-db", "queue_tickets + queue_events\ntrack_room_mappings", 1510, 585, 340, 100, "cylinder", "data")
    node(root, "step2-display", "Step 2 public display\nTicket code + mapped track room", 1890, 585, 250, 100, "process", "student")
    edge(root, "a12", "step-staff", "step-ui", start=(1, .5), end=(0, .5), color=COLORS["staff"]["stroke"])
    edge(root, "a13", "step-ui", "step-api", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a14", "step-api", "after-steps", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a15", "after-steps", "step-db", start=(1, .5), end=(0, .5), color="#0F766E")
    edge(root, "a16", "step-db", "step2-display", start=(1, .5), end=(0, .5), color="#16A34A")

    # Row 4: Admin controls the session; staff accounts and room mappings are provisioned separately.
    node(root, "admin", "Admin", 35, 780, 250, 90, "process", "admin")
    node(root, "admin-ui", "Admin console\nSession and station settings", 305, 780, 340, 90, "process", "admin")
    node(root, "admin-api", "Supabase Auth\nAdmin role check + session RPC", 680, 770, 390, 110, "process", "server")
    node(root, "session-actions", "Edit session label / station\nPause, resume, or close requests", 1135, 770, 340, 110, "process", "admin")
    node(root, "session-db", "enrollment_sessions\nqueue_events", 1510, 780, 340, 90, "cylinder", "data")
    edge(root, "a18", "admin", "admin-ui", start=(1, .5), end=(0, .5), color=COLORS["admin"]["stroke"])
    edge(root, "a19", "admin-ui", "admin-api", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a20", "admin-api", "session-actions", start=(1, .5), end=(0, .5), color="#2563EB")
    edge(root, "a21", "session-actions", "session-db", start=(1, .5), end=(0, .5), color="#EA580C")

    # Public display reads are limited; notification and data-security layers are grouped below.
    node(root, "security", "SECURITY AND DATA PROTECTION", 35, 965, 1000, 38, "text", "neutral", 14, "left")
    node(root, "security-box", "TLS · staff authentication · role checks · row-level security · validated and rate-limited RPC inputs · FIFO order committed in the database. Public snapshots expose ticket codes and assigned room labels only; no student name / ID is stored.", 35, 1010, 1000, 84, "note", "note", 13, "left")
    node(root, "notify", "NOTIFICATIONS", 35, 1110, 1000, 34, "text", "neutral", 14, "left")
    node(root, "current-notice", "Current\nStep 1 teacher-call speech\nStep 2 room announcement", 305, 1150, 340, 100, "process", "neutral")
    node(root, "staff-realtime", "Current\nSupabase Realtime refreshes signed-in staff views", 680, 1150, 390, 100, "process", "neutral")
    node(root, "auth-email-note", "Current\nSupabase Auth setup / reset email", 1135, 1150, 340, 100, "process", "neutral")
    node(root, "future-sms", "Future integration\nSMS / queue email provider\nNot wired or configured", 1510, 1150, 340, 100, "note", "note", 12, "left")
    node(root, "public-display-poll", "Both public displays poll a limited snapshot every 5 seconds", 1890, 1150, 250, 100, "process", "neutral")
    edge(root, "a23", "after-steps", "future-sms", "Optional", (1, 1), (0, .5), [(1485, 720), (1485, 1200)], "#64748B", dashed=True)


def build_files():
    role_pages = [
        ("admin-flow", "Admin flow", 1650, 1780, build_admin),
        ("teacher-flow", "Teacher flow", 1650, 1750, build_teacher),
        ("staff-flow", "Staff flow", 2220, 2040, build_staff),
        ("student-parent-flow", "Student / parent flow", 1780, 2340, build_student),
    ]
    architecture_page = [("architecture", "System architecture", 2180, 1280, build_architecture)]
    root_role = ROOT / "Enrollment_Role_Flowcharts.drawio"
    root_arch = ROOT / "Enrollment_System_Architecture.drawio"
    docs_role = DOCS / "Enrollment_Role_Flowcharts.drawio"
    docs_arch = DOCS / "Enrollment_System_Architecture.drawio"
    combined = DOCS / "enrollment-system-diagrams.drawio"
    write_drawio(root_role, role_pages)
    write_drawio(docs_role, role_pages)
    write_drawio(root_arch, architecture_page)
    write_drawio(docs_arch, architecture_page)
    write_drawio(combined, architecture_page + role_pages)


if __name__ == "__main__":
    build_files()
