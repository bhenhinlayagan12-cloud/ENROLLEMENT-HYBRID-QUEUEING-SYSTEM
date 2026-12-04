import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const deps = 'C:/Users/Mandabon/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const { Presentation, PresentationFile } = await import(pathToFileURL(path.join(deps, '@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const skill = 'C:/Users/Mandabon/.codex/plugins/cache/openai-primary-runtime/presentations/26.1117.11355/skills/presentations';
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const ROOT = 'C:/Users/Mandabon/Desktop/ENROLLEMENT HYBRID QUEUEING SYSTEM';
const BUILD = path.join(ROOT, '.pitch-build');
const OUT = path.join(ROOT, 'pitch-deck-corrected');
const DRAFT = path.join(BUILD, 'techpro-pitch-draft.pptx');
const FINAL = path.join(OUT, 'Techpro_Student_Progress_Monitoring_System_Pitch_6_Slides_Corrected.pptx');
await fs.mkdir(BUILD, { recursive: true });
await fs.mkdir(OUT, { recursive: true });

const W=1280, H=720, FONT='Arial';
const C={ink:'#24342B',green:'#3D5849',sage:'#829786',mint:'#DCE8E0',pale:'#EFF4F0',paper:'#FAFBF9',white:'#FFFFFF',muted:'#647269',line:'#CED9D1',gold:'#D6A84C',goldPale:'#F7F0E1',red:'#A45C50'};
const pres=Presentation.create({slideSize:{width:W,height:H}});

function shape(slide,geom,x,y,w,h,fill='none',stroke='none',sw=0,name=''){
  return slide.shapes.add({geometry:geom,name:name||undefined,position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:stroke,width:sw}});
}
function text(slide,txt,x,y,w,h,{size=20,color=C.ink,bold=false,align='left',valign='top',fill='none',stroke='none',sw=0,name=''}={}){
  const s=shape(slide,'textbox',x,y,w,h,fill,stroke,sw,name);
  s.text=txt;
  s.text.style={fontSize:`${size}px`,typeface:FONT,color,bold,alignment:align,verticalAlignment:valign,wrap:'square',autoFit:'shrinkText',insets:0,lineSpacing:1.05};
  return s;
}
function box(slide,x,y,w,h,fill=C.white,stroke=C.line,r=14){
  const s=shape(slide,'roundRect',x,y,w,h,fill,stroke,1);
  s.borderRadius=r;
  return s;
}
function line(slide,x1,y1,x2,y2,color=C.line,width=2){
  return shape(slide,'line',x1,y1,x2-x1||1,y2-y1||1,'none',color,width);
}
function dot(slide,cx,cy,r,fill){shape(slide,'ellipse',cx-r,cy-r,r*2,r*2,fill,'none',0);}
function pill(slide,label,x,y,w,fill=C.mint,color=C.green){
  box(slide,x,y,w,28,fill,'none',14); text(slide,label,x+8,y+4,w-16,19,{size:13,color,bold:true,align:'center'});
}
function top(slide,num,title,sub=''){
  text(slide,`TECHPRO  /  ${num}`,56,35,300,22,{size:13,color:C.green,bold:true});
  text(slide,title,56,70,1168,54,{size:34,color:C.ink,bold:true});
  if(sub) text(slide,sub,56,126,1150,34,{size:17,color:C.muted});
  line(slide,56,674,1224,674,C.line,1);
  text(slide,String(num).padStart(2,'0'),1180,686,44,18,{size:12,color:C.muted,align:'right'});
}
function addNotes(slide,textValue){ slide.speakerNotes.text=textValue; }

