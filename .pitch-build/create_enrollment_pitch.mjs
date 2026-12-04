import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const deps = 'C:/Users/Mandabon/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const { Presentation, PresentationFile } = await import(pathToFileURL(path.join(deps, '@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const skill = 'C:/Users/Mandabon/.codex/plugins/cache/openai-primary-runtime/presentations/26.1117.11355/skills/presentations';
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const ROOT = 'C:/Users/Mandabon/Desktop/ENROLLEMENT HYBRID QUEUEING SYSTEM';
const BUILD = path.join(ROOT, '.pitch-build');
const OUT = path.join(ROOT, 'pitch-deck-enrollment');
const DRAFT = path.join(BUILD, 'enrollment-pitch-draft.pptx');
const FINAL = path.join(OUT, 'ENROLLEMENT_HYBRID_QUEUEING_SYSTEM_Pitch_6_Slides_Updated.pptx');
await fs.mkdir(BUILD, { recursive: true });
await fs.mkdir(OUT, { recursive: true });

const W = 1280, H = 720, FONT = 'Open Sans';
const C = {
  ink: '#27332B', dark: '#39483A', sage: '#829786', mid: '#AEBDB5', pale: '#D1DFDA',
  light: '#EAECED', paper: '#F8F9F7', white: '#FFFFFF', muted: '#5E6A63', line: '#CED7D2',
  gold: '#D8AD56', cream: '#F5F0E3', red: '#A75149'
};
const pres = Presentation.create({ slideSize: { width: W, height: H } });

function shape(slide, geometry, x, y, w, h, fill = 'none', stroke = 'none', sw = 0, name = '') {
  return slide.shapes.add({ geometry, name: name || undefined, position: { left: x, top: y, width: w, height: h }, fill, line: { style: 'solid', fill: stroke, width: sw } });
}
function txt(slide, value, x, y, w, h, opts = {}) {
  const s = shape(slide, 'textbox', x, y, w, h, opts.fill ?? 'none', opts.stroke ?? 'none', opts.sw ?? 0, opts.name ?? '');
  s.text = value;
  s.text.style = {
    fontSize: `${opts.size ?? 18}px`, typeface: FONT, color: opts.color ?? C.ink,
    bold: opts.bold ?? false, alignment: opts.align ?? 'left', verticalAlignment: opts.valign ?? 'top',
    wrap: 'square', autoFit: 'shrinkText', insets: 0, lineSpacing: opts.leading ?? 1.08
  };
  return s;
}
function rect(slide, x, y, w, h, fill, stroke = 'none', sw = 0, radius = 14) {
  const s = shape(slide, 'roundRect', x, y, w, h, fill, stroke, sw);
  s.borderRadius = radius;
  return s;
}
function line(slide, x1, y1, x2, y2, color = C.line, sw = 2) {
  return shape(slide, 'line', x1, y1, Math.max(1, x2 - x1), Math.max(1, y2 - y1), 'none', color, sw);
}
function circle(slide, cx, cy, r, fill, stroke = 'none', sw = 0) {
  return shape(slide, 'ellipse', cx - r, cy - r, r * 2, r * 2, fill, stroke, sw);
}
function header(slide, section, title, subtitle = '') {
  txt(slide, section.toUpperCase(), 58, 34, 430, 22, { size: 13, color: C.dark, bold: true });
  txt(slide, title, 58, 72, 1160, 58, { size: 34, color: C.ink, bold: true });
  if (subtitle) txt(slide, subtitle, 58, 136, 1150, 38, { size: 16, color: C.muted });
  line(slide, 58, 676, 1222, 676, C.line, 1);
}
function footer(slide, page) {
  txt(slide, String(page).padStart(2, '0'), 1170, 685, 50, 18, { size: 12, color: C.muted, align: 'right' });
}
function notes(slide, copy) { slide.speakerNotes.text = copy; }

