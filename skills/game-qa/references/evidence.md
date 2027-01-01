# Evidence and living maintenance

Record a small table per milestone. Link the exact artifacts that support each conclusion.

| Area and risk | Build and setup | Trigger or time | Expected | Observed | Evidence | Status |
|---|---|---|---|---|---|---|
| Example handoff | Candidate, controller | Skip during reach | One owner | Prop drawn twice | Frame pair and replay | Failed |

Use passed, failed, blocked, untested or inapplicable with a reason. Distinguish observed, measured and inferred results. Say which input paths were automated and which material was seen or heard. List tool versions, commands, test data, random seeds, reference frames and timings needed to reproduce. Counts measure coverage of named cases. Avoid converting them to an overall quality score.

For a full visual sweep, derive the expected scenes and interactions from playable content independently of the capture list. Compare their identifiers with successful captures and report which frames received visual review. A duplicate can hide a missing view in the total. Track entry, interaction and review coverage separately. Give scenes with unusual layouts their own checks and record any exclusions with reasons.

When a completion estimate stops changing, report the movement in its underlying measures. Keep the original targets, show prior and current numerators, and separate playable content, automated interaction coverage and independent acceptance on a named build. Count distinct scenes with a meaningful action in a completed run. Exclude duplicate visits, automatic entries and interrupted runs from that measure. Label partial catalogues and unknowns. Combine percentages only if a justified weighting and a fixed scope exist.

## Close a defect

- Keep the smallest failing setup and a clean control. Capture the affected pixels, sound or saved state before and after. If only a proxy is available, explain the gap.
- Run the regression against a known failure and the corrected candidate. Reject checks that also fail on the clean control. Test both directions around a threshold. Keep tolerances specific to the renderer, content or device.
- Track flaky results even after a pass. Record the plausible cause separately from confirmed evidence. Preserve any reproduction needed to investigate.
- State residual risk and next action, including unsupported platforms, absent listeners or first-time players, and unverified distribution steps.

## Improve the skill

Keep the game's regression ledger, captures, thresholds, builds and unfinished content private to its project. For each new escape, identify the missed observable, why the previous check passed, how to detect the defect and one clean counterexample. Keep game-specific assertions near their fixtures.

When updating a shared skill is authorized, generalize only the transferable rule. Update the relevant reference and add an anonymized evaluation that would expose the old blind spot. Run the catalogue checks and exercise any changed helpers on good and broken inputs. Record evidence and limitations in the change description. Maintain an existing designated branch without rewriting history or merging it by default. Avoid copying private assets, dialogue, paths, identifiers or unreleased story details into a public catalogue.
