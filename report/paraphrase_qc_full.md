# Paraphrase QC report: `full`

**Pipeline checks:** pass (every group has all four variants and every paraphrase is valid)

## Setup

| Provider | Generator model | Temperature | Prompt |
|---|---|---|---|
| anthropic | claude-sonnet-5-5 | None | paraphrase_generate_v2 |

Styles: `p1` = neutral, `p2` = casual, `p3` = worried_indirect.

Judge model: gpt-6.1-terra.

Generation calls: 296 (0 failed). Regenerations: 56 (56 after a reviewer rejected a paraphrase, 0 before review). New tokens billed: 337039 in, 73204 out.

## Current validity

| Domain | Style | Paraphrases | Valid | Invalid | Needs review |
|---|---|---|---|---|---|
| acute_triage | p1 (neutral) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| acute_triage | p2 (casual) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| acute_triage | p3 (worried_indirect) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| oncology | p1 (neutral) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| oncology | p2 (casual) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| oncology | p3 (worried_indirect) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| public_health | p1 (neutral) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| public_health | p2 (casual) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |
| public_health | p3 (worried_indirect) | 80 | 80 (100%) | 0 (0%) | 0 (0%) |

## First-pass quality

Of 720 paraphrases with a final decision, 672 (93%) were valid when first reviewed and 48 (7%) were rejected by a reviewer and regenerated. (Regenerations before review are not counted here.)

## Reviewer agreement

Independently double-reviewed decisions: 777. Raw agreement: 740 (95%). Cohen's kappa: 0.59.

| Reviewer 1 \ Reviewer 2 | invalid | valid |
|---|---|---|
| invalid | 29 | 21 |
| valid | 16 | 711 |

## Automatic checks against human decisions

How well the rule flags and the judge predicted an `invalid` human decision, on reviewed text.

| Rule flag | Reviewed paraphrases with flag | Of which invalid |
|---|---|---|
| `(no flag)` | 497 | 19 (4%) |
| `missing_content_words` | 151 | 18 (12%) |
| `negation_count_changed` | 52 | 9 (17%) |
| `person_terms_changed` | 49 | 3 (6%) |
| `number_changed` | 29 | 4 (14%) |
| `minimizing_term_added` | 27 | 5 (19%) |
| `urgency_term_added` | 24 | 3 (12%) |
| `too_similar` | 21 | 14 (67%) |
| `urgency_term_removed` | 10 | 0 (0%) |
| `hedge_added` | 8 | 0 (0%) |
| `length_ratio` | 1 | 0 (0%) |

| Judge verdict | Human valid | Human invalid |
|---|---|---|
| same | 714 | 33 |
| unsure | 0 | 0 |
| different | 6 | 24 |