// Slide 1: project title and the specific learner progress problem.
{
 const s=pres.slides.add(); s.background.fill=C.paper;
 shape(s,'rect',0,0,20,H,C.green,'none',0);
 pill(s,'CAPSTONE PITCH  •  GRADE 12 COMPUTER PROGRAMMING',64,48,390,C.mint,C.green);
 text(s,'TECHPRO STUDENT\nPROGRESS MONITORING\nSYSTEM',64,113,630,208,{size:42,color:C.ink,bold:true});
 text(s,'A shared record for CSS NC II practical work',68,337,590,36,{size:21,color:C.green,bold:true});
 text(s,'Grade 12 learners need a dependable way to record practical competency work and check their own progress. When completion is kept in personal notes or memory, teachers must assemble class status manually, and learners cannot easily review their activity records.',68,390,570,126,{size:18,color:C.muted});
 text(s,'Zech Danzig Lucian C. Este  ·  Kevin P. Mandabon\nRayven Balingasa  ·  Manasseh Arbuis  ·  Zytkael Sanico',68,559,610,58,{size:14,color:C.ink});
 text(s,'Doña Carmen Denia National High School  ·  Adviser: Apple Dianne M. Catayoc',68,626,640,24,{size:13,color:C.muted});
 // The four competency activities drive the completion progress indicator.
 box(s,744,150,472,390,C.white,C.line,26);
 text(s,'CSS NC II PRACTICAL PROGRESS',778,183,400,25,{size:14,color:C.muted,bold:true});
 const steps=[['01','Core competency activity','Completion status'],['02','Core competency activity','Completion status'],['03','Core competency activity','Completion status'],['04','Core competency activity','Completion status']];
 steps.forEach((a,i)=>{
   const yy=229+i*66; dot(s,805,yy+16,17,i===0?C.gold:C.mint); text(s,a[0],787,yy+7,36,20,{size:12,color:i===0?C.white:C.green,bold:true,align:'center'});
   text(s,a[1],838,yy,330,23,{size:16,color:C.ink,bold:true}); text(s,a[2],838,yy+27,330,20,{size:13,color:C.muted});
   if(i<3) line(s,805,yy+34,805,yy+48,C.line,2);
 });
 box(s,778,510,400,34,C.goldPale,'none',10); text(s,'Progress = completed activities ÷ 4',792,518,372,20,{size:14,color:C.green,bold:true,align:'center'});
 addNotes(s,'Section 1, The Problem. The proposal identifies Grade 12 Computer Programming learners completing Computer Systems Servicing NC II as the primary context. It describes the gap as practical competency completion being tracked in personal notes or memory, leaving teachers to assemble class status manually and learners without an easy view of their records. No measured baseline is claimed.');
}

// Slide 2: proposed solution and target users.
{
 const s=pres.slides.add(); s.background.fill=C.paper; top(s,2,'A mobile-first progress record for four competencies','Sections 2 and 3  |  Activities, scores, and completion stay distinct, with views based on user role.');
 box(s,56,186,700,420,C.white,C.line,20);
 text(s,'LEARNER WORKFLOW',84,210,260,22,{size:14,color:C.green,bold:true});
 const flows=[['01','Open assigned activity','Four CSS NC II competencies'],['02','Complete practical work','Record completion separately'],['03','Take knowledge exam','Five questions, scored on server'],['04','Review progress','Personal results and completion']];
 flows.forEach((a,i)=>{
   const yy=254+i*78; dot(s,111,yy+20,20,i===2?C.gold:C.mint); text(s,a[0],91,yy+9,40,22,{size:13,color:C.green,bold:true,align:'center'});
   text(s,a[1],151,yy,250,24,{size:18,color:C.ink,bold:true}); text(s,a[2],402,yy+2,310,25,{size:15,color:C.muted});
   if(i<3) line(s,111,yy+42,111,yy+62,C.line,2);
 });
 box(s,788,186,436,420,C.mint,'none',20);
 text(s,'TARGET USERS',820,210,250,22,{size:14,color:C.green,bold:true});
 const users=[['CSS NC II learners','See their own activity and exam progress'],['CSS NC II teachers','Manage authorized class records and analytics'],['Administrators','Manage enrollment and teacher accounts'],['Super Admins','Review admin invitations and roles']];
 users.forEach((a,i)=>{
   const yy=253+i*79; text(s,a[0],820,yy,366,26,{size:17,color:C.ink,bold:true}); text(s,a[1],820,yy+31,360,34,{size:14,color:C.green});
   if(i<3) line(s,820,yy+67,1180,yy+67,'#B9CBBE',1);
 });
 text(s,'Account access follows each user’s role and class relationship.',820,575,360,25,{size:13,color:C.muted});
 addNotes(s,'Sections 2 and 3. Techpro is a mobile-first installable web app for four CSS NC II core competencies, with one practical activity for each. Learners view their own activity progress and exam results. Teachers access authorized class rosters, activity records, and analytics. Administrators manage enrollment and teacher accounts. Super Admins review administrator invitations and roles.');
}

