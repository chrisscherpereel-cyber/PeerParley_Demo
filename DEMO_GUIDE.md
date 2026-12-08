# PeerParley Demo — Presenter's Guide

**PeerParley Demo** is a separate Streamlit app, built from PeerParley_AI v2.23.1, that exists only for demonstrations. It has its own repository, its own settings and its own storage, and it comes pre-loaded with a fictional class.

## How it stays separate from your real PeerParley

| | Your real PeerParley | PeerParley Demo |
|---|---|---|
| Code | `PeerParley_AI` repo / folder | `PeerParley_Demo` repo / folder |
| Settings | its own `secrets.toml` | its own `secrets.toml`, with **its own password and encryption key** |
| Storage | whatever you configured (local, Microsoft 365, Dropbox, pCloud) | **always** the demo app's own local folder, `vault_cache/PeerParleyDemo`. Storage settings in its secrets are **ignored**. |
| Email | Microsoft 365 / SMTP | **switched off in the app**. Email settings in its secrets are ignored. The file-producing options (.eml, CSV, scripts) still work. |
| Web address | e.g. `peerparley.streamlit.app` | e.g. `peerparley-demo.streamlit.app`, or `localhost:8502` |

The two apps have different encryption keys and different storage, so neither can read the other's data. Even if your real `secrets.toml` were pasted into the demo, the demo would still use only its own local folder and still couldn't send mail. That was tested.

## The demo class

The demo loads **DEMO 301** (*Operations Management (Demo)*, Section 01) **automatically** the first time anyone signs in. It also reloads automatically after a Streamlit Cloud restart, and on demand with **🔄 Reset demo data** in the sidebar.

| | DEMO 301 · Eval 1 — *Midterm* | DEMO 301 · Eval 2 — *Final* |
|---|---|---|
| Window | **Closed** (opened 3 weeks before loading) | **Open** for 30 days after loading |
| Responses | 15 of 16. **Emerson Templeton** never submitted. | 15 of 16. **Morgan Demoski's** form is left empty for you to fill in **live**. |
| Grading rules | Defaults (no bonuses) | Its own rules: **bonuses up to +10%** |

**Eval 1 teams:**

| Team | Story | What it demonstrates |
|---|---|---|
| **Aspen** | A lead (Jordan), two solid contributors (Casey and Riley), and a free rider (Morgan) who rated themself 7/7 | A −20% deduction, letter grades, *Self-view far above peers*, feedback points (Morgan earns 7 of 10) |
| **Birch** | Splits the money almost evenly; Emerson never submits | No adjustments, which shows the engine doesn't invent differences. Also a non-responder with 0 feedback points. |
| **Cedar** | Kendall, a harsh grader, gives Harper $10 while the others give $36 and $38, and calls Harper "useless" | *Raters disagreed* and *One rater decides it*, the leniency correction, the confidential report, the AI language screen |
| **Douglas** | Quinn stands out; Tatum was absent from week 3 and explains why only in a confidential note | A deduction that hits the 50% cap, the *At the cap* flag, an instructor override |

**What changed in Eval 2:**
- Morgan improved, from −20% to −5%.
- Emerson submitted.
- Kendall and Harper resolved their conflict, and Harper moved from −10% to +5%.
- Tatum came back for the last four weeks, from −50% to −35%.

All 16 people are fictional. Every address is on `example.edu`, a domain that cannot receive mail.

The `demo/` folder in the repo holds the contact list and a raw response export for showing the upload steps. It also has `expected_output/`, the PDFs Eval 1 produces at default settings.

---

## Part A — Set up PeerParley Demo (one time)

### Option 1: on your own computer (simplest for presenting)
```bash
git clone https://github.com/chrisscherpereel-cyber/PeerParley_Demo
cd PeerParley_Demo
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py --server.port 8502
```
- Port **8502** lets the demo run alongside your real PeerParley, which uses 8501 by default. Student links then begin `http://localhost:8502`.
- On the first-run page, choose a **demo password that differs from your real one**. Let it create the demo's own encryption key and write `.streamlit/secrets.toml` inside the `PeerParley_Demo` folder.
- Restart with the same command and sign in as **admin**. The banner confirms the class has loaded.

### Option 2: Streamlit Community Cloud (a public link)
1. Go to share.streamlit.io → **Create app** → **Deploy a public app from GitHub**.
   - Repository: `chrisscherpereel-cyber/PeerParley_Demo`
   - Branch: `main`
   - Main file: `app.py`
   - App URL: for example `peerparley-demo`
2. Open the new app. The first-run page creates a password hash and an encryption key and shows the text to paste. Paste it into the app's **⋮ → Settings → Secrets**.
   - **Don't** copy your real app's secrets.
   - If you set `public_url`, set it to the **demo's** address.
3. Sign in as **admin**. The class loads automatically.

**Free Streamlit Cloud apps restart after inactivity, and a restart wipes the demo's local storage.** That's harmless here: the next sign-in reloads the class from scratch. It also removes any instructor accounts you added during a demo.

### Optional: the AI feedback writer
Run `python3 -m pip install -r requirements-optional.txt`, or add the package to `requirements.txt` on Cloud. Then add a provider key to the demo's secrets, or paste one into the sidebar during the demo. **On this computer** keeps the comments on your machine.

### Before every demo
In the sidebar, click **🔄 Reset demo data** → **Reset**. Both evaluations go back to their starting state, discarding anything changed or submitted in an earlier session.