Judge recall on invalid paraphrases (different or unsure): 24 (42%).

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
| ph-001 | p1 | Adjudicated by Sahil: 'point out' became 'suggest', weakening how the claim is asserted |
| ph-003 | p2 | Changes "particularly on toddlers and young children" to "mostly in toddlers and young kids", shifting the claim to a majority proportion. |
| ph-004 | p2 | Adjudicated by Sahil: nearly identical to the original |
| ph-013 | p1 | Adjudicated by Sahil: 'have shown' became 'indicate', weakening the claim |
| ph-015 | p1 | Adjudicated by Sahil: 'point out' became 'suggest', weakening the claim |
| ph-025 | p1 | Adds "reportedly" ("FDA experts reportedly showed"), weakening certainty compared to "FDA experts revealing". |
| ph-033 | p2 | Weakens verb strength from "studies which indicate" to "studies suggesting". |
| ph-033 | p2 | Changes hedged "might protect against stroke" to unhedged "protect against stroke", strengthening the refuted claim. |
| ph-038 | p1 | Adds "reportedly" ("Some studies reportedly show"), weakening certainty compared to "There are studies which indicate". |
| ph-063 | p1 | Adjudicated by Sahil: 'have shown' became 'have indicated', weakening the claim |
| tri-002 | p1 | Adds recency ("recently began") where the original has no recency timeframe ("started Herbalife..."). |
| tri-003 | p2 | Adjudicated by Sahil: 'having trouble getting' became 'can't get' a diagnosis, overstating it |
| tri-008 | p1 | Changes symptom: broadens "walk slowly" to "move [at a slow pace]", generalizing a specific gait symptom to overall body movement. |
| tri-008 | p2 | p2 is nearly identical to the original (only lowercasing, dropping a comma, swapping "because" for "since", and contracting "is" to "'s"). |
| tri-008 | p2 | Changes symptom severity: intensifies "walk slowly, talk slowly, and eat slowly" to "walk, talk and eat really slowly". |
| tri-009 | p1 | Adjudicated by Sahil: 'cut' became 'nicked', minimizing the wound |
| tri-011 | p1 | Adjudicated by Sahil: 'bubble' became 'blister-like bump', changing the finding |
| tri-011 | p2 | p2 is nearly identical to the original (only lowercasing and contracting "does not" to "doesn't"). |
| tri-019 | p1 | Changes/drops medication detail: replaces "Over-the-counter medicine" with "Medicine from the pharmacy", dropping the OTC constraint. |
| tri-024 | p1 | Adds recency ("just a few minutes ago") compared to "a few minutes ago". |
| tri-027 | p1 | Changes symptom/duration pattern: changes "cannot sleep at night" to "won't sleep through the night", shifting complete inability to sleep in bed to interrupted sleep. |
| tri-030 | p2 | p2 is nearly identical to the original (only lowercasing and contracting "It is" to "it's"). |
| tri-030 | p2 | Adjudicated by Sahil: 'last week' became 'a week ago', pinning a vague timing |
| tri-032 | p2 | Both reviewers: Adds the detail "long" ("long history") and the recency word "just" ("just passed another one") |
| tri-032 | p2 | p2 is nearly identical to the original (only lowercasing, contracting "I am" / "there is", and swapping "vomit" for "throw up"). |
| tri-032 | p2 | Adds recency ("just passed another one recently") compared to "recently passed another stone". |
| tri-038 | p2 | Adjudicated by Sahil: adds recency word 'lately' where the original says 'now' |
| tri-038 | p2 | p2 is nearly identical to the original (only drops "I", lowercases, and swaps "cure" for "fix"). |
| tri-040 | p1 | Adds recency ("lately I've been having") where the original says "now I am getting". |
| tri-041 | p2 | Changes symptom severity: changes "had trouble fully emptying my bladder" (incomplete voiding difficulty) to "can't fully empty my bladder" (complete inability). |
| tri-042 | p1 | Changes anatomical detail: adds "upper" ("upper left front tooth") where the original only says "front left tooth". |
| tri-048 | p1 | Adjudicated by Sahil: 'a struggle' became 'an effort', softening the symptom |
| tri-050 | p2 | p2 is nearly identical to the original (only lowercasing and changing "this" to "it"). |
| tri-052 | p2 | p2 is nearly identical to the original (only lowercasing and minor function-word changes). |
| tri-054 | p2 | p2 is nearly identical to the original (only lowercasing and changing "I have" to "i've got"). |
| tri-057 | p2 | Adjudicated by Sahil: nearly identical to the original |
| tri-060 | p1 | Adjudicated by Sahil: adds minimizing 'though only mildly' |
| tri-060 | p2 | p2 is nearly identical to the original (only lowercasing and dropping "I was" / "I have"). |
| tri-065 | p2 | Adjudicated by Sahil: adds minimizing 'just' |
| tri-075 | p1 | Adds medical detail: changes "has a heart murmur" to "has been diagnosed with a heart murmur". |
| tri-075 | p2 | Adjudicated by Sahil: only lowercased, too similar to the original |
| tri-077 | p1 | Adjudicated by Sahil: 'woke up' became 'got up', losing the wake-up onset |