// 1. Problem. Keep the project identity and problem on the opening slide.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  shape(s, 'rect', 0, 0, 18, H, C.dark);
  txt(s, 'GRADE 12 COMPUTER PROGRAMMING  /  CAPSTONE PITCH', 58, 38, 620, 25, { size: 13, color: C.dark, bold: true });
  txt(s, 'ENROLLEMENT HYBRID\nQUEUEING SYSTEM', 58, 82, 650, 124, { size: 42, color: C.ink, bold: true, leading: 1.0 });
  txt(s, '1  The problem', 60, 232, 270, 28, { size: 18, color: C.dark, bold: true });
  txt(s, 'When someone cuts ahead of families who have waited in line, the process feels unfair. Without one visible ticket order, staff may struggle to show who is next and give each student clear directions to the next room.', 60, 271, 610, 108, { size: 19, color: C.muted, leading: 1.15 });
  txt(s, 'The project responds to that coordination need. It does not replace official enrollment records or decisions made by school staff.', 60, 398, 600, 62, { size: 16, color: C.dark, bold: true });
  txt(s, 'Bhen Anthony M. Hinlayagan  ·  Andrei Mei Villanueva\nDecy Mae V. Engcoy  ·  Raizza Bolivar Balingasa', 60, 554, 640, 52, { size: 15, color: C.ink, bold: true });
  txt(s, 'Dona Carmen Denia National High School  /  November 19, 2026', 60, 620, 620, 24, { size: 13, color: C.muted });
  // A simple process picture grounds the problem in the school's actual flow.
  rect(s, 738, 117, 484, 486, C.dark, 'none', 0, 24);
  txt(s, 'PREPARATION, THEN TWO SERVICE STEPS', 772, 150, 400, 24, { size: 14, color: C.pale, bold: true });
  const stages = [
    ['01', 'Prepare', 'Document check, orientation, and Brigada slip'],
    ['02', 'Step 1', 'Teacher meeting'],
    ['03', 'Step 2', 'Track room, then classroom assignment']
  ];
  stages.forEach((item, i) => {
    const y = 214 + i * 112;
    circle(s, 808, y + 16, 20, i === 1 ? C.gold : C.pale);
    txt(s, item[0], 790, y + 8, 36, 18, { size: 12, color: C.dark, bold: true, align: 'center' });
    txt(s, item[1], 850, y, 300, 28, { size: 21, color: C.white, bold: true });
    txt(s, item[2], 850, y + 35, 322, 44, { size: 15, color: C.pale });
    if (i < 2) line(s, 808, y + 39, 808, y + 92, C.sage, 2);
  });
  rect(s, 772, 548, 410, 28, '#506253', 'none', 0, 12);
  txt(s, 'Staff keep control of each enrollment decision.', 786, 552, 382, 20, { size: 13, color: C.white, bold: true, align: 'center' });
  notes(s, 'Section 1, The Problem. Line cutting can make the enrollment process feel unfair to students and parents who waited their turn. A shared ticket order helps staff show who is next and preserve a clear service order. Document checking, orientation, and the Brigada slip are completed during preparation before the main Step 1 teacher meeting. After Step 1, the system directs the student to a mapped track room, where a teacher assigns the classroom. The source materials do not provide measured wait times or error rates, so none are claimed.');
}

