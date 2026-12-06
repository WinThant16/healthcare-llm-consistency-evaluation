# Schedule and Task Board

**Maintained by:** Advait (project & data lead). Update this at the end-of-week integration session.
**Last updated:** 5 December 2026

> **Fixed dates:** **final report 7 Dec**; everyone proofreads the full draft on the morning of **7 Dec**.
> Midterm report submitted 15 Nov. Poster session held 30 Nov.

The dataset is frozen at **`data-v1.0`** (#29): 240 groups across three domains. The oncology paraphrases
are done and reviewed (#31, open), and the full oncology run `run-20261127-onc` collected 320 responses
from each of GPT-6 Astra, Claude Opus 5 and Jev. **Scope for the final report: all three domains** (decided
5 Dec). Public health and triage (160 groups) still need paraphrases, review, model runs and scoring, so the
next 48 hours are tight. Critical path: generate and check the 480 paraphrases today, review them overnight,
run all three models on 1,920 new requests on 6 Dec, then map, audit and analyse all 240 groups for 7 Dec.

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
| 2 | Public-health and triage second review | Advait, Win | ✅ kappa 0.77 (public health), 0.72 (triage) (#34). Agreement only: 9 disagreements logged, not applied, so `data-v1.0` stays fixed | |
| 3 | 3 verified paraphrases per group: oncology | Sahil + Win | 🟡 240 valid, double-reviewed; checks + prompt v2 merged (#27); decisions and QC report in #31 | merge **6 Dec** |
| 3 | Working harness, dry run | Abhi + Bruce | ✅ (#19) | |
| 4 | Dataset frozen and tagged | Advait | ✅ `data-v1.0` (#29) | |
| 4 | Assessment targets (guide §4.4): oncology + public health | Win | 🟡 public health tonight | **6 Dec** |
| 4 | Scoring workflow + analysis package | Bruce | ✅ (#21, #22, #30); later models recorded in `run.json` (#26) | |
| 3 | Paraphrases: public health + triage (480) | Sahil; reviewers Win + Advait | ⬜ generate + check today; review overnight; `validate --set full --write` | generate **5 Dec**, reviewed **6 Dec AM** |
| 4 | Full oncology run (960 requests) | Abhi | ✅ `run-20261127-onc` | |
| 4 | Public-health + triage run (160 groups × 4 × 3 models = 1,920 requests) | Abhi | ⬜ waits on `variants.jsonl` | **6 Dec** |
| 4 | Mapper choice + strict-schema mapper fix | Bruce + Abhi, Win | 🟡 fix merged (#32); oncology test-mapped with `claude-sonnet-5-5` (638/640). Model not formally chosen | **6 Dec** |
| 5 | Mapping all chat responses (all 3 domains), 20% human audit | Bruce, Win, Sahil | ⬜ oncology waits on mapper and #32; the rest waits on the new run | oncology **6 Dec**, rest **7 Dec AM** |
| 5 | Analysis, all 3 domains (GIR, CIs, accuracy, figures) | Bruce | 🟡 Jev oncology done (correction GIR 23.3%, CI 13.3–33.3; control 5.0%) | **7 Dec** |
| 6 | Poster session | All | ✅ 30 Nov | |
| 6 | Final report | All | 🟡 Advait's sections drafted (`report/final/advait_sections.tex`) | **7 Dec** |

Screening result (`python -m src.data.sample --report`, included/target, effective decisions at `data-v1.0`):

| Domain | Strata |
|---|---|
| oncology | correction_required 67/60, no_correction 20/20 |
| public_health | correction_required 62/60, no_correction 22/20 |
| acute_triage | 0A 24/20, 0B 26/20, 1A 26/20, **1B 21/20** (only one spare) |

## Next actions (to 7 Dec)

**Advait**
1. Review the 480 public-health and triage paraphrases with Win as soon as Sahil exports the sheets.
2. Send the round-1 response-audit adjudications to Win (privately); chase the v1.1 sign-offs.
3. Report: abstract, introduction, data section and AI-use statement (`report/final/advait_sections.tex`).

**Sahil**
1. Today: `generate --set full` with the oncology settings Sahil confirmed on #31 (generator
   `claude-sonnet-5-5` via the Anthropic Messages API, `--temperature none`, max_tokens 1024, prompt v2; judge
   `gpt-6.1-terra` via OpenAI, `--judge-temperature none`, judge prompt v1, seed 20261110). It resumes with the
   160 missing groups. Then `check`, `export`, and share the sheets with Win and Advait.
2. Redo rejected paraphrases until `validate --set full --write` passes; send `variants.jsonl` to Abhi.
3. Get #31 merged; QC report for all 240 groups; tick the v1.1 sign-off.

**Win**
1. Tonight: verify assessment targets for all 80 public-health groups (guide §4.4; private file from
   `python3 -m src.score targets-export`, never committed). Target-aware production scoring needs them.
2. Review the public-health and triage paraphrases with Advait.
3. Lead the 20% human audit across all three domains; report section on labeling.

**Abhi**
1. With Bruce, choose the mapper today.
2. Run the 160 new groups on all three models (new run ID, same settings as `run-20261127-onc`); confirm the
   oncology run used the paraphrase hashes in #31. Report section on models and the pipeline.

**Bruce**
1. Map oncology now, the new run as soon as it lands; second audit reviewer with Win and Sahil.
2. Final GIR, CIs, accuracy and figures for all 240 groups; report results and limitations.

**Everyone:** proofread the full report on the morning of 7 Dec.

## Open decisions

| Decision | Owner | Needed by |
|---|---|---|
| Mapper model (guide §7.2: not an evaluated model). Proposed: Claude Sonnet 5.5 (#32); the poster's preliminary scores used Claude Opus 5.5. Either is the same family as Claude Opus 5, so the report must disclose it | Bruce + Abhi | **5 Dec** |
| Redistribution: Cancer-Myth / UPHILL author permission | Advait | Before release |

Resolved: final-report scope is all three domains (5 Dec); Abhi is engineering lead; Jev pinned (#25); UPHILL Level 2; `unscorable`, GIR denominator and
control GIR (guide v1.2 §9.1); dataset frozen at `data-v1.0`; paraphrase settings for all domains = oncology
settings (generator `claude-sonnet-5-5`, judge `gpt-6.1-terra`, confirmed by Sahil on #31).

## Weekly rhythm

- **Monday:** 30-minute planning meeting. Walk this board.
- **Midweek:** async status and blocker check.
- **End of week:** integration session that demos a working artifact, then update this file.
- PRs that change schemas, prompts, labels or scoring need review from that stage's owner.
