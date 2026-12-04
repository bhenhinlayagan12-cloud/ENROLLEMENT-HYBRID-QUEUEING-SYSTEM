# Enrollment Hybrid Queueing System Notes

## 6-slide pitch speaker notes

Use the cue to remember each slide's main point. The deck sets a 5-7 minute target; add a brief example when you need more time.

### Slide 1 - The problem

**Cue:** Busy enrollment, clear order, staff decisions

During enrollment, families visit several service points. Without one visible queue, they may be unsure who is next or where to go. Our project makes ticket order and next steps easier to follow, while school staff keep control of enrollment decisions.

### Slide 2 - Solution and users

**Cue:** Kiosk, shared queue, two service steps

Students or parents use the kiosk to confirm preparation and choose the grade and track information needed for a ticket. Grade 11 students choose a pathway and track; Grade 12 students choose their previous track. Staff manage the teacher meeting and record the Brigada slip, then the system shows the track room. The room teacher assigns the classroom.

### Slide 3 - Core features

**Cue:** Ticket, staff actions, room direction

The MVP includes a guided kiosk, one shared ticket order, staff controls, separate public displays, and session controls. The kiosk records attestations; it does not verify documents, orientation, or grades. The app does not check the Grade 11 STEM minimum of 90 in every Grade 10 subject; students consult the teacher in charge. The listed rooms are placeholders.

### Slide 4 - Technology

**Cue:** Browser, Supabase, configuration

The kiosk, staff tools, and displays run in a browser. When configured, Supabase provides the shared database, staff sign-in, and role checks. Staff screens use live updates, while public displays refresh every five seconds. Without the database schema and project keys, tickets stay local to one browser.

### Slide 5 - Timeline and risks

**Cue:** Build in stages, test the weak points

The plan moves from confirming the workflow to setting up the queue, connecting the screens, and then testing and rehearsing. The dates are estimates. Key risks are simultaneous ticket requests, internet or database outages, account setup, and placeholder room labels. Test across devices and verify the roles and room mappings.

### Slide 6 - Success criteria

**Cue:** Targets, not results

The criteria are targets, not completed test results. We need to check that connected devices get unique queue positions, staff serve tickets in order, Step 1 hands off correctly, room directions match the setup, and public screens protect student identity. We can report results after those checks are completed.

## Manuscript notes

- The manuscript covers Chapters 1-3: the problem, related work, system design, and a testing plan. It does not report completed evaluation results.
- The system coordinates a two-step process: a kiosk issues a ticket, staff manage the teacher meeting and Brigada slip, then the app directs the student to a track room. The room teacher assigns the classroom.
- A configured Supabase database shares queue order across devices. Staff actions use sign-in and role checks; public displays show ticket codes and directions rather than student names.
- The kiosk's document and orientation checks are user attestations. The app does not verify grades or documents, decide admission, or replace official records. The STEM rule remains staff guidance.
- Room labels are placeholders. A shared queue requires database setup and an internet connection; local demo tickets are not shared between devices.
- The proposed tests cover queue order, staff actions, room routing, privacy, roles, and usability. The manuscript gives expected results, not evidence that those tests have passed.