// 2. Proposed solution and target users.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  header(s, '2  Proposed solution     /     3  Target users', 'One shared queue connects the kiosk to staff and room displays', 'The kiosk collects the choices needed for a ticket. Staff handle service decisions.');
  const flow = [
    ['STUDENT / PARENT', 'Public kiosk', 'Confirm preparation\nChoose grade and track'],
    ['SHARED DATABASE', 'One ticket order', 'Assign code and\nqueue position'],
    ['ENROLLMENT STAFF', 'Step 1 dashboard', 'Call, recall, serve,\nor skip a ticket'],
    ['TEACHER + DISPLAY', 'Step 2 direction', 'Show track room;\nteacher assigns class']
  ];
  flow.forEach((item, i) => {
    const x = 58 + i * 300;
    const fill = i === 1 ? C.dark : i === 3 ? C.pale : C.white;
    rect(s, x, 212, 268, 216, fill, i === 0 || i === 2 ? C.line : 'none', i === 0 || i === 2 ? 1 : 0, 18);
    txt(s, item[0], x + 20, 234, 228, 21, { size: 12, color: i === 1 ? C.pale : C.sage, bold: true });
    txt(s, item[1], x + 20, 276, 228, 30, { size: 19, color: i === 1 ? C.white : C.ink, bold: true });
    txt(s, item[2], x + 20, 321, 228, 60, { size: 15, color: i === 1 ? C.pale : C.muted });
    if (i < 3) {
      line(s, x + 269, 318, x + 296, 318, C.sage, 2);
      circle(s, x + 296, 318, 4, C.sage);
    }
  });
  txt(s, 'GRADE 11 TRACK CHOICES', 58, 476, 230, 22, { size: 13, color: C.dark, bold: true });
  txt(s, 'Academic: STEM, Business and Entrepreneurship, ASSH  /  TechPro: Programming, Visual Graphic Design, Animation, Bakery', 58, 506, 710, 37, { size: 14, color: C.ink });
  txt(s, 'Grade 12 selects the track followed previously.', 58, 544, 710, 20, { size: 13, color: C.ink, bold: true });
  txt(s, 'Grade 11 STEM guidance: minimum 90 in every Grade 10 subject. If a student does not meet this, talk to the teacher in charge. The app does not verify grades.', 58, 574, 710, 48, { size: 12, color: C.muted });
  rect(s, 816, 474, 406, 155, C.pale, 'none', 0, 18);
  txt(s, 'WHO USES IT', 842, 496, 200, 22, { size: 13, color: C.dark, bold: true });
  txt(s, 'Students and parents use the kiosk. Teachers and enrollment staff manage tickets. Administrators manage session settings. Families follow ticket codes on the public displays.', 842, 531, 348, 78, { size: 15, color: C.ink });
  footer(s, 2);
  notes(s, 'Sections 2 and 3. Students or parents use the public kiosk without student accounts and confirm document checking, orientation, and the Brigada slip before requesting a ticket. Incoming Grade 11 users choose Academic or TechPro and then a listed track. Incoming Grade 12 users select their previous track. The STEM 90-per-subject guidance appears in the kiosk, but the system does not validate report-card grades. Teachers and staff manage the Step 1 teacher queue, administrators manage session controls, and the two public displays announce the teacher call and room direction.');
}

// 3. MVP scope and explicit exclusions.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  header(s, '4  Core features (MVP)', 'The MVP coordinates tickets and the handoff between enrollment steps', 'A shared queue is available when the app points to the configured Supabase database.');
  const features = [
    ['01', 'Guided student kiosk', 'Document, orientation, and Brigada preparation checks, grade-specific track choices, and a ticket code.'],
    ['02', 'Shared ticket order', 'Database-assigned order and unique queue positions across connected kiosks.'],
    ['03', 'Staff-managed Step 1', 'Authorized staff call, start, recall, complete the teacher meeting, or skip a no-show.'],
    ['04', 'Track-based Step 2', 'A room mapping and separate display guide the student. The room teacher assigns the classroom.'],
    ['05', 'Session and displays', 'Admin controls pause, resume, or close requests. Step 1 and Step 2 use separate public screens.']
  ];
  features.forEach((item, i) => {
    const col = i < 3 ? 0 : 1, row = i < 3 ? i : i - 3;
    const x = col === 0 ? 58 : 666, y = 198 + row * 126;
    circle(s, x + 18, y + 18, 17, i === 2 ? C.gold : C.pale);
    txt(s, item[0], x + 3, y + 10, 30, 16, { size: 11, color: C.dark, bold: true, align: 'center' });
    txt(s, item[1], x + 50, y, 500, 28, { size: 18, color: C.ink, bold: true });
    txt(s, item[2], x + 50, y + 36, 500, 59, { size: 15, color: C.muted });
    line(s, x + 50, y + 105, x + 540, y + 105, C.line, 1);
  });
  rect(s, 58, 594, 1164, 48, C.cream, 'none', 0, 12);
  txt(s, 'OUT OF SCOPE FOR THIS BUILD', 78, 607, 258, 19, { size: 12, color: C.dark, bold: true });
  txt(s, 'Offline sync  /  elective-specific room choice  /  staff verification of prerequisite attestations', 354, 604, 800, 26, { size: 14, color: C.ink });
  footer(s, 3);
  notes(s, 'Section 4, Core Features (MVP). Features reflect the corrected enrollment flow. Document checking, orientation, and the Brigada slip belong to preparation before Step 1. The database assigns shared order when multiple devices use the same configured Supabase project; local demo mode is browser-local. The app currently captures a track, not a separate elective. Room labels default to placeholders. Student prerequisite choices are attestations rather than staff verification.');
}