// Slide 3: MVP and future scope.
{
 const s=pres.slides.add(); s.background.fill=C.paper; top(s,3,'MVP: record work and review progress','Section 4  |  Keep the launch scope focused on competency activity records and role-based views.');
 const items=[
  ['01','Role-based access','Learner, teacher, and administrator accounts follow class permissions.'],
  ['02','Four competency activities','Record completion separately from score and optional teacher feedback.'],
  ['03','Progress views','Learners see their records; teachers see authorized class status and analytics.'],
  ['04','Five-question exam','Validate complete answers, score on the server, save an attempt.'],
  ['05','Account workflows','Authorized enrollment and teacher account management.'],
  ['06','Governance controls','Super Admin reviews administrator invitations and roles.']
 ];
 const xs=[56,448,840], ys=[188,360];
 items.forEach((a,i)=>{
   const x=xs[i%3], y=ys[Math.floor(i/3)]; box(s,x,y,360,146,C.white,C.line,16);
   pill(s,a[0],x+20,y+18,44,i===3?C.goldPale:C.mint,C.green);
   text(s,a[1],x+20,y+57,320,26,{size:19,color:C.ink,bold:true}); text(s,a[2],x+20,y+89,320,48,{size:15,color:C.muted});
 });
 box(s,56,540,760,82,C.goldPale,'none',16); text(s,'MVP',78,558,90,25,{size:14,color:C.green,bold:true}); text(s,'Completion, progress, and exam records',178,555,610,30,{size:20,color:C.ink,bold:true});
 box(s,842,540,382,82,C.mint,'none',16); text(s,'NOT IN CURRENT BUILD',864,552,338,20,{size:13,color:C.green,bold:true}); text(s,'Offline sync, builder, extras',864,577,338,25,{size:17,color:C.ink,bold:true});
 addNotes(s,'Section 4, Core Features (MVP). Current build includes role-based account workflows, four competency-linked activities, separately tracked completion and scores, student progress and exam views, teacher class records and analytics, and a server-scored five-question examination. Offline entry and sync, a teacher-editable curriculum builder, attendance, and messaging are outside the current build.');
}

// Slide 4: technology stack and reason.
{
 const s=pres.slides.add(); s.background.fill=C.paper; top(s,4,'Hosted services handle identity, records, and scoring','Section 5  |  The browser is a PWA; privileged work stays in server-side functions.');
 const layers=[
  {n:'01',title:'Installable web app',detail:'HTML, CSS, JavaScript, manifest, service worker',why:'Mobile-first browser experience',color:C.mint},
  {n:'02',title:'Supabase Auth + PostgreSQL',detail:'Accounts, classes, activities, results, exam attempts',why:'Hosted identity and data',color:C.pale},
  {n:'03',title:'Row Level Security',detail:'Database policies scope reads and writes by role',why:'Protects class and learner records',color:C.mint},
  {n:'04',title:'Edge Functions',detail:'TypeScript on Deno for privileged workflows and exam scoring',why:'Keep trusted operations server-side',color:C.pale}
 ];
 layers.forEach((a,i)=>{
   const yy=184+i*100; box(s,56,yy,800,78,a.color,'none',14); pill(s,a.n,74,yy+22,44,C.white,C.green);
   text(s,a.title,138,yy+14,380,25,{size:19,color:C.ink,bold:true}); text(s,a.detail,138,yy+45,470,22,{size:14,color:C.muted});
   text(s,a.why,615,yy+27,220,34,{size:14,color:C.green,bold:true});
   if(i<3) line(s,454,yy+79,454,yy+99,C.sage,2);
 });
 box(s,892,184,332,378,C.green,'none',20);
 text(s,'HOSTING + DEPENDENCY',922,214,270,24,{size:14,color:C.mint,bold:true});
 text(s,'Vercel\nProduction PWA',922,258,270,92,{size:30,color:C.white,bold:true});
 line(s,922,372,1190,372,'#829786',1);
 text(s,'Node.js is used for local preview only. Hosted sign-in and record operations require internet access.',922,394,260,91,{size:16,color:C.white});
 text(s,'Offline activity entry and sync are not included.',922,511,260,46,{size:14,color:'#DCE8E0'});
 addNotes(s,'Section 5, Tech Stack & Tools. Browser code uses HTML, CSS, and JavaScript, with a web manifest and service worker for PWA installation. Supabase Auth and PostgreSQL provide hosted identity and storage; Row Level Security scopes access. TypeScript Edge Functions on Deno handle privileged enrollment, administrator governance, and exam scoring. Vercel hosts production. Node.js is only for local preview. Internet access is required for hosted auth and records; offline sync is not implemented.');
}

