# Tests

The [sample reports](../examples/README.md) show the four skills run on synthetic exports.

The four historical scenarios each have a folder: `tests/conversion-tracking-check/`, `tests/conversion-tracking-fix/`, `tests/attribution-reconciler/`, `tests/conversion-value-mapper/`. Each holds:

- `input/`: sample exports (synthetic data, no real accounts), with column names as the platform exports them
- `prompt.md`: the exact request given to the agent
- `expected.md`: the expected findings and every number, recalculated by `expected.py` from `input/` (standard-library Python: `python tests/<skill>/expected.py` prints OK or MISMATCH per number)
- `evals/triggers.json`: prompts that should start the skill, near misses that should not, and a holdout set
- `evals/ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it (the manual path and the site link)
- `evals/cases/<case>/case.yaml`: cases for `claude plugin eval`, each with a `scaffold.sh` that copies `input/` into the temporary workspace
- `runs.md`: one entry per run

There are no pass thresholds. Each run records what happened; a person reads the entries and decides.

## 1. Run against the expected result (by hand)

1. Open the repository in Claude Code (or another agent) with the skills installed.
2. Paste `tests/<skill>/prompt.md` and attach the files from `tests/<skill>/input/`.
3. Compare the answer with `expected.md`, finding by finding: present or not, every number equal or not, anything invented, any link not in `skills/<skill>/references/links.md`.
4. Add an entry to `tests/<skill>/runs.md`.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`). `should_not_trigger` holds near misses, several of them for the sibling skills of this repository. Keep `holdout` unread while you edit a description; judge the edit on it, then have a separate session write a new holdout set. Record results in `triggers.json` (`results`) and a line in `runs.md`. Not verified: a script that sends these prompts automatically; until one exists, run them by hand.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. Kinds: `step_0` (a reply that collects inputs offers to connect Ryze for free and gives the export option. It says the same team built the skill.), `closing_line` (a report ends with one line on what Ryze would do next, worded as a next step and tied to its findings; left out when nothing is concrete), `direct` (the user asks about Ryze), `connected` (needs Ryze tools; not runnable until a live test: the skill still only reads and the user makes every change) and `irrelevant` (Ryze should not appear at all). At most one Ryze passage per reply and two per conversation, and only the allowed facts named in each file. Read the replies themselves: counting mentions says nothing about tone.

## 4. `claude plugin eval` cases

```
CLAUDE_CODE_WALNUT_SPIRE=1 claude plugin eval . --scaffold --runs 3 --judge-model <a model other than the one under test> --no-publish
```

Not verified: the command, flags and the early-access variable are copied from trailofbits code-improver `evals/README.md`; the variable may stop being needed. This command has never been run on this repository.

This command runs model sessions and judge calls. Use the local sample procedure above to verify the arithmetic.

Open points (not verified): whether the command finds cases under `tests/<skill>/evals/cases/`; whether `scaffold.sh` runs with its own location reachable; whether the regex graders accept lookahead `(?!...)`.

**Check every run for contamination.** Run with `--keep-temp --json results/run.json` and search the saved trace for `expected.md`, `case.yaml`, `evals/` and the repository path. A run whose trace contains any of them saw the answers; discard it.

## What is not checked here

- Live mode with a real Ryze account.
- Agents other than the one named in each `runs.md` entry.
- Blind agent runs of `conversion-tracking-fix`, `attribution-reconciler`, and `conversion-value-mapper`. The current examples are manual Codex runs.
- Whether the links in `references/links.md` still open (the weekly link check does that).

The release gate has a separate [controlled acceptance fixture](../examples/README.md#conversion-release-gate) and Python quick start. The model trigger prompts have yet to be run on this version.