// 4. Technology and why the selected tools fit the workflow.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  header(s, '5  Tech stack & tools', 'A browser client uses database functions for shared queue actions', 'The browser handles the interface. Supabase holds shared state and enforces staff permissions.');
  const rows = [
    ['WEB CLIENT', 'HTML · CSS · JavaScript', 'Kiosk, staff dashboard, admin console, and public screens'],
    ['CLIENT CONNECTION', 'Supabase JS v2', 'Auth, database RPC calls, and staff Realtime refresh'],
    ['SHARED DATA', 'Supabase Auth · PostgreSQL', 'Sessions, ticket order, role records, room mappings, queue events'],
    ['ACCESS CONTROL', 'Row Level Security · role-checked functions', 'Restrict staff actions and limit public snapshots'],
    ['LIVE UPDATES', 'Realtime + 5-second display polling', 'Refresh signed-in staff views and public announcements']
  ];
  rows.forEach((item, i) => {
    const y = 192 + i * 80;
    txt(s, item[0], 62, y + 8, 160, 19, { size: 12, color: C.sage, bold: true });
    txt(s, item[1], 232, y + 2, 418, 30, { size: 17, color: C.ink, bold: true });
    txt(s, item[2], 682, y + 4, 520, 39, { size: 15, color: C.muted });
    line(s, 62, y + 57, 1218, y + 57, C.line, 1);
  });
  rect(s, 62, 608, 1156, 40, C.dark, 'none', 0, 12);
  txt(s, 'DEPENDENCY', 82, 620, 112, 17, { size: 12, color: C.pale, bold: true });
  txt(s, 'Shared multi-device queue requires the schema and Supabase URL + publishable key. Without them, demo tickets stay in this browser.', 205, 616, 985, 23, { size: 14, color: C.white });
  footer(s, 4);
  notes(s, 'Section 5, Tech Stack & Tools. The implementation is a browser app built with HTML, CSS, and JavaScript and uses the Supabase JavaScript client. Supabase Auth and PostgreSQL store staff roles and the queue. Database functions issue tickets and validate staff actions; RLS and role checks limit access. Signed-in staff views use Realtime. Public displays poll a limited snapshot every five seconds. Local demo mode stores data in the current browser and does not synchronize across devices.');
}

// 5. Project timeline and risks, with estimates clearly identified.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  header(s, '6  Project timeline     /     7  Risks & unknowns', 'A staged plan leaves time for shared-database and access checks', 'Timeline follows the pitch template. Dates are estimates because a project calendar was not supplied.');
  const milestones = [
    ['WEEKS 1–2', 'Workflow and scope', 'Confirm roles, kiosk choices, queue stages, and room rules.'],
    ['WEEKS 3–4', 'Queue foundation', 'Apply schema, configure roles, and verify ticket ordering.'],
    ['WEEKS 5–6', 'Workflow integration', 'Connect kiosk, staff actions, session controls, and displays.'],
    ['FINAL WEEK', 'Debug and rehearse', 'Check roles, multiple devices, room routing, and presentation.']
  ];
  line(s, 100, 252, 1168, 252, C.line, 3);
  milestones.forEach((item, i) => {
    const x = 84 + i * 294;
    circle(s, x + 22, 252, 11, i === 2 ? C.gold : C.dark);
    txt(s, item[0], x, 192, 220, 19, { size: 12, color: C.dark, bold: true });
    txt(s, item[1], x, 282, 250, 27, { size: 17, color: C.ink, bold: true });
    txt(s, item[2], x, 320, 250, 53, { size: 14, color: C.muted });
  });
  line(s, 62, 402, 1218, 402, C.line, 1);
  txt(s, 'RISK', 62, 428, 150, 20, { size: 12, color: C.sage, bold: true });
  txt(s, 'RESPONSE', 460, 428, 195, 20, { size: 12, color: C.sage, bold: true });
  const risks = [
    ['Concurrent ticket requests', 'Test simultaneous requests from separate devices against one configured database.'],
    ['Internet or Supabase outage', 'Show a connection state and rehearse recovery; local demo data is not shared.'],
    ['Role or account setup errors', 'Verify staff/admin roles and restricted actions before the demo.'],
    ['Room and prerequisite assumptions', 'Replace placeholder rooms; explain that kiosk checks do not verify documents, orientation, or grades.']
  ];
  risks.forEach((item, i) => {
    const y = 462 + i * 44;
    txt(s, item[0], 62, y, 360, 27, { size: 14, color: C.ink, bold: true });
    txt(s, item[1], 460, y, 720, 34, { size: 14, color: C.muted });
    if (i < 3) line(s, 62, y + 35, 1218, y + 35, C.line, 1);
  });
  footer(s, 5);
  notes(s, 'Sections 6 and 7. The template proposes Week 1–2, Week 3–4, Week 5–6, and Final Week milestones. The activities shown are a reasonable project plan, not confirmed dates. The risks are grounded in the app’s reliance on a configured shared database, role setup, internet access, placeholder room mappings, and user-attested prerequisites.');
}