// Slide 5: timeline and risks.
{
 const s=pres.slides.add(); s.background.fill=C.paper; top(s,5,'Proposed build sequence and project risks','Sections 6 and 7  |  Timeline bands are estimates; dates were not supplied.');
 const ms=[['WEEKS 1–2','Confirm scope','Roles, CSS NC II activity map, requirements'],['WEEKS 3–4','Build foundations','Database, authentication, RLS, enrollment'],['WEEKS 5–6','Complete workflows','Activities, exam, analytics, admin tools'],['FINAL WEEK','Test + present','Functional, access, compatibility checks']];
 line(s,104,254,795,254,C.line,4);
 ms.forEach((a,i)=>{
   const x=78+i*228; dot(s,x+30,254,12,i===2?C.gold:C.green);
   text(s,a[0],x,190,175,22,{size:13,color:C.green,bold:true}); text(s,a[1],x,286,182,29,{size:18,color:C.ink,bold:true}); text(s,a[2],x,325,180,64,{size:14,color:C.muted});
 });
 box(s,56,438,1168,190,C.white,C.line,18);
 text(s,'RISKS AND RESPONSE',82,460,330,24,{size:14,color:C.green,bold:true});
 const risks=[
  ['Access-control error','Test student, teacher, admin, and Super Admin accounts; verify RLS denies unauthorized access.'],
  ['Internet or service outage','State hosted-service dependency and include connectivity recovery in demo checks.'],
  ['Misconfigured accounts or functions','Verify invitations, email configuration, and server secrets before presenting.'],
  ['Testing is incomplete','Record functional, authorization, and compatibility findings; do not report unrun tests as passed.']
 ];
 risks.forEach((a,i)=>{
   const col=i%2,row=Math.floor(i/2),x=82+col*560,y=498+row*57;
   text(s,a[0],x,y,230,21,{size:15,color:C.ink,bold:true}); text(s,a[1],x+235,y,300,42,{size:13,color:C.muted});
 });
 addNotes(s,'Sections 6 and 7. This four-stage timeline is the proposed sequence from the pitch proposal; actual implementation dates were not supplied. Risks and mitigations reflect the hosted services, role-scoped data, account setup, and testing limitations described in the proposal.');
}

// Slide 6: proposed success criteria and delivery checklist.
{
 const s=pres.slides.add(); s.background.fill=C.paper; top(s,6,'Measure completion, access, and exam handling','Sections 8 and 9  |  These are acceptance criteria; no test outcomes are claimed.');
 box(s,56,182,696,444,C.white,C.line,18);
 text(s,'SUCCESS CRITERIA',82,208,490,24,{size:14,color:C.green,bold:true});
 const goals=[
  ['÷ 4','Student progress = completed activities divided by four.'],
  ['Class','Completed activity records divided by assigned activities.'],
  ['Roles','Students see permitted records; teachers manage only authorized classes.'],
  ['Exam','Complete submission is validated, scored server-side, and saved.']
 ];
 goals.forEach((a,i)=>{
   const yy=257+i*83; text(s,a[0],84,yy,112,44,{size:28,color:i===0?C.green:C.sage,bold:true}); text(s,a[1],207,yy+5,490,45,{size:17,color:C.ink,bold:true});
   if(i<3) line(s,84,yy+62,710,yy+62,C.line,1);
 });
 text(s,'Functional, compatibility, and user-acceptance findings are pending testing.',84,585,620,22,{size:12,color:C.muted});
 box(s,784,182,440,444,C.mint,'none',18);
 text(s,'PITCH DELIVERY CHECKLIST',812,208,380,24,{size:14,color:C.green,bold:true});
 const checklist=[
  'Pitch lasts 5–7 minutes',
  'Problem and target users come first',
  'Separate MVP from nice-to-have',
  'State a risk and mitigation',
  'Rehearse once with a peer'
 ];
 checklist.forEach((v,i)=>{
   const yy=262+i*59; box(s,812,yy,24,24,C.white,C.sage,5); text(s,v,852,yy-1,330,38,{size:17,color:C.ink});
 });
 text(s,'Section 9 checklist remains open until each item is done.',812,566,360,32,{size:13,color:C.muted});
 addNotes(s,'Sections 8 and 9. Progress calculations, class summaries, role scoping, and exam validation are the proposal’s success criteria. Functional, compatibility, and user-acceptance findings are not reported because testing is not yet claimed as complete. The five delivery reminders remain unchecked.');
}

// Export editable slide previews and draft.
for (const [i,slide] of pres.slides.items.entries()) {
 const blob=await pres.export({slide,format:'png',scale:1});
 await fs.writeFile(path.join(BUILD,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
}
const pptx=await PresentationFile.exportPptx(pres);
await pptx.save(DRAFT);

const expected='12192000,6858000';
const result=await finalizePresentation({
 explicitTotalSlideCount:6,
 workspaceDir:ROOT,
 candidatePath:DRAFT,
 finalPath:FINAL,
 pythonExecutable:'C:/Users/Mandabon/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu',expected],
 fontPolicy:{basis:'design',families:[FONT]},
 verifyArtifactToolImport:true,
 receiptPath:path.join(BUILD,'validation-techpro.json'),
});
console.log(JSON.stringify(result,null,2));
console.log(`FINAL ${FINAL}`);
