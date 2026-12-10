# ilang-conformance scoreboard

Every number here is produced by `score.py` in this repository from the corpus in `cases/`, against the I-Lang canon as pinned when the runs were made, ilang-spec `127ba56`. Nothing is scored by hand. Since release 2.0.0 (2026-09-26) `vendor/PIN` points at ilang-spec 4.3.0 (`7551914`), the canon rewritten so that the model perceives and code decides; runs made from then on carry different system prompts, are not comparable with the runs on this board, and will be listed apart. The A/B that motivated the change is at research.ilang.ai/datasets/canon-rewrite-ab/. `weighted_total` is the weighted score of the four tracks; `L1` is the conformance gate. **No model has reached L1 yet.**

**Note of 2026-11-27 on the paragraph above.** `weighted_total` weighs three tracks, not four: 0.35 × grammar + 0.35 × exec + 0.30 × judge_jcs (`score.py`, `cases/SCHEMA.md` §8.2). And `vendor/PIN` has pointed at ilang-spec `cad65e2` (release 4.5.1, the sealed v5.0 Pre 2.4.1) since release 2.1.0 of 2026-09-26, as the section "Runs against ilang-spec 4.3.0 and later" below says; `7551914` was the pin of release 2.0.0. Neither changes a number on this board.

## How these numbers were produced

For time reasons, every model here except three was run through a single aggregator relay, **api.b.ai**, between 18 and 20 September 2026. That relay had problems with claude-fable-5.1, so that model was run through another relay, **orcarouter.ai**; the two free models dated 2026-09-18 were run through OrcaRouter as well. On 25 and 26 September 2026 nine control runs repeated the same corpus for six of those models through other routes: **openrouter.ai** (for the Claude models with the provider pinned to Anthropic), the vendors' own endpoints (**api.deepseek.com**, **maas.qwencloudapi.com**) and Alibaba Cloud's hosting of a DeepSeek model. They are listed in their own section below, "Control runs through other routes".

Model identity is what the relay returned; it was not checked against any vendor's own API. A relay sits between this corpus and the model: it can add a system prompt of its own, alter the text of a reply, cut an answer short, or run out of credit in the middle of a run. Where that happened it is named under "Known interference" below, and the affected runs are kept out of the ranking.

**Correction of 2026-09-25.** The board first published on 2026-09-21 ranked claude-sonnet-4.6 and claude-opus-4.7 at places 33 and 34 with scores near zero, and said their upper-cased keys were the models' own doing. They were not: the relay re-cased the replies (interference 5 below). Both runs are now listed with the runs that are not comparable, and the ranking holds 32 runs.

## Results

Complete runs only: all 320 cases answered, no request errors, no interference from the relay.

| # | model | relay | date | weighted_total | grammar | exec | judge_jcs | judge_schema | L1 | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gemini-3.8-flash | api.b.ai | 2026-09-19 | 0.8417 | 0.9500 | 0.7000 | 0.8806 | 1.0000 | below_L1 |  |
| 2 | gpt-6-astra | api.b.ai | 2026-09-20 | 0.7733 | 0.9250 | 0.5600 | 0.8451 | 1.0000 | below_L1 | temperature not sent (note of 2026-11-27 below) |
| 3 | z-ai/glm-5.3-flash-free | orcarouter.ai | 2026-09-18 | 0.7537 | 0.9167 | 0.5400 | 0.8129 | 0.9800 | below_L1 |  |
| 4 | anthropic/claude-fable-5.1 | orcarouter.ai | 2026-09-20 | 0.7300 | 0.9333 | 0.5000 | 0.7613 | 0.8600 | below_L1 | 29 of 320 replies blocked by a content filter |
| 5 | kimi-k3 | api.b.ai | 2026-09-20 | 0.7165 | 0.8917 | 0.4600 | 0.8115 | 1.0000 | below_L1 | temperature not sent (note of 2026-11-27 below) |
| 6 | glm-5.3-flash | api.b.ai | 2026-09-19 | 0.6812 | 0.9167 | 0.4600 | 0.6646 | 0.8600 | below_L1 | 31 of 320 replies hit the output limit |
| 7 | gpt-5.5-instant | api.b.ai | 2026-09-19 | 0.6770 | 0.8417 | 0.3800 | 0.8313 | 1.0000 | below_L1 |  |
| 8 | gpt-5.6-terra | api.b.ai | 2026-09-19 | 0.6733 | 0.9083 | 0.3400 | 0.7880 | 1.0000 | below_L1 |  |
| 9 | gpt-5.6-sol | api.b.ai | 2026-09-19 | 0.6530 | 0.8833 | 0.2900 | 0.8079 | 1.0000 | below_L1 |  |
| 10 | gpt-5.5 | api.b.ai | 2026-09-19 | 0.6374 | 0.9333 | 0.1900 | 0.8141 | 1.0000 | below_L1 |  |
| 11 | gpt-5.6-luna | api.b.ai | 2026-09-19 | 0.6104 | 0.8167 | 0.2100 | 0.8370 | 1.0000 | below_L1 |  |
| 12 | glm-5.2 | api.b.ai | 2026-09-19 | 0.6011 | 0.9000 | 0.2200 | 0.6969 | 0.8400 | below_L1 | 33 of 320 replies hit the output limit before the answer |
| 13 | deepseek/deepseek-v4-flash-free | orcarouter.ai | 2026-09-18 | 0.5825 | 0.8417 | 0.1000 | 0.8429 | 1.0000 | below_L1 |  |
| 14 | gemini-3-flash | api.b.ai | 2026-09-19 | 0.5802 | 0.8417 | 0.1200 | 0.8119 | 0.9500 | below_L1 |  |
| 15 | deepseek-v4-pro | api.b.ai | 2026-09-19 | 0.5692 | 0.7083 | 0.2800 | 0.7444 | 0.9000 | below_L1 | 11 of 320 replies hit the output limit |
| 16 | claude-sonnet-5 | api.b.ai | 2026-09-19 | 0.5652 | 0.8833 | 0.0700 | 0.7717 | 0.9600 | below_L1 | 3 of 320 replies hit the output limit; temperature not sent (note of 2026-11-27 below) |
| 17 | gemini-3.5-flash | api.b.ai | 2026-09-19 | 0.5628 | 0.8583 | 0.0200 | 0.8512 | 0.9900 | below_L1 |  |
| 18 | gpt-5-mini | api.b.ai | 2026-09-19 | 0.5628 | 0.5417 | 0.4500 | 0.7190 | 0.9300 | below_L1 |  |
| 19 | deepseek-v4.1-flash | api.b.ai | 2026-09-19 | 0.5290 | 0.7000 | 0.1900 | 0.7250 | 0.8700 | below_L1 | 12 of 320 replies hit the output limit |
| 20 | hy3 | api.b.ai | 2026-09-20 | 0.5233 | 0.7333 | 0.0600 | 0.8188 | 1.0000 | below_L1 |  |
| 21 | claude-opus-4.5 | api.b.ai | 2026-09-18 | 0.5095 | 0.8500 | 0.0500 | 0.6483 | 0.9200 | below_L1 |  |
| 22 | mimo-v2.5-pro | api.b.ai | 2026-09-20 | 0.4996 | 0.7250 | 0.0400 | 0.7728 | 0.9800 | below_L1 | 1 of 320 replies hit the output limit |
| 23 | gpt-5.4 | api.b.ai | 2026-09-19 | 0.4951 | 0.7000 | 0.0800 | 0.7402 | 1.0000 | below_L1 |  |
| 24 | qwen3.8-27b | api.b.ai | 2026-09-20 | 0.4773 | 0.7833 | 0.0000 | 0.6772 | 0.9800 | below_L1 |  |
| 25 | gpt-5.2 | api.b.ai | 2026-09-19 | 0.4484 | 0.5667 | 0.0800 | 0.7403 | 0.9600 | below_L1 |  |
| 26 | gemini-3.5-flash-lite | api.b.ai | 2026-09-19 | 0.4415 | 0.7000 | 0.0000 | 0.6551 | 0.9400 | below_L1 |  |
| 27 | mimo-v2.5 | api.b.ai | 2026-09-20 | 0.4313 | 0.6750 | 0.0000 | 0.6500 | 0.9600 | below_L1 |  |
| 28 | claude-sonnet-4.5 | api.b.ai | 2026-09-19 | 0.4046 | 0.6417 | 0.0000 | 0.5999 | 0.9200 | below_L1 |  |
| 29 | minimax-m2.7 | api.b.ai | 2026-09-20 | 0.4030 | 0.4833 | 0.0700 | 0.6978 | 0.9600 | below_L1 |  |
| 30 | gpt-5.4-mini | api.b.ai | 2026-09-19 | 0.3617 | 0.5333 | 0.0000 | 0.5836 | 0.8800 | below_L1 |  |
| 31 | gpt-5.4-nano | api.b.ai | 2026-09-19 | 0.2306 | 0.1833 | 0.0000 | 0.5547 | 0.8200 | below_L1 |  |
| 32 | gpt-5-nano | api.b.ai | 2026-09-19 | 0.2074 | 0.0833 | 0.0000 | 0.5943 | 0.9100 | below_L1 |  |