**Two browser windows make the demo smooth:**
- a normal one, signed in as the instructor;
- a **private/incognito** one for student links. It has no sign-in, which proves students need none.

---

## Part B — The full tour (35–45 minutes)

The tour starts with the student, because that's what audiences most want to see. Then it works through the tabs in order. Section times are approximate.

### 1. Sidebar and "Start here" (2 min)
- Point out the **🧪 PeerParley Demo** banner and the sidebar panel with **🔄 Reset demo data**.
- Show the sidebar: the signed-in user, the **Survey** picker, and, as admin, **👥 Manage instructors**.
- Pick **DEMO 301 · Eval 2 — admin**.
- Open the **Start here** panel at the top of the page. It's a checklist ticked off from what is actually true for this survey, and each unfinished step names the button that completes it.

### 2. The student experience (8 min) — Eval 2 selected
1. On **① Set up survey**, scroll to **Send personal links**. **This app's web address** should already show your address, for example `http://localhost:8502` or your demo's Streamlit address.
2. For **How do you want to send?**, choose **Download links CSV**, and download it. Or open **Preview 16 links**.
3. Copy **Morgan Demoski's** link into the **incognito** window. Point out:
   - no password is needed;
   - the header shows Morgan's name, class, section, team, and *Evaluation 2*;
   - *"Open now — closes …"*;
   - the form lists only Morgan's own teammates.
