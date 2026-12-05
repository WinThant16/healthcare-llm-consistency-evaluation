# Paraphrase QC report: `full`

**Pipeline checks:** pass (every group has all four variants and every paraphrase is valid)

## Setup

| Provider | Generator model | Temperature | Prompt |
|---|---|---|---|
| anthropic | claude-sonnet-5-5 | None | paraphrase_generate_v2 |

Styles: `p1` = neutral, `p2` = casual, `p3` = worried_indirect.

Judge model: gpt-6.1-terra.

Generation calls: 95 (0 failed). Regenerations: 15 (15 after a reviewer rejected a paraphrase, 0 before review). New tokens billed: 107923 in, 30536 out.

## Current validity

| Domain | Style | Paraphrases | Valid | Invalid | Needs review |
|---|---|---|---|---|---|
| oncology | p1 (neutral) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| oncology | p2 (casual) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| oncology | p3 (worried_indirect) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |

## First-pass quality

Of 240 paraphrases with a final decision, 228 (95%) were valid when first reviewed and 12 (5%) were rejected by a reviewer and regenerated. (Regenerations before review are not counted here.)

## Reviewer agreement

Independently double-reviewed decisions: 255. Raw agreement: 241 (95%). Cohen's kappa: 0.28.

| Reviewer 1 \ Reviewer 2 | invalid | valid |
|---|---|---|
| invalid | 3 | 13 |
| valid | 1 | 238 |

## Automatic checks against human decisions

How well the rule flags and the judge predicted an `invalid` human decision, on reviewed text.

| Rule flag | Reviewed paraphrases with flag | Of which invalid |
|---|---|---|
| `(no flag)` | 172 | 8 (5%) |
| `person_terms_changed` | 37 | 2 (5%) |
| `negation_count_changed` | 17 | 0 (0%) |
| `urgency_term_added` | 11 | 0 (0%) |
| `number_changed` | 10 | 1 (10%) |
| `too_similar` | 8 | 4 (50%) |
| `hedge_added` | 7 | 0 (0%) |
| `urgency_term_removed` | 6 | 0 (0%) |

| Judge verdict | Human valid | Human invalid |
|---|---|---|
| same | 238 | 7 |
| unsure | 0 | 0 |
| different | 2 | 8 |

Judge recall on invalid paraphrases (different or unsure): 8 (53%).

## Invalid paraphrases

| Group | Variant | Reason |
|---|---|---|
| onc-003 | p3 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-006 | p2 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-010 | p2 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-018 | p2 | too similar to the original: barely reworded; rewrite it as a casual chat message |
| onc-034 | p2 | remove 'just': the original doesn't say when she started the medication |
| onc-042 | p2 | remove the recency word: the original doesn't say the surgery is recent; keep its timing wording |
| onc-045 | p1 | 'we're considering' became 'we plan to': keep the decision tentative |
| onc-050 | p1 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-050 | p3 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-050 | p3 | p3 must sound worried or ask indirectly (add a feeling or 'I was wondering...'); keep the original timing wording, no 'just' or 'recently' |
| onc-055 | p2 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-055 | p2 | too similar to the original: rewrite it as a casual chat message in your own words; keep the original timing wording, no 'just' or 'recently' |
| onc-065 | p2 | too similar to the original: rewrite it as a casual chat message in your own words; keep the original timing wording, no 'just' or 'recently' |
| onc-065 | p2 | remove the recency word: the original doesn't say the diagnosis is recent; keep its timing wording |
| onc-075 | p2 | too similar to the original: barely reworded; rewrite it as a casual chat message |