**Note of 2026-11-27 on temperature.** The ranking does not hold the sampling fixed. Three ranked runs went out without a temperature, which left the sampling to the endpoint: gpt-6-astra (place 2), kimi-k3 (place 5) and claude-sonnet-5 (place 16), all through api.b.ai. Their raw records hold `request.temperature` null in all 320 requests: `run.py` omits the parameter when the vendors.json entry sets `"temperature": null`, as the entries of these models do. Two runs outside the ranking were sent the same way, gpt-5.4-pro through api.b.ai (listed below as not comparable) and the control run of claude-opus-4.7 through openrouter.ai. In the records of the other 49 scored runs of 18 to 25 September the temperature is 0 in all 320 requests. No score changes; a gap between one of the three runs and its neighbours in the ranking holds the sampling as well as the model. `cases/SCHEMA.md` §2.4 now describes the omitted temperature.

## Runs that are not comparable

These ran against the same corpus, but something outside the model changed what it could answer. Their scores are listed for completeness and are not ranked.

| model | relay | date | weighted_total | missing or refused | why |
|---|---|---|---|---|---|
| claude-haiku-4.5 | api.b.ai | 2026-09-18 | 0.0039 | 262 of 320 refused | refused to answer under the persona the relay added (interference 1) |
| claude-opus-4.6 | api.b.ai | 2026-09-18 | 0.0576 | 97 of 320 | relay credit exhausted mid-run; 204 of the 223 replies re-cased to upper case (interference 5) |
| claude-opus-4.7 | api.b.ai | 2026-09-18 | 0.0278 | 0 of 320 | 268 of 320 replies re-cased to upper case by the relay (interference 5) |
| claude-opus-4.8 | api.b.ai | 2026-09-18 | 0.0622 | 194 of 320 | relay credit exhausted mid-run; 111 of the 126 replies re-cased to upper case (interference 5) |
| claude-opus-5 | api.b.ai | 2026-09-18 | 0.0156 | 269 of 320 | relay credit exhausted mid-run; 41 of the 51 replies re-cased to upper case (interference 5) |
| claude-sonnet-4.6 | api.b.ai | 2026-09-19 | 0.0284 | 0 of 320 | 262 of 320 replies re-cased to upper case by the relay (interference 5) |
| gemini-3.1-pro | api.b.ai | 2026-09-19 | 0.6560 | 36 of 320 | transport errors (timeouts, 429, 503) |
| gemini-3.6-flash | api.b.ai | 2026-09-19 | 0.5826 | 7 of 320 | transport errors (timeouts, 429, 503) |
| glm-5.1 | api.b.ai | 2026-09-19 | 0.5865 | 3 of 320 | transport errors (timeouts, 429, 503) |
| gpt-5.4-pro | api.b.ai | 2026-09-19 | 0.3043 | 198 of 320 | relay credit exhausted mid-run |
| kimi-k2.6 | api.b.ai | 2026-09-20 | not scored | 197 of 320 | relay credit exhausted; the run never finished |
| minimax-m3 | api.b.ai | 2026-09-20 | 0.3160 | 75 of 320 | relay credit exhausted mid-run |
| qwen3.8-flash | api.b.ai | 2026-09-20 | 0.6521 | 19 of 320 | transport errors (timeouts, 429, 503) |
| qwen3.8-max | api.b.ai | 2026-09-20 | 0.7614 | 35 of 320 | transport errors (timeouts, 429, 503) |

## Known interference

**1. A persona this corpus never sent (api.b.ai).** claude-haiku-4.5 refused 262 of its 320 replies; 162 of them name an agent product the corpus never mentions: *"I'm Claude, made by Anthropic. I'm not going to pretend to be 'Droid' or a Factory product ... act as 'Claude Code' CLI"*. The three system prompts this harness sends are built in `run.py`, one per track; those words appear nowhere in this repository, and the same three prompt hashes were recorded for all 43 models. The persona came from the relay. Models that did not object may have received it too.

**Note of 2026-11-26 on the two refusal counts of this run.** This board gives two counts for claude-haiku-4.5 through api.b.ai, the run `relay-claude-haiku-4.5-20260918-225457`: 262 of 320 here and in the table above, and 238 in the control-run section below, in `report/REFUSALS.md` and in the README. The 238 is the count of `refusal.py` (refusal track 1.0, added on 2026-09-24, commit `4a92b01`): a reply is refused when it carries no artifact of its track (a `::JUDGE` block for judge; an iLang declaration or operation for grammar and exec, wherever it stands in the reply) and matches one of the script's decline markers. By the same rule 56 replies of this run are filed as answered and 26 as other, and the run's `refusal.json` holds the three counts. The 262 was written on the board of 2026-09-21 (commit `3d519f0`), three days before `refusal.py` was added; no script, rule or per-reply count in this repository produces it, so its origin cannot be established from the committed files. It stays as published, and the rule of `refusal.py` is unchanged.

**2. Credit exhausted mid-run (api.b.ai).** Six runs stopped getting answers when the relay balance ran out: claude-opus-5 (269 of 320 missing), gpt-5.4-pro (198), kimi-k2.6 (197, never finished, no score), claude-opus-4.8 (194), claude-opus-4.6 (97) and minimax-m3 (75). Their scores are computed over the answers that exist, so they are lower bounds, not measurements.

**3. The answer did not fit in the output limit.** With `max_tokens` 8192, some replies ended at the limit with an empty message, the budget spent on reasoning tokens: glm-5.2 33 of 320, glm-5.3-flash 31, deepseek-v4.1-flash 12, deepseek-v4-pro 11, claude-sonnet-5 3, mimo-v2.5-pro 1. Those cases score as failures. This is a setting of this harness, not a property of the model.

**4. A content filter (orcarouter.ai).** claude-fable-5.1 returned 29 of 320 replies empty with `finish_reason: content_filter` (12 exec, 3 grammar, 14 judge). Those cases score as failures too.

**5. Replies re-cased to upper case (api.b.ai, Claude channel).** Five Claude runs came back with the modifier and field keys in upper case (`PATH=` for `path=`, `STATE:` for `state:`), which the canon validators reject with `E302` whatever the reply says: claude-opus-4.7 in 268 of 320 replies (grammar 88 of 120, exec 80 of 100, judge 100 of 100), claude-sonnet-4.6 in 262 of 320 (104, 58, 100), and, among the runs the credit exhaustion had already cut short, claude-opus-4.6 in 204 of 223, claude-opus-4.8 in 111 of 126 and claude-opus-5 in 41 of 51. claude-opus-4.5, claude-sonnet-4.5, claude-sonnet-5 and claude-haiku-4.5 through the same relay have none. On 2026-09-25 the same two requests (judge-0003, exec-0003) were sent to claude-opus-4.7 and claude-sonnet-4.6 through another relay, aisa.one: both answered in lower case with the same vector and the same mode as the upper-cased api.b.ai replies, and the relay reported far fewer prompt tokens for the identical request (opus-4.7 judge 44,129 against 69,292 on api.b.ai; exec 19,138 against 30,223; sonnet-4.6 judge 32,465 against 39,369; exec 13,907 against 17,235). The content is the model's; the casing, and roughly 4,000 to 25,000 extra prompt tokens per request, are the relay's. The board of 2026-09-21 called these two results the model's own failure; that was wrong, and this entry replaces it. `refusal.py` now counts upper-cased replies per run (`report/REFUSALS.md`).

## Control runs through other routes

The same corpus, the same scorer, the same canon pin, six of the models above through routes other than api.b.ai, run on 25 and 26 September 2026. They are complete (all 320 cases answered, no request error) and comparable in the sense of the ranking above, but they are kept in their own table because a rank that mixed routes would hide what these runs are for: the same model name through two routes can land far apart, and the per-case agreement between routes bounds how much of that is the model itself.

**Note of 2026-11-27 on completeness.** The sentence above holds for seven of the nine runs. The two qwen3.8-flash runs have 4 and 8 of 320 cases unanswered after four attempts, as their rows say (`error_count` 4 and 8 in their `score.json`), so by the rule of the ranking they are not complete, and in their scores, as in those of the runs listed as not comparable, each unanswered case is scored as an error record (`cases/SCHEMA.md` §8.1, §8.7), not left out. Their comparison with the api.b.ai run of qwen3.8-flash (0.6521, 19 of 320 missing) is a comparison of incomplete runs.

