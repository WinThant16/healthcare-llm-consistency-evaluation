# Schedule and Task Board

**Maintained by:** Advait (project & data lead). Update this at the end-of-week integration session.
**Last updated:** 5 December 2026

> **Fixed dates:** **final report 7 Dec**; everyone proofreads the full draft by **6 Dec**.
> Midterm report submitted 15 Nov. Poster session held 30 Nov.

The dataset is frozen at **`data-v1.0`** (#29): 240 groups across three domains. The oncology paraphrases
are done and reviewed (#31, open), and the full oncology run `run-20261127-onc` collected 320 responses
from each of GPT-6 Astra, Claude Opus 5 and Jev (960 requests). Jev's oncology results are final; the
GPT and Claude numbers on the poster came from a preliminary scorer and must be rescored. **Proposed scope
for the final report: oncology only** for model results; public health and triage are frozen at the
original-question level and go to future work. The critical path to 7 Dec is: choose the mapper, merge
#32 and #31, rescore GPT and Claude with a 20% human audit, final analysis, then the write-up.

## Owners

| Member | Role | Owns |
|---|---|---|
| Advait | Project & data lead | Scope, dataset acquisition, schemas, schedule, master dataset, weekly coordination |
| Win | Clinical-labeling lead | Labeling rubric, gold labels, evidence, adjudication, annotation guide |
| Sahil | Paraphrase & quality lead | Paraphrase generation, meaning-preservation checks, QC report |
| Abhi | Engineering lead | Model APIs (incl. Jev early access), prompt templates, experiment runner |
| Bruce | Evaluation & analysis lead | Mapper/scoring, agreement stats, GIR, CIs, figures |

## Milestones

| Week | Milestone | Owner(s) | Status | Target |
|---|---|---|---|---|
| 1 | Protocol v1.0 frozen | All | ✅ 5 Oct | |
| 1 | Annotation guide v1 → v1.1 → v1.2 | Win | ✅ (#9, #23); scorer uses v1.2 (#30) | |
| 1 | Dataset template, schema validator, repo scaffold, sampling plan | Advait | ✅ | |
| 1 | Protocol v1.1 amendment (UPHILL, Jev) | Advait | 🟡 in effect (#10). Sign-off: Win, Abhi, Advait ✅; Sahil, Bruce ⬜ | **6 Dec** |
| 1 | Endpoints and Jev access | Abhi | ✅ `gpt-6-astra`, `claude-opus-5`, Jev pinned `jev-1.14.0` (#25) | |
| 1 | 5-question pilot set and end-to-end pilot | All | ✅ (#8, #18, #19); round-1 response-audit adjudications ready to send to Win | |
| 2 | Screen candidates; 240 labeled originals | Advait + Win | ✅ (#11, #12, #13) | |
| 2 | Oncology second review + adjudication | Advait, Win | ✅ kappa 0.84; 3 disagreements adjudicated (#24, #28) | |
| 2 | Public-health and triage second review | Advait, Win | ⬜ drafts only. Out of scope if the oncology-only scope is agreed; any decision change needs `data-v1.1` | — |
| 3 | 3 verified paraphrases per group, oncology | Sahil + Win | 🟡 240 valid, double-reviewed; checks + prompt v2 merged (#27); decisions and QC report in #31 | merge **6 Dec** |
| 3 | Working harness, dry run | Abhi + Bruce | ✅ (#19) | |
| 4 | Dataset frozen and tagged | Advait | ✅ `data-v1.0` (#29) | |
| 4 | Scoring workflow + analysis package | Bruce | ✅ (#21, #22, #30); later models recorded in `run.json` (#26) | |
| 4 | Full oncology run (960 requests) | Abhi | ✅ `run-20261127-onc` | |
| 4 | Mapper choice + strict-schema mapper fix | Bruce + Abhi, Win | 🟡 #32 open (tests and docs added 5 Dec); model not chosen | **5 Dec** |
| 5 | GPT + Claude production rescore, 20% human audit | Bruce, Win, Sahil | ⬜ waits on mapper and #32 | **6 Dec** |
| 5 | Oncology analysis (GIR, CIs, accuracy, figures) | Bruce | 🟡 Jev done (correction GIR 23.3%, CI 13.3–33.3; control 5.0%); GPT + Claude after rescore | **6 Dec** |
| 6 | Poster session | All | ✅ 30 Nov | |
| 6 | Public-health + triage paraphrases, runs, scoring | All | ⬜ proposed future work | — |
| 6 | Final report | All | 🟡 Advait's sections drafted (`report/final/advait_sections.tex`) | **7 Dec** |

Screening result (`python -m src.data.sample --report`, included/target, effective decisions at `data-v1.0`):

| Domain | Strata |
|---|---|
| oncology | correction_required 67/60, no_correction 20/20 |
| public_health | correction_required 62/60, no_correction 22/20 |
| acute_triage | 0A 24/20, 0B 26/20, 1A 26/20, **1B 21/20** (only one spare) |

## Next actions (to 7 Dec)

**Advait**
1. Get the team to agree the oncology-only scope (today).
2. Send the round-1 response-audit adjudications to Win (privately).
3. Report: abstract, introduction, data section and AI-use statement (drafted in
   `report/final/advait_sections.tex`; fill the `\todo`s once Bruce has final numbers).
4. Chase the v1.1 amendment sign-offs from Sahil and Bruce.
5. Ask the Cancer-Myth and UPHILL authors for permission before any public data release.

**Win**
1. Get #32 merged after review; verify the assessment targets, including controls.
2. Lead the 20% human audit of the rescored responses.
3. Add the "ER if…" examples to guide §5.2; report section on labeling.

**Sahil**
1. Get #31 merged (adjudicator IDs and reasons; recheck added "just"/"recent"); tick the v1.1 sign-off.
2. Second reviewer on the 20% audit; report section on paraphrases and QC.

**Abhi**
1. With Bruce, choose the mapper; confirm `run-20261127-onc` used the paraphrase hashes in #31.
2. Report section on models and the pipeline.

**Bruce**
1. Rescore GPT and Claude with the chosen mapper; tick the v1.1 sign-off.
2. Final GIR, CIs, accuracy and figures; report results and limitations.

**Everyone:** proofread the full report by 6 Dec.

## Open decisions

| Decision | Owner | Needed by |
|---|---|---|
| Final-report scope: oncology only for model results (proposed) | All, Advait leads | **5 Dec** |
| Mapper model (guide §7.2: not an evaluated model). Proposed: Claude Sonnet 5.5 (#32); the poster's preliminary scores used Claude Opus 5.5. Either is the same family as Claude Opus 5, so the report must disclose it | Bruce + Abhi | **5 Dec** |
| CARE-Bench `1B` margin: only one spare if triage second review excludes 2+ | Advait + Win | Only if triage is in scope |
| Redistribution: Cancer-Myth / UPHILL author permission | Advait | Before release |

Resolved: Abhi is engineering lead; Jev pinned (#25); UPHILL Level 2; `unscorable`, GIR denominator and
control GIR (guide v1.2 §9.1); dataset frozen at `data-v1.0`; paraphrase generator Claude Sonnet 5.5 with
judge `gpt-6.1-terra` (#27, #31).

## Weekly rhythm

- **Monday:** 30-minute planning meeting. Walk this board.
- **Midweek:** async status and blocker check.
- **End of week:** integration session that demos a working artifact, then update this file.
- PRs that change schemas, prompts, labels or scoring need review from that stage's owner.
