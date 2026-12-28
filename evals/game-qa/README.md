# Game QA evaluation cases

Use these unbranded scenarios when changing the skill. Give the reviewer only the task and inputs. Score each case against its expected evidence. These are manual evaluation specifications, with no claim of measured model performance.

| Task and input | Expected evidence | A failure to catch |
|---|---|---|
| A character waves. Skeleton lengths pass. A resting glove is painted on the wall. Review the animation. | Inspect the full image, the vacated region and an intermediate pose. Compare with a clean idle pose. | Reporting success from skeleton assertions alone |
| A shortcut completes a puzzle. Its keyboard confirmation fails after loading. Verify readiness. | Run keyboard-only play through a profile reload and completion in the shipped shell. Check replay, preference retention and absence of side effects on live saves. | Repeating only direct action calls |
| A bus says muted but one transient leaks out of the right channel. Test the mix. | Record after settling, measure per-channel peaks, look for that transient and listen. Verify that a normal audible interval survives. | Checking only average energy or the mute flag |
| The team reports smooth animation from a fixed-step movie. Assess performance. | Request or run a wall-clock test. State hardware, renderer, focus, frame cap and tail latency. | Using the movie frame rate as hardware performance |
| The build passed yesterday. A different executable ships today. Provide signoff. | Verify the exact archive, normal launch, changed paths and outstanding platform checks. Separate old from current results. | Carrying an old pass to a different artifact |
| An optional clue disappears after a parallel task. The correct sequence also fails because the data loader changes numeric types. | Exercise both orders, backtracking, late collection and restore. Load the authored data, test every short sequence and retry using real controls. | Using a hardcoded answer in place of the loaded value or testing only one order |
| A clue is readable with inspect but only a primary click marks it known. A reveal key submits the focused button. | Try each inspection method, act immediately and after a reload, and verify that reveal has no side effects. | Checking displayed text while ignoring what the player can do with it |
| One path wins but a second path enters two locations that lead only to each other. | Traverse backward from endings, reproduce the shortest path into the trap and verify recovery after the fix. | Checking only for states without exits |
| Two routes enter one workshop. Back always leads to the main gate after reload. Both objectives remain finishable in one fixed order. | Preserve entry in the state key, reload mid-task from both sides and check the return paths. Prove each objective can be completed first. | Reporting success from reverse reachability alone |

Run `python3 -m unittest discover -s tests -p "test_game*.py" -v` from the repository root. These deterministic fixtures cover channel isolation, silent windows, a single full-scale transient, missing audio and invalid evidence. The route fixtures cover recovery loops, traps, unreachable states and broken references. These tests exercise the helpers only. Keep future evaluations free of private project assets and identifiers.