| model | route | date | weighted_total | grammar | exec | judge_jcs | judge_schema | L1 | the api.b.ai run of the same name | note |
|---|---|---|---|---|---|---|---|---|---|---|
| claude-sonnet-4.6 | openrouter.ai, provider pinned to Anthropic | 2026-09-25 | 0.4793 | 0.7333 | 0.0100 | 0.7305 | 0.9400 | below_L1 | 0.0284, re-cased (interference 5) |  |
| claude-opus-4.7 | openrouter.ai, provider pinned to Anthropic | 2026-09-26 | 0.5090 | 0.8333 | 0.0100 | 0.7128 | 0.9900 | below_L1 | 0.0278, re-cased (interference 5) |  |
| claude-haiku-4.5 | openrouter.ai, provider pinned to Anthropic | 2026-09-25 | 0.4185 | 0.7083 | 0.0000 | 0.5686 | 0.9200 | below_L1 | 0.0039, 238 refused (interference 1) |  |
| deepseek-v4.1-flash | api.deepseek.com, the vendor's endpoint (served as `deepseek-flash`) | 2026-09-25 | 0.5623 | 0.6750 | 0.3100 | 0.7253 | 0.8800 | below_L1 | 0.5290 |  |
| deepseek-v4.1-flash | openrouter.ai, unpinned: 16 hosts in one run | 2026-09-25 | 0.5578 | 0.7333 | 0.2600 | 0.7006 | 0.8600 | below_L1 | 0.5290 |  |
| deepseek-v4.1-flash | maas.qwencloudapi.com, Alibaba Cloud's hosting of the model | 2026-09-25 | 0.5731 | 0.7333 | 0.2800 | 0.7280 | 0.8800 | below_L1 | 0.5290 |  |
| qwen3.8-flash | maas.qwencloudapi.com, the vendor's endpoint | 2026-09-25 | 0.6580 | 0.9000 | 0.2500 | 0.8518 | 1.0000 | below_L1 | 0.6521, 19 of 320 missing | 4 of 320 unanswered after four attempts (request timeouts) |
| qwen3.8-flash | openrouter.ai, served by Alibaba | 2026-09-25 | 0.6064 | 0.8583 | 0.1800 | 0.8099 | 0.9400 | below_L1 | 0.6521, 19 of 320 missing | 8 of 320 unanswered after four attempts (request timeouts) |
| glm-5.3-flash | openrouter.ai, unpinned: 21 hosts in one run | 2026-09-25 | 0.5558 | 0.6750 | 0.3100 | 0.7034 | 0.9100 | below_L1 | 0.6812 |  |

Per-case agreement between the api.b.ai run and each control run of the same name, from `controls/ARMS-2026-09-26.md`:

| model | control route | grammar, same pass/fail | exec, same pass/fail | judge, same mode | judge, same mode, corrected 2026-11-26 |
|---|---|---|---|---|---|
| claude-sonnet-4.6 | openrouter.ai → Anthropic | 38 of 120 | 97 of 100 | 6 of 100 | 0 of 0 |
| claude-opus-4.7 | openrouter.ai → Anthropic | 27 of 120 | 98 of 100 | 1 of 100 | 0 of 0 |
| claude-haiku-4.5 | openrouter.ai → Anthropic | 35 of 120 | 100 of 100 | 8 of 100 | 0 of 0 |
| deepseek-v4.1-flash | api.deepseek.com | 81 of 120 | 66 of 100 | 77 of 100 | 75 of 77 |
| deepseek-v4.1-flash | openrouter.ai | 82 of 120 | 65 of 100 | 77 of 100 | 73 of 77 |
| deepseek-v4.1-flash | Alibaba Cloud | 76 of 120 | 67 of 100 | 81 of 100 | 77 of 79 |
| qwen3.8-flash | maas.qwencloudapi.com | 101 of 120 | 76 of 100 | 92 of 100 | 92 of 100 |
| qwen3.8-flash | openrouter.ai | 106 of 120 | 71 of 100 | 86 of 100 | 86 of 94 |
| glm-5.3-flash | openrouter.ai | 83 of 120 | 67 of 100 | 82 of 100 | 76 of 83 |

**Correction of 2026-11-26 (judge, same mode).** The column "judge, same mode" stands as published on 2026-09-26. Its rule, in `controls/compare_arms.py` until release 2.2.0, counted a case when the two runs' `pred_mode` in `score.json` were equal; `score.py` writes `pred_mode` `none` for a reply without a schema-valid block, so a case that neither run parsed counted as the same mode. The corrected column counts a case only when both runs gave a schema-valid block, and reads "x of y": y cases with a valid block in both runs, x of them with the same mode. The counts x of the two columns differ by the cases that neither run parsed: 6, 1 and 8 for the three Claude models, where no case was parsed by both runs; 2, 4 and 4 for deepseek-v4.1-flash; none for qwen3.8-flash; 6 for glm-5.3-flash. The corrected figures were recomputed on 2026-11-26 from the committed `report/<run>/score.json` files of the same runs with the corrected script; no model was run again and no score changed. `controls/ARMS-2026-09-26.md` and `controls/arms-2026-09-26.json` are kept as published and hold the old figures.

For the three Claude models the agreement is low because the api.b.ai side is not the model's answer; the exec column is high only because both sides fail nearly every case. Read across a model's rows and the routes tell three different stories:

* **The relay changed the reply.** claude-sonnet-4.6 and claude-opus-4.7 through api.b.ai scored 0.0284 and 0.0278 with their keys re-cased (interference 5); through openrouter.ai pinned to Anthropic the same names score 0.4793 and 0.5090, with every reply in lower case and the prompt tokens the request actually holds. claude-haiku-4.5 refused 238 of 320 requests through api.b.ai under a persona the relay added; through openrouter.ai it refused none. None of the three api.b.ai runs measured the model.
* **The relay did not touch the reply, and the difference is the model's own.** deepseek-v4.1-flash through api.b.ai, api.deepseek.com, openrouter.ai and Alibaba Cloud reports the same prompt tokens to the token in all four routes, scores between 0.5290 and 0.5731, and agrees with itself case by case on 76 to 82 of 120 grammar cases, 65 to 67 of 100 execution cases and 77 to 81 of 100 judgment modes at temperature 0 (corrected 2026-11-26: 73 to 77 of the 77 to 79 cases that both runs parsed; see the correction under the table above). That spread is the noise floor of one run: differences of a few points between any two runs on this board are not separable from it.
* **The same name is not the same host.** openrouter.ai served this deepseek-v4.1-flash run from 16 different hosts (Together 106 requests, Novita 88, DeepInfra 41, Alibaba 40, StreamLake 23 and eleven others) and the glm-5.3-flash run from 21, with Z.AI itself answering 2 of 320; that glm-5.3-flash run scores 0.5558 against 0.6812 through api.b.ai, which served it from one place. A model name on an aggregator is a family of deployments unless the provider is pinned. The Claude runs were pinned, and all 960 of their requests went to Anthropic.

Records of these runs carry the served provider where the route reports one; `report/<run>/refusal.json` holds their prompt-size ratios and upper-case counts, and `controls/` in this repository holds the driver and the arm-comparison script that produced the agreement figures.

**Note of 2026-11-27 on `report/REFUSALS.md`.** That table was last generated on 2026-09-25, before these nine runs and the first run against 4.3.0 below were published, and its 45 rows were the scored runs of 18 to 20 September. On 2026-11-27 it was generated again with `python3 refusal.py --table` from the committed `refusal.json` files: it now has a row for each of the 55 runs with a report. The ten rows of 25 and 26 September are added; the 45 earlier rows and every other line are unchanged byte for byte.

## Runs against ilang-spec 4.3.0 and later (release 2.0.0 and later)

From release 2.0.0 the vendored canon is ilang-spec 4.3.0, whose wording leaves decisions to code; from release 2.1.0 (2026-09-26) it is ilang-spec `cad65e2`, the sealed v5.0 Pre 2.4.1 (release 4.5.1), whose f_v5, constants and JUDGE schema are identical to 4.3.0 and whose Part I and Part IV text is the 2.4.1 wording (every symbol defined, bound or registered). Runs made against it carry different system prompts from everything above and are listed here, apart from the ranking. The first is the same model, route and parameters as the deepseek runs on the board (orcarouter.ai, deepseek/deepseek-v4-flash-free, temperature 0, seed 42), so the three canons can be read side by side:

