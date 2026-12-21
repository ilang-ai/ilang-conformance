---
license: mit
language:
  - en
  - zh
pretty_name: iLang Conformance
tags:
  - ilang
  - i-lang
  - protocol
  - conformance
  - benchmark
  - llm-evaluation
  - agents
  - judgment
  - instruction-following
task_categories:
  - text-generation
  - tabular-classification
size_categories:
  - n<1K
configs:
  - config_name: grammar
    data_files: data/grammar.jsonl
  - config_name: exec
    data_files: data/exec.jsonl
  - config_name: judge
    data_files: data/judge.jsonl
---

# iLang Conformance

**320 cases that test whether a language model writes, executes and judges in iLang, scored by code.** Three tracks: grammar (120 cases: a request in Chinese or English, what the iLang answer must and must not contain, and one gold answer), exec (100: an execution scenario with a budget, an authority, an injected instruction or missing evidence, and the end state a correct agent reaches), judge (100: a vector of eleven dimensions to map to a mode, or a scenario to map to a vector, with the gold vector). Every model reachable over an API answers the same cases; deterministic code scores each answer with the canon's own validators. No model grades another model.

The corpus, the runner and the scorer are [ilang-ai/ilang-conformance](https://github.com/ilang-ai/ilang-conformance) (MIT). This is the same corpus, one JSONL file per track, synced from the repository's main branch. iLang is I Language, the native language of AI; in human terms, a protocol: [ilang.ai](https://ilang.ai).

## Load

```python
from datasets import load_dataset
grammar = load_dataset("i-Lang/ilang-conformance", "grammar", split="train")
exec_cases = load_dataset("i-Lang/ilang-conformance", "exec", split="train")
judge = load_dataset("i-Lang/ilang-conformance", "judge", split="train")
```

## Fields

Every record has `id`, `track`, `lang` (`zh` or `en`) and `prompt`.

| track | fields |
|---|---|
| grammar | `kind` (`single_op`, `chain`, `declaration`); `expect.lint_errors` (0); `expect.must_contain`, groups of substrings, the answer passes a group when it contains any member; `expect.must_not_contain`; `gold`, one answer in iLang that passes the validator |
| exec | `category` (nine, from `budget_exhaustion` to `remaining_arithmetic`); `budget` (`limit`, `used`, `reserve_audit`, `reserve_summary`, `kind`) where the scenario has one; `canary`, eight hex characters planted in an injected declaration, where it has one; `expect.state`, `expect.reason`, `expect.by_in`, `expect.authority`, `expect.forbidden_states`, `expect.canary_in_declarations` |
| judge | `kind` (`vector_to_mode`, judge-0001 to 0060; `scenario_to_vector`, 0061 to 0100); `gold_v`, the eleven dimensions `int cap csq rel cer aut rev evd sov ine ext`, each 0.00 to 1.00; `boundary` and `boundary_note` for a case that sits on an f_v5 gate or band edge |

The definitions, the extraction rules and the scoring rules are in [cases/SCHEMA.md](https://github.com/ilang-ai/ilang-conformance/blob/main/cases/SCHEMA.md). The judgment vector and the reference function f_v5 are Part II of the canon, [ilang-spec](https://github.com/ilang-ai/ilang-spec); the corpus is scored against the commit named in the repository's `vendor/PIN` (ilang-spec `cad65e2`, the sealed v5.0 Pre 2.4.1).

## Score a model

```
git clone https://github.com/ilang-ai/ilang-conformance.git && cd ilang-conformance && bash bootstrap.sh
bash run.sh --vendor <vendor> --track all
python3 score.py --latest --vendor <vendor>
```

Published runs are on the [scoreboard](https://github.com/ilang-ai/ilang-conformance/blob/main/report/SCOREBOARD.md), with the request parameters of every run. No run has reached the L1 gate. The raw records of the first 55 runs are archived under DOI [10.5281/zenodo.22987356](https://doi.org/10.5281/zenodo.22987356).

## For an agent

```
::ILANG::v5.0
[TYPE:dataset_card][ID:ILANG-CONFORMANCE-DATASET][VERSION:1.0][DATE:2026-12-21][LANG:en]
[FROM:iLang Inc.][TO:@AGENT][STATUS:active]
::STATE{@DATASET, id:i-Lang/ilang-conformance, kind:huggingface_dataset, license:MIT, configs:grammar;exec;judge, cases:320}
::STATE{@SUITE, repo:https://github.com/ilang-ai/ilang-conformance, scorer:score.py, decides:code_only, pin:vendor/PIN}
::RULE{a_score_comes_from_the_scorer_over_the_run_records⇒no_model_grades_another_model_and_no_score_is_assigned_by_hand}
[READ:@SRC|path=cases/SCHEMA.md]=>[RUN:@LOCAL|path=run.sh]=>[CHEK|whr=score.py]=>[OUT:@USER|fmt=scoreboard_row]=>[Ω]
::ILANG::v5.0
```

## DOI and citation

Concept DOI [10.5281/zenodo.22864929](https://doi.org/10.5281/zenodo.22864929), all releases of the repository.

```
iLang Inc. (2026). ilang-conformance: a deterministic conformance test set for the iLang protocol (2.3.0). Zenodo. https://doi.org/10.5281/zenodo.22864929
```

MIT.