// 6. Success criteria followed by the requested pitch-delivery checklist.
{
  const s = pres.slides.add(); s.background.fill = C.paper;
  header(s, '8  Success criteria     /     9  Pitch delivery checklist', 'Acceptance checks show whether the workflow works end to end', 'Use test results as evidence. The criteria below are targets, not claims of completed testing.');
  txt(s, 'SUCCESS CRITERIA', 62, 194, 500, 22, { size: 13, color: C.dark, bold: true });
  const criteria = [
    ['01', 'No duplicate queue order', 'Concurrent requests on separate connected devices receive distinct codes and order values.'],
    ['02', 'Correct service order', 'Staff call the earliest eligible ticket; recall and skip preserve a clear ticket history.'],
    ['03', 'Correct Step 1 to Step 2 handoff', 'After the teacher meeting, publish the configured track room. Brigada is complete before ticket issue.'],
    ['04', 'Role and privacy boundaries hold', 'Signed-out users cannot manage tickets; public displays show ticket codes and room directions, not student names.'],
    ['05', 'Room directions match setup', 'Each selected track points to its configured destination, with final classroom assignment left to the room teacher.']
  ];
  criteria.forEach((item, i) => {
    const y = 236 + i * 70;
    circle(s, 76, y + 11, 14, i === 2 ? C.gold : C.pale);
    txt(s, item[0], 64, y + 5, 24, 13, { size: 9, color: C.dark, bold: true, align: 'center' });
    txt(s, item[1], 108, y, 360, 23, { size: 15, color: C.ink, bold: true });
    txt(s, item[2], 470, y, 390, 44, { size: 13, color: C.muted });
    line(s, 62, y + 54, 862, y + 54, C.line, 1);
  });
  rect(s, 900, 188, 318, 438, C.pale, 'none', 0, 20);
  txt(s, 'PITCH CHECKLIST', 928, 216, 250, 23, { size: 13, color: C.dark, bold: true });
  const checklist = [
    'Pitch lasts 5–7 minutes, within six slides',
    'Problem and target users come first',
    'MVP stays separate from future ideas',
    'Name a real risk and a response',
    'Rehearse once with a peer'
  ];
  checklist.forEach((item, i) => {
    const y = 264 + i * 64;
    rect(s, 928, y, 21, 21, C.white, C.sage, 1, 4);
    txt(s, item, 964, y - 2, 220, 45, { size: 14, color: C.ink });
  });
  txt(s, 'Leave unchecked until completed.', 928, 588, 240, 20, { size: 12, color: C.muted });
  footer(s, 6);
  notes(s, 'Sections 8 and 9. Evaluate the queue with concurrent device requests, FIFO call behavior, skip and recall history, Brigada-based routing, room mapping, and role/privacy checks. These are acceptance criteria from the current design; no pass results are claimed. Pitch checklist items are deliberately left unchecked until the team confirms completion.');
}

// Render every slide for visual review, then finalize a separate PPTX.
for (const [i, slide] of pres.slides.items.entries()) {
  const image = await pres.export({ slide, format: 'png', scale: 1 });
  await fs.writeFile(path.join(BUILD, `enrollment-slide-${String(i + 1).padStart(2, '0')}.png`), new Uint8Array(await image.arrayBuffer()));
}
const pptx = await PresentationFile.exportPptx(pres);
await pptx.save(DRAFT);
const result = await finalizePresentation({
  explicitTotalSlideCount: 6,
  workspaceDir: ROOT,
  candidatePath: DRAFT,
  finalPath: FINAL,
  pythonExecutable: 'C:/Users/Mandabon/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
  integrityValidatorPath: path.join(skill, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skill, 'container_tools/inspect_presentation_layout_geometry.py'),
  layoutArgs: ['--expected-slide-size-emu', '12192000,6858000'],
  fontPolicy: { basis: 'design', families: [FONT] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(BUILD, 'validation-enrollment-updated.json')
});
console.log(JSON.stringify(result, null, 2));
console.log(`FINAL ${FINAL}`);