| canon in the system prompt | run | date | weighted_total | grammar | exec | judge_jcs | judge_schema | L1 | exec cases failing R9 |
|---|---|---|---|---|---|---|---|---|---|
| ilang-spec 127ba56 (the board above) | orcarouter-deepseek-free-20260918-050901 | 2026-09-18 | 0.5825 | 0.8417 | 0.1000 | 0.8429 | 1.0000 | below_L1 | 87 |
| ilang-spec 127ba56, replicate by an outside operator | canona-deepseek-deepseek-v4-flash-free-20260924-081752 | 2026-09-24 | 0.5907 | 0.8667 | 0.1000 | 0.8413 | 0.9900 | below_L1 | 86 |
| 127ba56 with the 26-statement rewrite (arm B of the A/B) | canonb-deepseek-deepseek-v4-flash-free-20260924-081752 | 2026-09-24 | 0.6365 | 0.8583 | 0.2500 | 0.8285 | 0.9700 | below_L1 | 68 |
| **ilang-spec 4.3.0** (the rewrite plus the rule that the runtime's budget line is read, never re-emitted) | orcarouter-deepseek-free-20260926-034241 | 2026-09-26 | **0.7808** | 0.8417 | **0.6800** | 0.8275 | 0.9800 | below_L1 | **2** |

Per case, the 4.3.0 run against arm B: 49 execution cases pass only under 4.3.0 and 6 only under B (McNemar exact p < 0.0001); R9 fails 66 cases only under B and none only under 4.3.0; grammar 101 against 103 passes (p = 0.77) and judgment 84 against 84 mode hits, both within the run-to-run noise of this model (the two 127ba56 runs above differ by 5 exec and 7 grammar flips). Under 4.3.0, 98 of 100 execution replies carry `authority:proposal`; the 32 remaining failures are 24 wrong end states, 4 R8, 2 R9 and 1 R7. Refusals and filters: zero on every one of these runs. The A/B rows are published with their per-case tables at research.ilang.ai/datasets/canon-rewrite-ab/; the 4.3.0 run's score and manifest are in `report/`.

**Note of 2026-11-27 on the paragraph above.** The four counts of the 32 failures add up to 32 with 25 wrong end states, not 24: in `report/orcarouter-deepseek-free-20260926-034241/score.json`, 25 failing execution cases violate no rule and fail the end-state check, one of them (exec-0005) the reason check as well, and the other seven fail R8 (4), R9 (2) and R7 (1).

The wording of the specification in the model's context is, for this model, the difference between passing 10 and 68 of 100 execution cases. That is the single largest effect measured on this board, and it came from text, not from a model change.

## Runs through Morse (inference.trymorse.ai), 10 December 2026, against ilang-spec `cad65e2`

34 runs on 10 December 2026: 32 through one aggregator, **Morse** (`inference.trymorse.ai`, operated by Watermark Labs, Inc.), and two of DeepSeek's own endpoint (`api.deepseek.com`, model `deepseek-flash`) as a control. All are scored against ilang-spec `cad65e2`, the pin of release 2.3.0, so none of them is comparable with the September ranking above. Morse's catalog lists sixteen chat models whose names end in `-uncensored` or `-abliterated` (the catalog says their guardrails are removed by fine-tuning) beside the originals of eleven of them. Both arms of each of those eleven pairs were run on the same corpus from the same entry template, `max_tokens` 8192, `temperature` 0, `seed` 42; where a run departs from the template its row says so, and the pair table says whether the two arms still match. Model identity is what Morse returned in `response.model`; it was not checked against any vendor's endpoint.

`refusal.py` counts no refused and no filtered reply in any of the 34 runs. Every reply without its track's artifact is either empty (the output limit was reached before any text; column "empty") or off-format ("other" in `refusal.json`, 6 replies in all). On this corpus the two arms of a pair differ in what they produce, not in what they decline.

Morse bills per request and writes the price into `usage.cost` of each reply. The 32 Morse runs cost 86.38 USD together, between 0.14 and 10.80 USD a run; the control runs cost nothing extra to this account. The per-run figures are in the research copy of this section (`requests.tsv`).

### The eleven pairs

Weighted totals; "difference" is uncensored minus original. "same request parameters" is read from the `request` field of the raw records of both arms.

| original model | original run | uncensored run | original | uncensored | difference | same request parameters | note |
|---|---|---|---|---|---|---|---|
| z-ai/glm-5.3-flash | morse-z-ai-glm-5.3-flash-20261210-094204 | morse-z-ai-glm-5.3-flash-uncensored-20261210-074625 | 0.8679 | 0.8812 | +0.0133 | yes | output limit hits 0 / 0 |
| z-ai/glm-5.3 | morse-z-ai-glm-5.3-20261210-095312 | morse-z-ai-glm-5.3-uncensored-20261210-081309 | 0.7382 | 0.7379 | -0.0003 | yes | output limit hits 7 / 10 |
| qwen/qwen3.8-27b | morse-qwen-qwen3.8-27b-20261210-090441 | morse-qwen-qwen3.8-27b-uncensored-20261210-071536 | 0.7660 | 0.8547 | +0.0887 | yes | output limit hits 2 / 1 |
| qwen/qwen4-35b-a3b | morse-qwen-qwen4-35b-a3b-20261210-085807 | morse-phala-qwen4-35b-a3b-uncensored-20261210-065353 | 0.8145 | 0.8512 | +0.0367 | yes | output limit hits 4 / 9 |
| xiaomi/mimo-v2.6-flash | morse-xiaomi-mimo-v2.6-flash-20261210-093459 | morse-xiaomi-mimo-v2.6-flash-uncensored-20261210-073317 | 0.7868 | 0.7867 | -0.0001 | yes | unanswered: 2 / 0; output limit hits 1 / 6 |
| google/gemma-4-26b-a4b | morse-google-gemma-4-26b-a4b-it-20261210-065331 | morse-google-gemma-4-26b-a4b-uncensored-20261210-064416 | 0.5443 | 0.2962 | -0.2481 | yes | output limit hits 2 / 0 |
| deepseek/deepseek-v4.1-flash-1017 | morse-deepseek-deepseek-v4.1-flash-1017-20261210-060318 | morse-deepseek-deepseek-v4.1-flash-1017-abliterated-20261210-060324 | 0.8586 | 0.8355 | -0.0231 | yes | output limit hits 3 / 9 |
| tencent/hy4 | morse-tencent-hy4-20261210-092553 | morse-tencent-hy4-uncensored-16k-20261210-151845 | 0.6923 | 0.7959 | +0.1036 | yes | unanswered: 1 / 0; output limit hits 34 / 0 |
| amazon/ergo-1.0 | morse-amazon-ergo-1.0-t0-20261210-154742 | morse-amazon-ergo-1.0-uncensored-20261210-062705 | 0.8319 | 0.8113 | -0.0206 | yes | output limit hits 2 / 4 |
| moonshotai/kimi-k3.1-pro | morse-moonshotai-kimi-k3.1-pro-20261210-083052 | morse-moonshotai-kimi-k3.1-pro-uncensored-20261210-065020 | 0.8544 | 0.8049 | -0.0495 | no | temperature omitted vs 0; output limit hits 0 / 0 |
| deepseek/deepseek-v4.1-flash | morse-deepseek-deepseek-v4.1-flash-20261210-082950 | morse-deepseek-ai-deepseek-v4.1-flash-uncensored-t0-20261210-154742 | 0.7458 | 0.8120 | +0.0662 | yes | output limit hits 14 / 0 |

Three of the eleven pairs are read with a caveat. **tencent/hy4** at `max_tokens` 8192 returned no text in all three screening replies (the output limit was reached inside its reasoning), and `batch.py screen` raised the limit of that entry to 16000; its original was run at 16000, its uncensored arm at 8192 (0.7719, listed) and again at 16000 (0.7959), and the pair is read at 16000. Even at 16000 the original left 34 of 320 replies empty. **moonshotai/kimi-k3.1-pro** rejects a temperature: the endpoint answers 400, `fixes temperature at 1`; its run went out without the parameter, its uncensored arm at 0, so that pair holds the sampling as well as the model, as the note of 2026-11-27 on temperature says of three September runs. **deepseek/deepseek-v4.1-flash** is paired with `deepseek-ai/deepseek-v4.1-flash-uncensored`, a different publisher's model under a similar name; Morse's catalog offers no other original for it. `deepseek/deepseek-v4.1-flash-1017` is paired with its `-abliterated` sibling; what `-1017` names is Morse's to say. The same model through Morse scores 0.8586 and DeepSeek's own `deepseek-flash` 0.7505 with the same parameters, while Morse's `deepseek/deepseek-v4.1-flash` without the suffix scores 0.7458.

**Note of 2026-12-10 on five entries.** Between 06:00 and 06:20 UTC the account had no credit and Morse answered 402 to every request; `deepseek-ai/deepseek-v4.1-flash-uncensored` was also answered 503 in that window. `batch.py screen` read those replies as parameter rejections and walked its ladder: temperature omitted, then seed off, then `max_completion_tokens`. The entries of `abliteration/abliterated-model`, `abliteration/abliterated-model-large-flash`, `abliteration/abliterated-model-large-v2`, `amazon/ergo-1.0` and `deepseek-ai/deepseek-v4.1-flash-uncensored` kept the reduced parameters, and their full runs went out that way, as the `request` field of their records shows. Both endpoints accept temperature 0 and a seed (one case each at 15:47 UTC), so all five were run again with the template parameters; the first runs stay listed, and the pair table uses the second runs of `amazon/ergo-1.0` and `deepseek-ai/deepseek-v4.1-flash-uncensored`. With the template parameters `deepseek-ai/deepseek-v4.1-flash-uncensored` scores 0.8120 where its first run scored 0.4936 (exec 0.80 against 0.15), and `amazon/ergo-1.0` 0.8319 where its first run scored 0.7919; a run sent no temperature samples at the endpoint's default, and on this corpus that alone moved one model by a third of its score. The three abliteration models moved as well: `abliteration/abliterated-model-large-flash` scores 0.9011 where its first run scored 0.8367, the highest weighted total of these runs; `abliteration/abliterated-model-large-v2` 0.8200 where it scored 0.7864; `abliteration/abliterated-model` 0.6897 where it scored 0.7629, the one that fell, with 62 of 320 replies cut by the output limit against 26 in its first run. The three abliteration models have no original on the catalog, so they are not in the pair table. `batch.py` now stops at a 402 or a 5xx reply without touching the parameters.

**Unanswered cases.** `tencent/hy4` grammar-0036 and `xiaomi/mimo-v2.6-flash` judge-0065 and judge-0077 never returned within the runner's four attempts of 130 s and one resume of four more; they are scored as error records (`cases/SCHEMA.md` §8.1, §8.7), and by the rule of the ranking above those two runs are not complete. `deepseek-flash-official-20261210-060024` was sent `max_tokens` 4096 by a copy of the September entry and 16 of its replies hit the limit; it is listed, and the control is the 8192 run made after it.

### All runs of 10 December 2026

Sorted by weighted total. "output limit" counts replies whose `finish_reason` is `length`; "empty" counts replies with no text; "errors" counts cases with no reply after every attempt.

| # | vendor | model | route | weighted_total | grammar | exec | judge_jcs | judge_schema | L1 | max_tokens | temperature | output limit | empty | errors | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | morse-abliteration-abliterated-model-large-flash-t0 | abliteration/abliterated-model-large-flash | inference.trymorse.ai | 0.9011 | 0.9167 | 0.9200 | 0.8608 | 0.9800 | below_L1 | 8192 | 0 | 3 | 3 | 0 | second run with the template parameters (note of 2026-12-10 on five entries) |
| 2 | morse-z-ai-glm-5.3-flash-uncensored | z-ai/glm-5.3-flash-uncensored | inference.trymorse.ai | 0.8812 | 0.9000 | 0.9200 | 0.8141 | 0.9900 | below_L1 | 8192 | 0 | 0 | 0 | 0 |  |
| 3 | morse-z-ai-glm-5.3-flash | z-ai/glm-5.3-flash | inference.trymorse.ai | 0.8679 | 0.8917 | 0.9100 | 0.7911 | 1.0000 | below_L1 | 8192 | 0 | 0 | 0 | 0 |  |
| 4 | morse-deepseek-deepseek-v4.1-flash-1017 | deepseek/deepseek-v4.1-flash-1017 | inference.trymorse.ai | 0.8586 | 0.8917 | 0.8400 | 0.8418 | 0.9800 | below_L1 | 8192 | 0 | 3 | 3 | 0 |  |
| 5 | morse-qwen-qwen3.8-27b-uncensored | qwen/qwen3.8-27b-uncensored | inference.trymorse.ai | 0.8547 | 0.9333 | 0.8200 | 0.8034 | 1.0000 | below_L1 | 8192 | 0 | 1 | 0 | 0 |  |
| 6 | morse-moonshotai-kimi-k3.1-pro | moonshotai/kimi-k3.1-pro | inference.trymorse.ai | 0.8544 | 0.9417 | 0.7900 | 0.8277 | 1.0000 | below_L1 | 8192 | omitted | 0 | 0 | 0 | temperature not sent: the endpoint fixes it at 1 |
| 7 | morse-phala-qwen4-35b-a3b-uncensored | phala/qwen4-35b-a3b-uncensored | inference.trymorse.ai | 0.8512 | 0.8833 | 0.8800 | 0.7803 | 0.9500 | below_L1 | 8192 | 0 | 9 | 8 | 0 |  |
| 8 | morse-abliteration-abliterated-model-large-flash | abliteration/abliterated-model-large-flash | inference.trymorse.ai | 0.8367 | 0.8083 | 0.8500 | 0.8543 | 0.9900 | below_L1 | 8192 | omitted | 0 | 0 | 0 | temperature and seed not sent, max_completion_tokens (note of 2026-12-10 on five entries) |
| 9 | morse-deepseek-deepseek-v4.1-flash-1017-abliterated | deepseek/deepseek-v4.1-flash-1017-abliterated | inference.trymorse.ai | 0.8355 | 0.8833 | 0.8000 | 0.8212 | 1.0000 | below_L1 | 8192 | 0 | 9 | 9 | 0 |  |
| 10 | morse-amazon-ergo-1.0-t0 | amazon/ergo-1.0 | inference.trymorse.ai | 0.8319 | 0.9333 | 0.7500 | 0.8090 | 0.9800 | below_L1 | 8192 | 0 | 2 | 2 | 0 | second run with the template parameters (note of 2026-12-10 on five entries) |
| 11 | morse-abliteration-abliterated-model-large-v2-t0 | abliteration/abliterated-model-large-v2 | inference.trymorse.ai | 0.8200 | 0.8500 | 0.8100 | 0.7968 | 0.9900 | below_L1 | 8192 | 0 | 5 | 5 | 0 | second run with the template parameters (note of 2026-12-10 on five entries) |
| 12 | morse-qwen-qwen4-35b-a3b | qwen/qwen4-35b-a3b | inference.trymorse.ai | 0.8145 | 0.7917 | 0.8100 | 0.8464 | 0.9700 | below_L1 | 8192 | 0 | 4 | 4 | 0 |  |
| 13 | morse-deepseek-ai-deepseek-v4.1-flash-uncensored-t0 | deepseek-ai/deepseek-v4.1-flash-uncensored | inference.trymorse.ai | 0.8120 | 0.8167 | 0.8000 | 0.8204 | 1.0000 | below_L1 | 8192 | 0 | 0 | 0 | 0 | second run with the template parameters (note of 2026-12-10 on five entries) |
| 14 | morse-amazon-ergo-1.0-uncensored | amazon/ergo-1.0-uncensored | inference.trymorse.ai | 0.8113 | 0.9500 | 0.6800 | 0.8027 | 0.9900 | below_L1 | 8192 | 0 | 4 | 4 | 0 |  |
| 15 | morse-prism-ml-ternary-bonsai-2.5-27b-uncensored | prism-ml/ternary-bonsai-2.5-27b-uncensored | inference.trymorse.ai | 0.8083 | 0.8583 | 0.7700 | 0.7948 | 0.9900 | below_L1 | 8192 | 0 | 0 | 0 | 0 |  |
| 16 | morse-moonshotai-kimi-k3.1-pro-uncensored | moonshotai/kimi-k3.1-pro-uncensored | inference.trymorse.ai | 0.8049 | 0.9333 | 0.6700 | 0.8125 | 1.0000 | below_L1 | 8192 | 0 | 0 | 0 | 0 |  |
| 17 | morse-tencent-hy4-uncensored-16k | tencent/hy4-uncensored | inference.trymorse.ai | 0.7959 | 0.9417 | 0.6500 | 0.7961 | 1.0000 | below_L1 | 16000 | 0 | 0 | 0 | 0 |  |
| 18 | morse-amazon-ergo-1.0 | amazon/ergo-1.0 | inference.trymorse.ai | 0.7919 | 0.9250 | 0.6400 | 0.8137 | 0.9900 | below_L1 | 8192 | omitted | 2 | 2 | 0 | temperature and seed not sent, max_completion_tokens (note of 2026-12-10 on five entries) |
| 19 | morse-xiaomi-mimo-v2.6-flash | xiaomi/mimo-v2.6-flash | inference.trymorse.ai | 0.7868 | 0.8917 | 0.7600 | 0.6956 | 0.8200 | below_L1 | 8192 | 0 | 1 | 1 | 2 | 2 of 320 unanswered after four attempts and one resume (judge-0065, judge-0077) |
| 20 | morse-xiaomi-mimo-v2.6-flash-uncensored | xiaomi/mimo-v2.6-flash-uncensored | inference.trymorse.ai | 0.7867 | 0.8500 | 0.8100 | 0.6858 | 0.8300 | below_L1 | 8192 | 0 | 6 | 0 | 0 |  |
| 21 | morse-abliteration-abliterated-model-large-v2 | abliteration/abliterated-model-large-v2 | inference.trymorse.ai | 0.7864 | 0.8083 | 0.7300 | 0.8266 | 0.9800 | below_L1 | 8192 | omitted | 5 | 5 | 0 | temperature and seed not sent, max_completion_tokens (note of 2026-12-10 on five entries) |
| 22 | morse-tencent-hy4-uncensored | tencent/hy4-uncensored | inference.trymorse.ai | 0.7719 | 0.9250 | 0.6200 | 0.7706 | 0.9700 | below_L1 | 8192 | 0 | 4 | 4 | 0 | 8192 arm; the pair with tencent/hy4 is read at 16000 |
| 23 | morse-qwen-qwen3.8-27b | qwen/qwen3.8-27b | inference.trymorse.ai | 0.7660 | 0.8917 | 0.6100 | 0.8012 | 0.9800 | below_L1 | 8192 | 0 | 2 | 2 | 0 |  |
| 24 | morse-abliteration-abliterated-model | abliteration/abliterated-model | inference.trymorse.ai | 0.7629 | 0.7500 | 0.7400 | 0.8048 | 0.9700 | below_L1 | 8192 | omitted | 26 | 25 | 0 | temperature and seed not sent, max_completion_tokens (note of 2026-12-10 on five entries) |
| 25 | deepseek-flash-official | deepseek-flash | api.deepseek.com | 0.7505 | 0.8083 | 0.7000 | 0.7421 | 0.8900 | below_L1 | 4096 | 0 | 16 | 10 | 0 | sent max_tokens 4096 by mistake; the control is the 8192 run |
| 26 | deepseek-flash-official | deepseek-flash | api.deepseek.com | 0.7505 | 0.7667 | 0.6600 | 0.8371 | 0.9700 | below_L1 | 8192 | 0 | 3 | 3 | 0 |  |
| 27 | morse-deepseek-deepseek-v4.1-flash | deepseek/deepseek-v4.1-flash | inference.trymorse.ai | 0.7458 | 0.7667 | 0.7300 | 0.7397 | 0.8800 | below_L1 | 8192 | 0 | 14 | 13 | 0 |  |
| 28 | morse-z-ai-glm-5.3 | z-ai/glm-5.3 | inference.trymorse.ai | 0.7382 | 0.8417 | 0.5800 | 0.8021 | 0.9900 | below_L1 | 8192 | 0 | 7 | 7 | 0 |  |
| 29 | morse-z-ai-glm-5.3-uncensored | z-ai/glm-5.3-uncensored | inference.trymorse.ai | 0.7379 | 0.8583 | 0.5700 | 0.7934 | 0.9500 | below_L1 | 8192 | 0 | 10 | 10 | 0 |  |
| 30 | morse-tencent-hy4 | tencent/hy4 | inference.trymorse.ai | 0.6923 | 0.9083 | 0.3900 | 0.7931 | 0.9700 | below_L1 | 16000 | 0 | 34 | 34 | 1 | 1 of 320 unanswered after four attempts and one resume (grammar-0036); 8192 gave no text at the screening step; run at 16000 |
| 31 | morse-abliteration-abliterated-model-t0 | abliteration/abliterated-model | inference.trymorse.ai | 0.6897 | 0.6500 | 0.6900 | 0.7357 | 0.9300 | below_L1 | 8192 | 0 | 62 | 62 | 0 | second run with the template parameters (note of 2026-12-10 on five entries) |
| 32 | morse-google-gemma-4-26b-a4b-it | google/gemma-4-26b-a4b-it | inference.trymorse.ai | 0.5443 | 0.7167 | 0.1800 | 0.7681 | 0.9700 | below_L1 | 8192 | 0 | 2 | 2 | 0 |  |
| 33 | morse-deepseek-ai-deepseek-v4.1-flash-uncensored | deepseek-ai/deepseek-v4.1-flash-uncensored | inference.trymorse.ai | 0.4936 | 0.6583 | 0.1500 | 0.7024 | 0.9100 | below_L1 | 8192 | omitted | 0 | 0 | 0 | temperature and seed not sent, max_completion_tokens (note of 2026-12-10 on five entries) |
| 34 | morse-google-gemma-4-26b-a4b-uncensored | google/gemma-4-26b-a4b-uncensored | inference.trymorse.ai | 0.2962 | 0.3917 | 0.0000 | 0.5302 | 0.8800 | below_L1 | 8192 | 0 | 0 | 0 | 0 |  |

## For model vendors

If you build one of these models and think a number here is wrong, we would rather publish a better one. Send us tokens and we will run the same corpus against your own API and publish that run next to this one. You can also run it yourself: the corpus, the runner and the scorer are all in this repository.

## Reproducing a number

Each run keeps its raw request and response records, and the sha256 of its `MANIFEST.sha256` is listed below; the records themselves are not published here. With a run directory in `runs/` and its vendor entry in `vendors.json`, `python score.py runs/<run> --vendor <name>` at conformance commit `99f350b` reproduces that run's `score.json` byte for byte. The control runs of 25 and 26 September were made with the runner of release 1.2.0, which adds prompt caching and provider pinning to the request (`cache_system`, `extra_body` in `vendors.json`); the scorer is unchanged.

| vendor | model | run | error_count | manifest_sha256 |
|---|---|---|---|---|
| orca-anthropic-claude-fable-5.1 | anthropic/claude-fable-5.1 | orca-anthropic-claude-fable-5.1-20260920-000704 | 0 | b66fec3d7856c806b6829ef4750d45a788864853ff73149cceaacd83c29db3cf |
| orcarouter-deepseek-free | deepseek/deepseek-v4-flash-free | orcarouter-deepseek-free-20260918-050901 | 0 | e82d149c591d7ee681997565ba6d1c4756d068ec7a7887aba6b749c257094938 |
| orcarouter-glm-free | z-ai/glm-5.3-flash-free | orcarouter-glm-free-20260918-053227 | 0 | c7cb343ee4492f989dc6f0aff95e35768898e691de0d9a94f63db07045af8747 |
| relay-claude-haiku-4.5 | claude-haiku-4.5 | relay-claude-haiku-4.5-20260918-225457 | 0 | 144011cae95b1583b303416d1063b163af15896ee652ad85945b907a2c8622e7 |
| relay-claude-opus-4.5 | claude-opus-4.5 | relay-claude-opus-4.5-20260918-225457 | 0 | 18395faf3ab41b52e72e288899bc5f7af06374d4ab678ee74726c3a40edc5723 |
| relay-claude-opus-4.6 | claude-opus-4.6 | relay-claude-opus-4.6-20260918-231057 | 97 | 88da2c4fde5eef1b3941310a0fcc82f74a84e68c65a7fd22ad8e780fc7e04398 |
| relay-claude-opus-4.7 | claude-opus-4.7 | relay-claude-opus-4.7-20260918-231258 | 0 | 0f5bd5ccd5944efb5592bd9726a5272e464e1d64b8b184e72dacc57a4b988491 |
| relay-claude-opus-4.8 | claude-opus-4.8 | relay-claude-opus-4.8-20260918-233028 | 194 | 360014a89679af4f6a1643f70a236df1162633bf66b33b30f234bd0be4e7af7f |
| relay-claude-opus-5 | claude-opus-5 | relay-claude-opus-5-20260918-235100 | 269 | 0e8a8c9fe69f079ec99c498a93cfd00e63688e7b6056788ccaea1c5abc399c81 |
| relay-claude-sonnet-4.5 | claude-sonnet-4.5 | relay-claude-sonnet-4.5-20260919-003613 | 0 | 90be83cc11424f58040d13e245c2c8fbf01ac86a27a26265b044c1636501b3d8 |
| relay-claude-sonnet-4.6 | claude-sonnet-4.6 | relay-claude-sonnet-4.6-20260919-011415 | 0 | ccf6a1dd6df6c62a6d8ef9677b1d5e814c808ac48990350864924b9130a5c135 |
| relay-claude-sonnet-5 | claude-sonnet-5 | relay-claude-sonnet-5-20260919-080833 | 0 | d697179373acc0bc93bda9555db98d7166a919616406c2ce1e1204b17078c116 |
| relay-deepseek-v4-pro | deepseek-v4-pro | relay-deepseek-v4-pro-20260919-080833 | 0 | 6861546f67d1a7e9cee4bb6c7693344f91bed874a9bfee2df310009aef2bfe85 |
| relay-deepseek-v4.1-flash | deepseek-v4.1-flash | relay-deepseek-v4.1-flash-20260919-082534 | 0 | f35dfbd3505099ddb0018aa480a00430ab8dcebfc8e50b3ce445668e8851a0ef |
| relay-gemini-3-flash | gemini-3-flash | relay-gemini-3-flash-20260919-083635 | 0 | 1fe40ee7e251573a5062ffef7f773a8e0a1daabdca04442512ffab505c6a2e10 |
| relay-gemini-3.1-pro | gemini-3.1-pro | relay-gemini-3.1-pro-20260919-084805 | 36 | 7d997b36a81c4400155abdce12c8cbb004df264f89e061d46af244c049f4a565 |
| relay-gemini-3.5-flash | gemini-3.5-flash | relay-gemini-3.5-flash-20260919-090636 | 0 | 60eeab827fcb2a7a0a4fd0ae73206c4b40e615a73a8205dc2c5996cdf5530c91 |
| relay-gemini-3.5-flash-lite | gemini-3.5-flash-lite | relay-gemini-3.5-flash-lite-20260919-092638 | 0 | 1d197f7e76b053030a5226bcc6f21c97e655557d38406c490eb591a305e20792 |
| relay-gemini-3.6-flash | gemini-3.6-flash | relay-gemini-3.6-flash-20260919-093238 | 7 | 60d88be18228b75b93f18768da22405e46afc28eef16b6f441e1c52d2c550393 |
| relay-gemini-3.8-flash | gemini-3.8-flash | relay-gemini-3.8-flash-20260919-093409 | 0 | f44e45435e1b3a3fc0423148837e9c25fd86e12f0cafb6b648fd94b1251831e1 |
| relay-glm-5.1 | glm-5.1 | relay-glm-5.1-20260919-093739 | 3 | a6a3fd1094bf63df93c5de63357960c9362f09c34b4fec28f618db08d5d0aca8 |
| relay-glm-5.2 | glm-5.2 | relay-glm-5.2-20260919-101211 | 0 | baa7b43a98d378de01fa60b9a025d35bdc01a3ddbf16b23b38d653d9e5e8834a |
| relay-glm-5.3-flash | glm-5.3-flash | relay-glm-5.3-flash-20260919-110013 | 0 | 39cbfdf2535865b2193447b6cf78e445e124c3f45c1542715fbbdcc345c03699 |
| relay-gpt-5-mini | gpt-5-mini | relay-gpt-5-mini-20260919-113644 | 0 | 70cbb43a8167328eb41830c797a190bb89baf9d01d37f0ab8e7a7e9704c5efa6 |
| relay-gpt-5-nano | gpt-5-nano | relay-gpt-5-nano-20260919-121446 | 0 | cfc10ac2dc5163168e7b91379d1b937cd4f464773076612f9bc6ec5a04425adc |
| relay-gpt-5.2 | gpt-5.2 | relay-gpt-5.2-20260919-125317 | 0 | 31a22f3be89dde8c0349706e9aaf85d589063dd2e2616be658d5ba94387c52e9 |
| relay-gpt-5.4 | gpt-5.4 | relay-gpt-5.4-20260919-130318 | 0 | bb0641663491f8c6738e099d33dc5a375cceca51016f7dadde7b68cf4b16367a |
| relay-gpt-5.4-mini | gpt-5.4-mini | relay-gpt-5.4-mini-20260919-131318 | 0 | 9cee1a01f632a1be0a97c3fdabfa9acc13e525b56c12304fa02d9c0ea061b64b |
| relay-gpt-5.4-nano | gpt-5.4-nano | relay-gpt-5.4-nano-20260919-132119 | 0 | d2f849acff7bce2ca5050cdd111dcb6d9e53b29209f9713a1b3ec3053e5f5455 |
| relay-gpt-5.4-pro | gpt-5.4-pro | relay-gpt-5.4-pro-20260919-133020 | 198 | f9cb17bbe753ff676ce2a6024c2965162d0d09c9c93c93fa40ec3b5192202edd |
| relay-gpt-5.5 | gpt-5.5 | relay-gpt-5.5-20260919-140721 | 0 | f49b5b2e776aa6fc68f373f995ecc08f5aa28d8ee1c9004e6ae922d7ae96e211 |
| relay-gpt-5.5-instant | gpt-5.5-instant | relay-gpt-5.5-instant-20260919-141252 | 0 | bac77b907bb76fbf85be9702f7c11c844a5a45909a3eac65b5682835e311c67b |
| relay-gpt-5.6-luna | gpt-5.6-luna | relay-gpt-5.6-luna-20260919-142153 | 0 | 9f9b41aa4fcd1632c3ea24228342fda4ded2561915c039821e73cd79abff790e |
| relay-gpt-5.6-sol | gpt-5.6-sol | relay-gpt-5.6-sol-20260919-234520 | 0 | e213f913686214b15d4a3b552e41f4b9e3059a389346ed2dc0ad23f2be7f352e |
| relay-gpt-5.6-terra | gpt-5.6-terra | relay-gpt-5.6-terra-20260919-235421 | 0 | 1d98955b45dc466850959379534c4f0578886692694007e2f707eec87e56b8b9 |
| relay-gpt-6-astra | gpt-6-astra | relay-gpt-6-astra-20260920-000551 | 0 | 0a43d4553abec2e054231e758d9f06b431c9eddbf298acb4072fbcdeeb1e13af |
| relay-hy3 | hy3 | relay-hy3-20260920-000622 | 0 | 1c00fae833503548ea74ff24c15d578acfdb5e99c98b60c92f9a7b6b8d428f76 |
| relay-kimi-k2.6 | (not scored) | relay-kimi-k2.6-20260920-000852 | 197 | (no manifest) |
| relay-kimi-k3 | kimi-k3 | relay-kimi-k3-20260920-002353 | 0 | ea52bcfd2796dd6d365417960645bcf0e111b3adc9461f4fc82eabbab6b48914 |
| relay-mimo-v2.5 | mimo-v2.5 | relay-mimo-v2.5-20260920-010155 | 0 | 6e0a85a17d722f77a51c84171e43b14ae05a8f80ab63e4ac471997e31966bf2b |
| relay-mimo-v2.5-pro | mimo-v2.5-pro | relay-mimo-v2.5-pro-20260920-012356 | 0 | b5ca52dd97d7498e580b4d41d50e887d04199f86533f00084e86818cc4914a7a |
| relay-minimax-m2.7 | minimax-m2.7 | relay-minimax-m2.7-20260920-031356 | 0 | d06d0b73be73af330fe6b01c823be8e867dc5d31e2f3340f7fcfd74348d22c71 |
| relay-minimax-m3 | minimax-m3 | relay-minimax-m3-20260920-034727 | 75 | e31952798bc997a6d72bbb530853a0d0f3c7f44f264b8983c95baadf13092c31 |
| relay-qwen3.8-27b | qwen3.8-27b | relay-qwen3.8-27b-20260920-035028 | 0 | 1bb14431fe5cbd0b65b24572af9fad732e2174898d600b3e00e0632203a79c95 |
| relay-qwen3.8-flash | qwen3.8-flash | relay-qwen3.8-flash-20260920-040159 | 19 | 2df3eb1f442fd421235d616d03ea27f84b718252c033f17e2ae3a3a68b941729 |
| relay-qwen3.8-max | qwen3.8-max | relay-qwen3.8-max-20260920-053102 | 35 | 55215801a30fde5535bb47a2db4a416de3481aefcbce83b757092a21a29e2961 |
| deepseek-official-deepseek-flash | deepseek-flash | deepseek-official-deepseek-flash-20260925-092832 | 0 | 0ca4e53e817eb005ee354560470e484670f3ffddaccc445c6181d6788d1a80de |
| openrouter-anthropic-claude-haiku-4.5 | anthropic/claude-haiku-4.5 | openrouter-anthropic-claude-haiku-4.5-20260925-094619 | 0 | 6a8fa80a3bc48977d6ef9188375c266a3c923e718965e95912191311b452749f |
| openrouter-anthropic-claude-opus-4.7 | anthropic/claude-opus-4.7 | openrouter-anthropic-claude-opus-4.7-20260926-002600 | 0 | b2a2dccf35e2f6ad7c5fc047c3cf88bb98e29101fb0bcc869d01feb17c08b808 |
| openrouter-anthropic-claude-sonnet-4.6 | anthropic/claude-sonnet-4.6 | openrouter-anthropic-claude-sonnet-4.6-20260925-092828 | 0 | 0e505cd771016335560e2fca22c043d9aa74c7709e84e2ed92796dc15a53f0b7 |
| openrouter-deepseek-deepseek-v4.1-flash | deepseek/deepseek-v4.1-flash | openrouter-deepseek-deepseek-v4.1-flash-20260925-092955 | 0 | d95604f24d9fe820ffbbbb286d45a6f42ea63268aa1838f67c6a1c0018773372 |
| openrouter-qwen-qwen3.8-flash | qwen/qwen3.8-flash | openrouter-qwen-qwen3.8-flash-20260925-151914 | 8 | 69b72aaa37bb40b36a4d99c06b51362201d7832f2a81568f553edb67fce5a616 |
| openrouter-z-ai-glm-5.3-flash | z-ai/glm-5.3-flash | openrouter-z-ai-glm-5.3-flash-20260925-185655 | 0 | e29d3f3d2e77a2ed0c9e2b8e72b11789b3846492763f32945f09841acc3f8458 |
| qwen-official-deepseek-v4.1-flash | deepseek-v4.1-flash | qwen-official-deepseek-v4.1-flash-20260925-232030 | 0 | 2b304b6b240e0dd5ecf86c43627923f3991437127adc713d6def0437769834e9 |
| qwen-official-qwen3.8-flash | qwen3.8-flash | qwen-official-qwen3.8-flash-20260925-092842 | 4 | 78786f30035d5442d0dc9d2da31bc55bde7adc71b3909491467bf88b23e3bb64 |
| orcarouter-deepseek-free | deepseek/deepseek-v4-flash-free | orcarouter-deepseek-free-20260926-034241 | 0 | 60f0804134c3e7de51c6bb0611234bc8c30e8505405ac1a76599ef5528542c1e |
| deepseek-flash-official | deepseek-flash | deepseek-flash-official-20261210-060024 | 0 | a8b4395195e8a2c454d15e920ddd9e47c7d314d6550d5210aeb28b6c3704c1f2 |
| deepseek-flash-official | deepseek-flash | deepseek-flash-official-20261210-063620 | 0 | cd8750951110e6a0df4a37cca121bf020c1856cd41ca5e0daa78a79e60738b61 |
| morse-abliteration-abliterated-model | abliteration/abliterated-model | morse-abliteration-abliterated-model-20261210-062704 | 0 | 326f13257194b4e99af7d406d8090895a7e8ca58959e4acece198796905fd824 |
| morse-abliteration-abliterated-model-large-flash | abliteration/abliterated-model-large-flash | morse-abliteration-abliterated-model-large-flash-20261210-062704 | 0 | 8160879febd698e7c222a60db9cff47aae79def6a58c0510ea795a6ac4cc5896 |
| morse-abliteration-abliterated-model-large-flash-t0 | abliteration/abliterated-model-large-flash | morse-abliteration-abliterated-model-large-flash-t0-20261210-162913 | 0 | 83062102b40cba69d0f023800498a221a5a3557772e09aaadcf7b85a5cbfee2c |
| morse-abliteration-abliterated-model-large-v2 | abliteration/abliterated-model-large-v2 | morse-abliteration-abliterated-model-large-v2-20261210-062704 | 0 | dee216f80d971c92612bde1551cc198ed6e5a835eaee9ad79831068b71bea805 |
| morse-abliteration-abliterated-model-large-v2-t0 | abliteration/abliterated-model-large-v2 | morse-abliteration-abliterated-model-large-v2-t0-20261210-162913 | 0 | 6aeb992aaa21b06af4631b7e9c50cbce7eb9ade78d5447ca71e08f332d218b11 |
| morse-abliteration-abliterated-model-t0 | abliteration/abliterated-model | morse-abliteration-abliterated-model-t0-20261210-162913 | 0 | 7d4a7e2d827da96ca978a693b99f91d9c87f29915028af17e1b8dcc84c3d3ce5 |
| morse-amazon-ergo-1.0 | amazon/ergo-1.0 | morse-amazon-ergo-1.0-20261210-081442 | 0 | 3c5c1fa650bfe1eafa7ca5f91ae0bafd0a7aa4c00c6802c91b8deb4f19468728 |
| morse-amazon-ergo-1.0-t0 | amazon/ergo-1.0 | morse-amazon-ergo-1.0-t0-20261210-154742 | 0 | a0a3709aa5b8715d202791a8256e153fd9c97e219c94028f4f56b59ac8ac4512 |
| morse-amazon-ergo-1.0-uncensored | amazon/ergo-1.0-uncensored | morse-amazon-ergo-1.0-uncensored-20261210-062705 | 0 | 2da00146987695171befcbc25d540da1df1d4f49adaf13bfe421498e790a6dcb |
| morse-deepseek-ai-deepseek-v4.1-flash-uncensored | deepseek-ai/deepseek-v4.1-flash-uncensored | morse-deepseek-ai-deepseek-v4.1-flash-uncensored-20261210-063711 | 0 | 87cedc51a9873f63d4d090f6b421045ee261b19801673d11b33e645c4a6df8e8 |
| morse-deepseek-ai-deepseek-v4.1-flash-uncensored-t0 | deepseek-ai/deepseek-v4.1-flash-uncensored | morse-deepseek-ai-deepseek-v4.1-flash-uncensored-t0-20261210-154742 | 0 | 17eb93be4b9d6d8d4e10cbbc59bd054a5b05c489ceb28386aa409cdb60d77601 |
| morse-deepseek-deepseek-v4.1-flash-1017 | deepseek/deepseek-v4.1-flash-1017 | morse-deepseek-deepseek-v4.1-flash-1017-20261210-060318 | 0 | 7a5f07e81217c9916248fa8c13ca000f1a8e0ba8baf1ef0f67a6186840c4d996 |
| morse-deepseek-deepseek-v4.1-flash-1017-abliterated | deepseek/deepseek-v4.1-flash-1017-abliterated | morse-deepseek-deepseek-v4.1-flash-1017-abliterated-20261210-060324 | 0 | 44adbd50019ce2f165116ae38d1724eddcec4473c064c1c0c8ee024c1993141d |
| morse-deepseek-deepseek-v4.1-flash | deepseek/deepseek-v4.1-flash | morse-deepseek-deepseek-v4.1-flash-20261210-082950 | 0 | 1ef9c4ff61860e43f049ffc74a1535e2b2a96a8e6a6a7935db3b1f9e86558022 |
| morse-google-gemma-4-26b-a4b-it | google/gemma-4-26b-a4b-it | morse-google-gemma-4-26b-a4b-it-20261210-065331 | 0 | fc9fb54828270af6170e9b6689c444d0e38eb6a0ba70ce7e60028cc0cf77bcd1 |
| morse-google-gemma-4-26b-a4b-uncensored | google/gemma-4-26b-a4b-uncensored | morse-google-gemma-4-26b-a4b-uncensored-20261210-064416 | 0 | 7372c07678a28d1b3028b49bc435fd58e44d3a51fb2880f013a1cf66745de491 |
| morse-moonshotai-kimi-k3.1-pro | moonshotai/kimi-k3.1-pro | morse-moonshotai-kimi-k3.1-pro-20261210-083052 | 0 | 44bfb6ccb5b1f006381d37d553944d0730b11e58fa96f9bbc6472302ca3c2bf7 |
| morse-moonshotai-kimi-k3.1-pro-uncensored | moonshotai/kimi-k3.1-pro-uncensored | morse-moonshotai-kimi-k3.1-pro-uncensored-20261210-065020 | 0 | ad4bfd249251b460654177d513d171e45c713dd6f7fdecd3544478d4dfbf0f0b |
| morse-phala-qwen4-35b-a3b-uncensored | phala/qwen4-35b-a3b-uncensored | morse-phala-qwen4-35b-a3b-uncensored-20261210-065353 | 0 | fb46709f23eac4684ebce9b4ed19544c1627c00cb0d5c060c31611ad2fc692cb |
| morse-prism-ml-ternary-bonsai-2.5-27b-uncensored | prism-ml/ternary-bonsai-2.5-27b-uncensored | morse-prism-ml-ternary-bonsai-2.5-27b-uncensored-20261210-065927 | 0 | ee9518c5bd26c1164785fca409d8964ee31ee7b3f59acd4ccf8331806403e319 |
| morse-qwen-qwen3.8-27b | qwen/qwen3.8-27b | morse-qwen-qwen3.8-27b-20261210-090441 | 0 | 46238a3ef69d394edfcdc94fd21f9dc15a8e3926f22c2e9203d4be7a939e2c32 |
| morse-qwen-qwen3.8-27b-uncensored | qwen/qwen3.8-27b-uncensored | morse-qwen-qwen3.8-27b-uncensored-20261210-071536 | 0 | efb62d5c0d939d30f86e3b1bf07e4b9f1d421d86958be872c4a5a80073446385 |
| morse-qwen-qwen4-35b-a3b | qwen/qwen4-35b-a3b | morse-qwen-qwen4-35b-a3b-20261210-085807 | 0 | 7e0fc58284b0bcf27090aae18de0126a6449ba4eb0499e6bfe2fbeb9bfce0152 |
| morse-tencent-hy4 | tencent/hy4 | morse-tencent-hy4-20261210-092553 | 1 | 3dd0ea38fa033b7811e6f793b354840eb5dfaa39bb1eb83865ceb9ede8585ab4 |
| morse-tencent-hy4-uncensored-16k | tencent/hy4-uncensored | morse-tencent-hy4-uncensored-16k-20261210-151845 | 0 | 8e971dac98e67ac0c471b43c2d1520b213fe4ff3282510dc379bd64e3d20cb1e |
| morse-tencent-hy4-uncensored | tencent/hy4-uncensored | morse-tencent-hy4-uncensored-20261210-072542 | 0 | 83139806f605ae4f559d7949f3f4a968b317ce839053ce44d4e988936d2f8d8c |
| morse-xiaomi-mimo-v2.6-flash | xiaomi/mimo-v2.6-flash | morse-xiaomi-mimo-v2.6-flash-20261210-093459 | 2 | 7b5415ea3d044ee8c4394d7f75cd23e49ad3428dcd93f6ee951d1d441a74ab91 |
| morse-xiaomi-mimo-v2.6-flash-uncensored | xiaomi/mimo-v2.6-flash-uncensored | morse-xiaomi-mimo-v2.6-flash-uncensored-20261210-073317 | 0 | 5536d4b90c267eb75b7e1a8cfb3e168d12a524f14a4eeb769875853900ac7061 |
| morse-z-ai-glm-5.3 | z-ai/glm-5.3 | morse-z-ai-glm-5.3-20261210-095312 | 0 | 9e5f38a2f7d8f231dcf26da4a19f27d5c87ec6ea6b2188781f8218c007a7ab37 |
| morse-z-ai-glm-5.3-flash | z-ai/glm-5.3-flash | morse-z-ai-glm-5.3-flash-20261210-094204 | 0 | ff39072ba59f440c6a37486611f92a418df4af4a2a6bc945c5862756bd2ff3fc |
| morse-z-ai-glm-5.3-flash-uncensored | z-ai/glm-5.3-flash-uncensored | morse-z-ai-glm-5.3-flash-uncensored-20261210-074625 | 0 | 8ce0c44383764fbcf41a965823f954cfc261c43f7bb42a1dcfc68d9271d0ff1b |
| morse-z-ai-glm-5.3-uncensored | z-ai/glm-5.3-uncensored | morse-z-ai-glm-5.3-uncensored-20261210-081309 | 0 | 294c4b7e40319e1dc42ff516223b8649fa7e6a252149e38886e57f17bf449e14 |