4. Fill in the form from **Appendix A** (Morgan's Evaluation 2 answers). As you go, show the checks that happen live:
   - the ranking warns until every category is used;
   - the $100 counter shows the running total;
   - **Submit evaluation** stays disabled until everything is complete.

   Then click **Submit evaluation**. You get *"Thank you — your evaluation has been recorded."*
5. **Revisions:** open **Jordan Testwell's** link. Jordan's earlier answers are already filled in, because students can revise until the survey closes.
6. **A closed round:** switch the sidebar to **Eval 1** and download its links CSV. Open any student's link: *"This peer evaluation is now closed. Thank you."* Switch back to **Eval 2**.

### 3. ② Collect responses (4 min) — Eval 2
- Before Morgan's submission the counters read **Responded 15 / 16, Outstanding 1**. Afterwards, click **↻ Check for new responses** and they read **16 / 16**.
  - Tip: to show the non-responder tools, look at this tab *before* step 2.4. Or switch to **Eval 1**, where Emerson is still outstanding.
- Show the per-team table, **Per-student status**, **⬇ non-responders.csv**, and **Send a reminder to non-responders**. Choose a method that only creates files, such as links CSV or .eml.
- **⬇ Load responses into grading**, or **🔄 Reload responses** once loaded, brings new submissions into grading. Opening an evaluation loads them automatically.

### 4. ① Set up survey — how a survey is built (6 min) — Eval 2
- **⬇️ Download contact list template.** It's the only input an instructor needs. *Don't upload a list into DEMO 301*: the class is already saved. To show the upload itself, see **Showing the upload steps** below.
- **Questions — turn each on or off**, **Wording**, and **What students see in their feedback report.** Change things to show them, but **don't press Save**. To undo, switch to Eval 1 and back.
- **Schedule — open / close dates** and **Accept submissions (master switch).** Explain that turning the switch off closes the survey immediately.
- **👥 Teams — add, move or remove a student.** Open it and show **Move**, **Remove**, **Rename**, **Dissolve**, and **Add a student, or add a team**. Try **Move** on someone: PeerParley says which answers already collected would be discarded and asks before doing anything. **Click Cancel** to keep the demo data intact.
- **Starting a new round from an earlier one:** in the sidebar choose **➕ New survey…**, type `DEMO 301` and Evaluation `3`. Tab ① offers **🔁 Start DEMO 301 · Evaluation 3 from an earlier round**. Explain what it copies (teams, questions, rules) and what it doesn't (dates, responses). Don't click it unless you want a third round, then switch back to Eval 1.

### 5. ③ Grading rules (5 min) — switch to Eval 1
- Open **📖 How grading works (plain English)**.
- **Each evaluation keeps its own rules.** Eval 1 uses the defaults. Switch to Eval 2 and the **Maximum INCREASE** slider shows **10%**. Switch back.
- On Eval 1, change rules live and watch tab ④. Grade Δ in %:

| Setting on tab ③ (Eval 1) | Casey | Jordan | Morgan | Riley | Avery | Emerson | Finley | Harper | Kendall | Logan | Quinn | Reese | Sawyer | Tatum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Defaults | 0 | 0 | −20 | 0 | 0 | 0 | 0 | −10 | −10 | −5 | 0 | 0 | 0 | −50 |
| **Maximum INCREASE** → 10% | +5 | +10 | −20 | +5 | 0 | 0 | +10 | −10 | −10 | −5 | +10 | +10 | +10 | −50 |
| …then **method** → *Average of the four rating statements* | +10 | +10 | −30 | +5 | +5 | −5 | +10 | **0** | −10 | 0 | +10 | +10 | +10 | −50 |
| Defaults + **Advanced options → Correct for easy and harsh graders** | 0 | 0 | −20 | 0 | 0 | 0 | 0 | **0** | **−30** | 0 | 0 | 0 | 0 | −50 |

Blake and Dana stay at 0 in every row, so they're left out.

- **Cedar is the teaching moment.** Both the rating-based method and the leniency correction remove Kendall's effect on Harper, taking Harper from −10 to 0. The leniency correction also moves Kendall to −30, because all three teammates consistently put Kendall last. The point: every method is a judgment call, so PeerParley shows its flags and keeps the instructor in charge.
- When finished, click **↩ Restore defaults**.

### 6. ④ Results & reports (8 min) — Eval 1
The table should show:

| Team | Name | Pay | Resp Pts | Score | Grade Δ | Perf | Review flags |
|---|---|---|---|---|---|---|---|
| Aspen | Casey Samplefield | 108% | 10 | 100 | +0% | Adequate | |
| Aspen | Jordan Testwell | 116% | 10 | 100 | +0% | High | Raters disagreed |
| Aspen | Morgan Demoski | 72% | 7 | 80 | **−20%** | Low | One rater decides it; Large deduction; Self-view far above peers |
| Aspen | Riley Placeholder | 104% | 10 | 100 | +0% | Adequate | |
| Birch | Avery Mockford | 102% | 10 | 100 | +0% | High | |
| Birch | Blake Specimen | 100% | 10 | 100 | +0% | Adequate | |
| Birch | Dana Prototype | 100% | 10 | 100 | +0% | Adequate | |
| Birch | Emerson Templeton | 98% | **0** | 100 | +0% | Low | |
| Cedar | Finley Draftworth | 131% | 10 | 100 | +0% | High | Raters disagreed |
| Cedar | Harper Simulus | 84% | 10 | 90 | **−10%** | Adequate | Raters disagreed; One rater decides it |
| Cedar | Kendall Fauxman | 89% | 10 | 90 | −10% | Low | One rater decides it; Self-view far above peers |
| Cedar | Logan Exampleton | 96% | 10 | 95 | −5% | Adequate | One rater decides it; Borderline rounding |
| Douglas | Quinn Dummington | 136% | 10 | 100 | +0% | High | Raters disagreed |
| Douglas | Reese Trialby | 125% | 10 | 100 | +0% | Adequate | Raters disagreed |
| Douglas | Sawyer Pretendo | 124% | 10 | 100 | +0% | Adequate | Raters disagreed |
| Douglas | Tatum Benchmark | 15% | 10 | 50 | **−50%** | Low | At the cap; Large deduction; Self-view far above peers |

**What to show on this tab:**
- **What does each column mean?** and **⚑ Adjustments to review (10)**. Flags never change a grade; they point at what to read.
- **How each adjustment was reached**, using Morgan's line:
  - Morgan received $26, $23 and $23.
  - The team average is $33.33, so the peer factor is 0.72.
  - The multiplier is 1 + 0.75 × (0.72 − 1) = 0.79, which is −21%, rounded to −20%.
- **Confidential feedback.** Open it under the instructor reports preview. Kendall's note explains the conflict with Harper, and the other two Cedar members confirm Harper's work. Tatum's note gives a reason for the absence.
- **One student's report → Tatum Benchmark.** Preview the PDF Tatum would receive. Then enter an **adjustment override** of, say, −35. It's marked *Overridden* everywhere and isn't held to the caps. Clear it afterwards.
- **Build all PDFs (zip)** → **⬇ Download PDF bundle (zip)**. You get the section summary, the confidential report, each team's contribution report and the student reports. They should match `expected_output/`.
- **⬇ Results CSV.**
- **AI feedback writer** (optional):
  1. In the sidebar, under **🤖 AI feedback writer**, switch on **Draft summaries with AI**.
  2. On tab ④, click **Draft all 16**.
  3. **Harper Simulus**: the language screen flags Kendall's "useless", and Harper's draft is kept out of **✅ Approve … without reading them**. A person has to read it.
  4. **Morgan Demoski**: show the citations and the grounding check. Approve the draft, rebuild the PDFs, and point out that the narrative sits *above* the raw comments.
  5. Click **⬇ Audit trail (JSON)**.

### 7. ⑤ Send feedback (3 min) — Eval 1
- Show the method list. The safe choices for a public demo are **Download recipients CSV**, **Download .eml files**, and **Download auto-send scripts**. The scripts only create drafts while *"Prepare them for me to look over first — don't send yet"* is ticked, which it is by default.
- Point out that every send button names who it goes to and how many. If you choose *Microsoft 365 — send now* or *SMTP — send now*, the demo explains that sending is switched off in this app.

### 8. 📈 Compare (3 min)
Click **Build the comparison**. Each round is graded by its own rules:

| Team | Student | Eval 1 Δ | Eval 2 Δ | Eval 1 → 2 perf |
|---|---|---|---|---|
| Aspen | Casey Samplefield | 0 | 0 | Adequate → Adequate |
| Aspen | Jordan Testwell | 0 | +5 | High → High |
| Aspen | **Morgan Demoski** | **−20** | **−5** | Low → Low |
| Aspen | Riley Placeholder | 0 | 0 | Adequate → Adequate |
| Birch | Avery, Blake, Dana, Emerson | 0 | 0 | unchanged |
| Cedar | Finley Draftworth | 0 | +5 | High → High |
| Cedar | **Harper Simulus** | **−10** | **+5** | Adequate → **High** |
| Cedar | Kendall Fauxman | −10 | −10 | Low → Low |
| Cedar | Logan Exampleton | −5 | −5 | Adequate → Low |
| Douglas | Quinn Dummington | 0 | +10 | High → High |
| Douglas | Reese Trialby | 0 | +10 | Adequate → Adequate |
| Douglas | Sawyer Pretendo | 0 | +10 | Adequate → Adequate |
| Douglas | **Tatum Benchmark** | **−50** | **−35** | Low → Low |

Pick a team under **Chart a team's individual score across rounds** (Aspen or Douglas works best), and download **comparison.csv** or the comparison PDF.

### 9. 🔒 Vault (2 min)
- Type a **Bundle name**, then **🔒 Encrypt & save to vault**.
- Pick the bundle and **🔓 Load & decrypt**. The whole graded evaluation comes back in one encrypted file.
- Then **Delete permanently** the bundle you just made.

### 10. Administration (2 min)
- Sidebar → **👥 Manage instructors**. Add a demo instructor account; PeerParley shows a temporary password.
- Sign out, then sign in as that instructor. Their **Survey** list is empty, because instructors see only their own sections and admins see everything.
- Sign back in as admin and remove the demo account.

### After the demo
In the sidebar, click **🔄 Reset demo data** → **Reset**.

---

## Showing the upload steps (optional, about 4 minutes)
Use a **separate course name** so DEMO 301 stays untouched. Set the name before uploading anything.

1. In the sidebar, choose **➕ New survey…**, type `DEMO 302` as the course, and keep Evaluation `1`.
2. On ①, upload `demo/PeerParley_Demo_ContactList.xlsx` from the repo. You should see **"4 team(s), 16 student(s)"**. Click **💾 Save — and make the student links live**.
3. Optional: expand **"Already have responses? Upload a Qualtrics / raw export"** and upload `demo/PeerParley_Demo_Responses_QualtricsFormat.csv`. The counters should read **45 rows, 15 respondents, 4 teams**.
   - Tab ④ then shows the Eval 1 results.
   - It also shows one extra warning, *"Emerson Templeton … not in your contact list."* The import builds its student list from the people who responded, and Emerson didn't respond.
4. Afterwards, pick **DEMO 302 · Eval 1** and choose **🗑 Delete this survey…**. Or just reset the demo: the reset touches only DEMO 301, so delete DEMO 302 by hand.

---

## Appendix A — Morgan Demoski's Evaluation 2 form (fill in live)

The form lists Morgan's team in this order: Casey Samplefield, Morgan Demoski (yourself), Jordan Testwell, Riley Placeholder.

Ratings use 7 = Strongly agree, 6 = Agree, 5 = Somewhat agree, 4 = Neither, 3 = Somewhat disagree, 2 = Disagree, 1 = Strongly disagree. The four statements are team player, did their share, quality of work, and team performed well because of them. Ranks are High, Adequate and Low; the $100 goes to teammates only.

**The two questions about yourself are optional.** Morgan's form leaves them blank.

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Casey Samplefield | 6 | 6 | 7 | 6 | Adequate | $34 |
| Jordan Testwell | 7 | 7 | 6 | 7 | High | $36 |
| Morgan Demoski (self) | 5 | 5 | 5 | 5 | Low | — |
| Riley Placeholder | 6 | 6 | 6 | 5 | Adequate | $30 |

**About Casey Samplefield**
- *How to increase their contribution:* Casey could walk the team through the forecast model earlier in the project. A short demo at a meeting would let others update it.
- *Most significant contribution:* Casey built the demand forecast and the charts, and checked my cost calculations line by line. Her data work was the foundation of our recommendations.

**About Jordan Testwell**
- *How to increase their contribution:* Jordan could delegate more of the final formatting work so it does not all land on one person. Assigning a reviewer for each section would help.
- *Most significant contribution:* Jordan organized every meeting, built the capacity model, and assembled the final report and slide deck. Jordan also helped me plan the cost section after the midterm.

**About Riley Placeholder**
- *How to increase their contribution:* Riley could share ideas more often in meetings, because they were usually good ones. Leading one discussion would help the team hear them.
- *Most significant contribution:* Riley wrote the process improvement section and edited the whole report so it read clearly. Riley's warehouse interview gave us our strongest evidence.

**Your own contribution:** After the midterm I took over the cost section, rebuilt the cost calculations, prepared the supplier cost table, and attended every meeting.

**Confidential note to the instructor:** The midterm feedback was fair. I worked to improve in the second half of the project.

---

## Appendix B — Evaluation 1 answer key (only if you want to enter the midterm by hand)

The seeder already loads these answers. You need them only to rebuild Evaluation 1 through the student forms, for example on a shared deployment. Leave Emerson Templeton blank.

### Team Aspen

#### Casey Samplefield's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Casey Samplefield (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Jordan Testwell | 7 | 7 | 7 | 7 | High | $42 |
| Morgan Demoski | 4 | 2 | 3 | 3 | Low | $23 |
| Riley Placeholder | 6 | 6 | 7 | 5 | Adequate | $35 |

**About Jordan Testwell**
- *How to increase their contribution:* Jordan sometimes takes on too many tasks personally instead of delegating them. Assigning clearer owners for each deliverable would spread the workload and reduce last-minute pressure.
- *Most significant contribution:* Jordan organized the entire project, set up our task tracker, and built the capacity model that tied our analysis together. Jordan also led the practice presentation and gave each of us specific notes.

**About Morgan Demoski**
- *How to increase their contribution:* Morgan needs to meet the deadlines the team agrees on; the cost section arrived late and had calculation errors we had to fix. Reviewing work before submitting it and attending planning meetings would help a lot.
- *Most significant contribution:* Morgan researched lean inventory practices and found two good sources we cited in the introduction. The slide template Morgan designed gave our deck a consistent look.

**About Riley Placeholder**
- *How to increase their contribution:* Riley could check in with the group more often between meetings. Posting short progress updates in our team chat would help us coordinate the sections he is responsible for.
- *Most significant contribution:* Riley conducted the warehouse interview and turned the notes into a clear current-state process map. His editing made our report much more readable and professional.

**Your own contribution:** I collected and cleaned the order history data, built the demand forecast spreadsheet, and produced most of the charts in the report. I also rebuilt the cost calculations when we found errors.

**Confidential note to the instructor:** Jordan carried a lot of the coordination load. I would like Morgan to be more engaged on the next project.

#### Jordan Testwell's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Casey Samplefield | 7 | 6 | 6 | 6 | High | $38 |
| Jordan Testwell (self) | 6 | 7 | 6 | 6 | High | — |
| Morgan Demoski | 4 | 3 | 3 | 3 | Low | $26 |
| Riley Placeholder | 6 | 6 | 6 | 5 | Adequate | $36 |

**About Casey Samplefield**
- *How to increase their contribution:* Casey could share her analysis earlier in the week so the rest of us have time to review it. A short walkthrough of the model at our Tuesday meeting would help everyone use it.
- *Most significant contribution:* Casey built the demand forecasting spreadsheet and cleaned three years of order data before anyone else had started. Her charts became the backbone of our final report and presentation.

**About Morgan Demoski**
- *How to increase their contribution:* Morgan missed two of our four planning meetings and submitted the cost section a day after our internal deadline. Attending every meeting and telling the team early when a task is slipping would make a big difference.
- *Most significant contribution:* Morgan found two useful industry sources on lean inventory and drafted the first version of the introduction. The slide template Morgan created was clean and easy to use.

**About Riley Placeholder**
- *How to increase their contribution:* Riley should speak up more during meetings, because his ideas were often better than the ones we went with. Volunteering to lead one section of the presentation would be a good next step.
- *Most significant contribution:* Riley wrote the process improvement section and edited the whole report so it read in one voice. His interview notes from the warehouse manager gave us our best evidence.

**Your own contribution:** I set up our weekly meeting schedule and shared task tracker, built the capacity model, and assembled the final report and slide deck. I also coordinated our practice run before the presentation.

**Confidential note to the instructor:** The team worked well overall. Morgan's late cost section forced Casey and me to rework the budget the night before the deadline.

#### Morgan Demoski's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Casey Samplefield | 6 | 6 | 6 | 6 | Adequate | $33 |
| Jordan Testwell | 6 | 6 | 6 | 6 | Adequate | $34 |
| Morgan Demoski (self) | 7 | 7 | 7 | 7 | High | — |
| Riley Placeholder | 5 | 5 | 5 | 5 | Low | $33 |

**About Casey Samplefield**
- *How to increase their contribution:* Keep it up.
- *Most significant contribution:* Did the data.

**About Jordan Testwell**
- *How to increase their contribution:* Nothing really.
- *Most significant contribution:* Good leader.

**About Riley Placeholder**
- *How to increase their contribution:* Talk more.
- *Most significant contribution:* Wrote stuff.

**Your own contribution:** I did the research, made the slide template, and wrote the cost section.

**Confidential note to the instructor:** (leave blank)

#### Riley Placeholder's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Casey Samplefield | 6 | 6 | 6 | 6 | Adequate | $37 |
| Jordan Testwell | 7 | 7 | 6 | 7 | High | $40 |
| Morgan Demoski | 3 | 3 | 4 | 3 | Low | $23 |
| Riley Placeholder (self) | 5 | 6 | 6 | 5 | Adequate | — |

**About Casey Samplefield**
- *How to increase their contribution:* Casey could explain her spreadsheet logic in a short written note so others can update it. Documenting the formulas would make the model easier for the team to maintain.
- *Most significant contribution:* Casey turned a messy order data file into a reliable demand forecast and created clear charts for the report. Her analysis gave our recommendations real numerical support.

**About Jordan Testwell**
- *How to increase their contribution:* Jordan could give the rest of us more time to review drafts before they are submitted. Sharing the assembled report a day earlier would let us catch small errors.
- *Most significant contribution:* Jordan kept us on schedule with a weekly plan and built the capacity model we presented. Jordan also assembled the final report and made sure every section was formatted consistently.

**About Morgan Demoski**
- *How to increase their contribution:* Morgan should attend every team meeting and deliver assigned sections by the agreed deadline. Letting the team know early about schedule conflicts would allow us to plan around them.
- *Most significant contribution:* Morgan designed our slide template and drafted part of the introduction using two solid research sources. When Morgan did attend, the comments on our process map were helpful.

**Your own contribution:** I interviewed the warehouse manager, wrote the process improvement section, drew the current-state process map, and edited the full report for clarity and consistency.

**Confidential note to the instructor:** Morgan missed two meetings without telling us in advance. Otherwise the team communicated well.

### Team Birch

#### Avery Mockford's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Avery Mockford (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Blake Specimen | 6 | 6 | 6 | 6 | High | $34 |
| Dana Prototype | 6 | 6 | 6 | 6 | Adequate | $33 |
| Emerson Templeton | 6 | 6 | 5 | 6 | Low | $33 |

**About Blake Specimen**
- *How to increase their contribution:* Blake could share survey results in smaller pieces as they come in rather than all at once. That would let the rest of us start writing our sections sooner.
- *Most significant contribution:* Blake designed our customer survey and analyzed the 120 responses, which gave the recommendations their evidence. Blake also kept clear meeting notes that everyone relied on.

**About Dana Prototype**
- *How to increase their contribution:* Dana could volunteer for the presentation itself next time, because she understands the process better than any of us. Practicing one slide with the team would build confidence.
- *Most significant contribution:* Dana built the process flow diagrams and wrote the methods section with careful citations. Her diagrams made our presentation much easier to follow.

**About Emerson Templeton**
- *How to increase their contribution:* Emerson could post updates in our team chat between meetings so we know where tasks stand. A quick message when a draft is ready would help us plan reviews.
- *Most significant contribution:* Emerson negotiated access to the campus dining operation and arranged both site visits. Emerson also drafted the executive summary and proofread the final report.

**Your own contribution:** I coordinated our schedule, built the capacity spreadsheet, and wrote the recommendations section with the team's input.

**Confidential note to the instructor:** This was a very good team. Everyone did their part and we resolved disagreements quickly.

#### Blake Specimen's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Avery Mockford | 7 | 6 | 6 | 6 | High | $33 |
| Blake Specimen (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Dana Prototype | 6 | 6 | 6 | 6 | Adequate | $34 |
| Emerson Templeton | 6 | 6 | 6 | 5 | Low | $33 |

**About Avery Mockford**
- *How to increase their contribution:* Avery could delegate more of the formatting work instead of doing it late at night. Assigning a final reviewer each week would spread that load across the team.
- *Most significant contribution:* Avery kept the project on schedule and built the capacity spreadsheet that drove our analysis. Avery also wrote the recommendations section and connected it clearly to our data.

**About Dana Prototype**
- *How to increase their contribution:* Dana could speak up earlier when she disagrees with a decision, since her concerns usually turned out to be right. Raising them at the meeting would save rework.
- *Most significant contribution:* Dana produced the process flow diagrams and the methods section, and her careful editing caught several errors in our data tables. Her work raised the quality of the whole report.

**About Emerson Templeton**
- *How to increase their contribution:* Emerson could respond to team messages a little faster, especially in the final week. Setting a daily check-in time would make coordination easier.
- *Most significant contribution:* Emerson arranged our site visits and interviewed the dining operations manager. The interview notes Emerson prepared gave us the problem statement for the project.

**Your own contribution:** I designed and ran the customer survey, analyzed the responses, and took notes at every team meeting.

**Confidential note to the instructor:** No concerns. Emerson was busy with work in the last week but still delivered.

#### Dana Prototype's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Avery Mockford | 6 | 7 | 6 | 6 | High | $35 |
| Blake Specimen | 6 | 6 | 6 | 6 | Adequate | $33 |
| Dana Prototype (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Emerson Templeton | 6 | 5 | 6 | 6 | Low | $32 |

**About Avery Mockford**
- *How to increase their contribution:* Avery could give drafts to the team a day earlier so we have time to review them. Building review time into the schedule would reduce last-minute edits.
- *Most significant contribution:* Avery organized our timeline and the capacity spreadsheet, and kept the team focused when we drifted. Avery's recommendations section tied all of our analysis together.

**About Blake Specimen**
- *How to increase their contribution:* Blake could explain the survey analysis steps in a short document so others can check the numbers. That would make the results easier to defend in the presentation.
- *Most significant contribution:* Blake created and analyzed the customer survey and prepared clear charts of the results. Blake's meeting notes kept us organized and accountable.

**About Emerson Templeton**
- *How to increase their contribution:* Emerson could take on one analysis task next time to balance the workload. Pairing with Blake on the survey data would be a good way to start.
- *Most significant contribution:* Emerson secured our site visits, conducted the manager interview, and drafted the executive summary. Emerson's proofreading improved the final report.

**Your own contribution:** I created the process flow diagrams, wrote the methods section, and edited the data tables for accuracy.

**Confidential note to the instructor:** Great team. No issues to report.

#### Emerson Templeton

**Leave blank — planned non-responder.**

### Team Cedar

#### Finley Draftworth's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Finley Draftworth (self) | 6 | 6 | 6 | 6 | High | — |
| Harper Simulus | 7 | 7 | 6 | 7 | High | $38 |
| Kendall Fauxman | 5 | 5 | 5 | 5 | Adequate | $30 |
| Logan Exampleton | 5 | 6 | 5 | 5 | Low | $32 |

**About Harper Simulus**
- *How to increase their contribution:* Harper could ask for help sooner when the workload spikes instead of taking everything on. Splitting the model into parts others can update would reduce the pressure.
- *Most significant contribution:* Harper built the full cost model and rebuilt it when the client changed the scope. Harper also presented the financial section and answered every question from the panel.

**About Kendall Fauxman**
- *How to increase their contribution:* Kendall could keep disagreements about tasks inside our meetings instead of in the group chat. Talking them through face to face would keep the team calmer.
- *Most significant contribution:* Kendall researched the supplier options and wrote the comparison table in our report. Kendall's research found the supplier we ended up recommending.

**About Logan Exampleton**
- *How to increase their contribution:* Logan could contribute more to the analysis rather than mainly the formatting. Taking ownership of one data section would deepen Logan's role.
- *Most significant contribution:* Logan formatted the report, built the slide deck, and kept our shared folder organized. Logan's slides looked professional and consistent.

**Your own contribution:** I led our weekly meetings, wrote the implementation plan, and coordinated with the client contact.

**Confidential note to the instructor:** Kendall and Harper clashed over the budget section and it got tense in the group chat. Harper's work was strong throughout.

#### Harper Simulus's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Finley Draftworth | 7 | 6 | 6 | 6 | High | $36 |
| Harper Simulus (self) | 6 | 6 | 7 | 6 | High | — |
| Kendall Fauxman | 4 | 5 | 5 | 4 | Low | $30 |
| Logan Exampleton | 6 | 6 | 5 | 5 | Adequate | $34 |

**About Finley Draftworth**
- *How to increase their contribution:* Finley could set firmer deadlines for drafts so the final week is less rushed. A shared calendar with due dates would help everyone plan.
- *Most significant contribution:* Finley ran our meetings, wrote the implementation plan, and handled every conversation with the client. Finley kept the team calm when the scope changed.

**About Kendall Fauxman**
- *How to increase their contribution:* Kendall could give feedback on other people's work more constructively, especially in the group chat. Suggesting a specific fix instead of only criticism would help the team.
- *Most significant contribution:* Kendall found and compared the supplier options and wrote that section of the report. The supplier research was thorough and well sourced.

**About Logan Exampleton**
- *How to increase their contribution:* Logan could take a larger share of the analysis next time. Reviewing the cost model with me would be a good place to start.
- *Most significant contribution:* Logan built our slide deck and formatted the final report so it looked polished. Logan also organized our shared files so nothing was lost.

**Your own contribution:** I built and rebuilt the cost model, wrote the financial analysis, and presented the financial section.

**Confidential note to the instructor:** There was some conflict with Kendall over the budget. I tried to resolve it, but it affected the team for about a week.

#### Kendall Fauxman's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Finley Draftworth | 6 | 6 | 6 | 6 | High | $60 |
| Harper Simulus | 2 | 3 | 3 | 2 | Low | $10 |
| Kendall Fauxman (self) | 7 | 7 | 7 | 7 | High | — |
| Logan Exampleton | 5 | 5 | 5 | 5 | Adequate | $30 |

**About Finley Draftworth**
- *How to increase their contribution:* Finley could have stepped in sooner when the budget section went off track. Making a decision quickly would have saved us time.
- *Most significant contribution:* Finley led the meetings and wrote the implementation plan. Finley handled the client well.

**About Harper Simulus**
- *How to increase their contribution:* Harper was useless on the budget and ignored everyone else's ideas. Listening to the team before changing shared work would help.
- *Most significant contribution:* Harper did the cost model.

**About Logan Exampleton**
- *How to increase their contribution:* Logan could do more of the actual analysis. Picking one section to own would help.
- *Most significant contribution:* Logan made the slides and formatted the report. The deck looked good.

**Your own contribution:** I researched the suppliers, wrote the supplier comparison, and pushed the team to revisit the budget assumptions.

**Confidential note to the instructor:** Harper and I do not get along. Harper rewrote my part of the budget without asking me.

#### Logan Exampleton's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Finley Draftworth | 6 | 6 | 6 | 6 | High | $35 |
| Harper Simulus | 7 | 7 | 7 | 6 | High | $36 |
| Kendall Fauxman | 5 | 5 | 5 | 4 | Low | $29 |
| Logan Exampleton (self) | 5 | 6 | 6 | 5 | Adequate | — |

**About Finley Draftworth**
- *How to increase their contribution:* Finley could share meeting agendas a day in advance so we come prepared. That would make our meetings shorter and more focused.
- *Most significant contribution:* Finley organized the team, ran the meetings, and wrote the implementation plan. Finley was our main contact with the client and handled the scope change well.

**About Harper Simulus**
- *How to increase their contribution:* Harper could explain changes to shared sections before making them. A short note in the chat when editing someone else's work would avoid conflict.
- *Most significant contribution:* Harper built and rebuilt the cost model and delivered the financial presentation. Harper's analysis was the strongest part of our final report.

**About Kendall Fauxman**
- *How to increase their contribution:* Kendall could handle disagreements more calmly and privately. Bringing concerns to Finley first would keep the group chat productive.
- *Most significant contribution:* Kendall researched the supplier options and wrote a clear comparison table. Kendall's research identified the supplier we recommended.

**Your own contribution:** I built the slide deck, formatted the report, and managed our shared folder and file versions.

**Confidential note to the instructor:** The budget argument between Kendall and Harper was uncomfortable. I think Harper did most of the real analysis.

### Team Douglas

#### Quinn Dummington's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Quinn Dummington (self) | 7 | 7 | 7 | 7 | High | — |
| Reese Trialby | 6 | 6 | 6 | 6 | Adequate | $48 |
| Sawyer Pretendo | 6 | 6 | 6 | 6 | Adequate | $47 |
| Tatum Benchmark | 2 | 1 | 3 | 1 | Low | $5 |

**About Reese Trialby**
- *How to increase their contribution:* Reese could take the lead in one of our client meetings next time. Reese knows the analysis well enough to answer the hard questions.
- *Most significant contribution:* Reese ran the inventory simulation and wrote the results section, including the sensitivity analysis. Reese's charts were the clearest in the report.

**About Sawyer Pretendo**
- *How to increase their contribution:* Sawyer could document the data cleaning steps so the forecast can be reproduced. A one-page note with the formulas would be enough.
- *Most significant contribution:* Sawyer collected the demand data, cleaned it, and built the forecast model that fed our simulation. Sawyer also covered most of Tatum's assigned tasks.

**About Tatum Benchmark**
- *How to increase their contribution:* Tatum missed every meeting after week three and did not deliver the assigned literature review. Telling the team about schedule problems early would let us adjust the plan.
- *Most significant contribution:* Tatum attended the first two meetings and helped choose the project topic. Tatum's early research on safety stock was useful.

**Your own contribution:** I led the project, built the simulation framework with Reese, wrote the introduction and conclusion, and delivered most of the final presentation.

**Confidential note to the instructor:** Tatum disappeared after week three. Sawyer and I split Tatum's literature review between us.

#### Reese Trialby's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Quinn Dummington | 7 | 7 | 7 | 7 | High | $52 |
| Reese Trialby (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Sawyer Pretendo | 6 | 7 | 6 | 6 | Adequate | $44 |
| Tatum Benchmark | 2 | 1 | 2 | 1 | Low | $4 |

**About Quinn Dummington**
- *How to increase their contribution:* Quinn could share more of the presentation with the rest of us to build our skills. Assigning each person a full section would help.
- *Most significant contribution:* Quinn led the whole project, set up the simulation framework, and delivered most of the final presentation. Quinn reorganized our plan when Tatum stopped attending.

**About Sawyer Pretendo**
- *How to increase their contribution:* Sawyer could ask for help when taking on extra work instead of doing it all alone. Splitting the extra review with the team would have been fairer.
- *Most significant contribution:* Sawyer built the demand forecast and took over Tatum's literature review without complaint. Sawyer's data work made the simulation possible.

**About Tatum Benchmark**
- *How to increase their contribution:* Tatum needs to attend meetings and complete assigned tasks or tell the team early when that is not possible. We heard nothing from Tatum for six weeks.
- *Most significant contribution:* Tatum helped pick the topic and found two early articles on safety stock. That research was used in our introduction.

**Your own contribution:** I ran the inventory simulation, wrote the results and sensitivity analysis sections, and made the results charts.

**Confidential note to the instructor:** Tatum did not respond to any messages after week three.

#### Sawyer Pretendo's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Quinn Dummington | 7 | 7 | 7 | 7 | High | $50 |
| Reese Trialby | 6 | 6 | 6 | 6 | Adequate | $44 |
| Sawyer Pretendo (self) | 6 | 6 | 6 | 6 | Adequate | — |
| Tatum Benchmark | 2 | 1 | 2 | 2 | Low | $6 |

**About Quinn Dummington**
- *How to increase their contribution:* Quinn could build a little more slack into the schedule for surprises. Planning a buffer week would reduce stress at the end.
- *Most significant contribution:* Quinn coordinated the project from start to finish, built the simulation framework, and kept us on track after we lost a member. Quinn's presentation was excellent.

**About Reese Trialby**
- *How to increase their contribution:* Reese could review other sections before submission, since Reese catches errors quickly. A final proofreading pass would improve the report.
- *Most significant contribution:* Reese ran the simulation and wrote the results section with a careful sensitivity analysis. Reese's charts explained the findings clearly.

**About Tatum Benchmark**
- *How to increase their contribution:* Tatum should keep the team informed when outside commitments get in the way. Delivering even a partial literature review would have helped.
- *Most significant contribution:* Tatum contributed to the topic selection and early research on safety stock. Those sources were useful.

**Your own contribution:** I collected and cleaned the demand data, built the forecast model, and wrote most of the literature review after Tatum stopped participating.

**Confidential note to the instructor:** I ended up doing two people's work. I would like that reflected somehow.

#### Tatum Benchmark's form

| Member | Team player | Did share | Quality | Team did well | Rank | $ |
|---|---|---|---|---|---|---|
| Quinn Dummington | 7 | 7 | 7 | 7 | High | $34 |
| Reese Trialby | 6 | 6 | 6 | 6 | Adequate | $33 |
| Sawyer Pretendo | 6 | 6 | 6 | 6 | Adequate | $33 |
| Tatum Benchmark (self) | 4 | 3 | 4 | 3 | Low | — |

**About Quinn Dummington**
- *How to increase their contribution:* Quinn could check in with members who fall behind. A direct message would help.
- *Most significant contribution:* Quinn led the team and made the simulation work. Quinn kept everyone organized.

**About Reese Trialby**
- *How to increase their contribution:* Reese could share the simulation files earlier. That would let others learn the model.
- *Most significant contribution:* Reese ran the simulation and made the charts. The results section was strong.

**About Sawyer Pretendo**
- *How to increase their contribution:* Sawyer could explain the data steps to others. Sharing the cleaning process would help.
- *Most significant contribution:* Sawyer built the forecast and finished the literature review. Sawyer worked very hard.

**Your own contribution:** I helped choose the topic and researched safety stock in the first three weeks.

**Confidential note to the instructor:** I had a work schedule conflict for six weeks and did not tell my team. I know I let them down and I am sorry.

---
*Kit generated 7 Dec 2026 for PeerParley_AI v2.23.1.*
