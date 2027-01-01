---
name: game-qa
description: Test a playable game, room, level, mechanic or release build for gameplay, visual, animation, audio, accessibility, persistence and performance regressions. Use for game polish, playtesting, reported defects, milestone reviews and release readiness. Skip for standalone concept design, music composition or artwork creation without a playable integration.
---

# Game QA

Start from the player's experience. Identify the build, intended experience, relevant platforms and what would make the feature fail. For a specific defect, reproduce it first and cover adjacent behaviour. For a milestone, follow the entire player journey and exercise each applicable area below. Respect the requested mode of work. A review request alone does not authorize changing or publishing the product.

## Establish a reproducible baseline

1. Read project instructions, build commands, known issues, past regression cases and any user captures. Record revision, local changes, engine, renderer, hardware, window and input mode. Keep evidence from different builds separate.
2. Give tests an isolated save directory or profile. Verify it is active before testing reset, replay, migration or corruption. Keep player data, private media and credentials out of shareable reports.
3. Run the normal entry point and a packaged build when available. Verify the expected revision actually launches. Watch logs throughout startup, play and shutdown. A passing script can coexist with renderer errors, leaked resources or a watchdog timeout.
4. List reachable player states and their exits. Include setup, actions, expected visible and audible outcome, persisted changes, recovery and evidence. Cover one normal route at real speed before using shortcuts for breadth.

## Match evidence to risk

- **Gameplay and controls.** Follow [player journeys](references/journeys.md) for branches, puzzle order, wrong actions, state restoration, layout and input. Keep one complete route through the real UI. Also test logic directly for exhaustive state coverage.
- **Location identity and navigation.** For games with multiple places, [compare scenes together](references/visual.md#distinguishing-places) before approving new art and again in play. With labels hidden, can a reviewer tell when they have travelled, which areas belong together and what distinguishes each space? Check whether unrelated interiors all suggest one familiar place. Also compare rooms with the same function across places. Record mistaken identifications and retest the confusing pairs after revisions.
- **Animation and presentation.** Use [visual review](references/visual.md) for sampled poses, real-time motion, contacts, occlusion, camera framing, UI and dialogue. Inspect the final composite. Correct joint coordinates alone cannot catch a duplicate limb painted into a background.
- **Accessibility.** [Check barriers and equivalent ways to play](references/accessibility.md) across scenes and shared screens. Verify actual text growth, access to meaningful cues and recovery using each supported input method.
- **Languages.** When a game offers translated text, [check language changes](references/journeys.md#switching-subtitle-languages) during play and after loading a save. Report coverage separately for text, voice and interface.
- **Sound.** Use [audio review](references/audio.md) for adaptive transitions, voice sync, effects, listening and measurements. Capture the engine mix. A cue flag can pass while the output is silent.
- **Runtime and distribution.** Use [runtime checks](references/runtime.md) for pacing, resource growth, release packaging and handoff. Separate offline frame capture from wall-clock tests.
- **Godot projects.** Adapt [Godot recipes](references/godot.md) to the installed version, project and target. Use the same evidence standards in other engines.

## Close the loop

For each finding record the symptom, reproduction, expected behaviour, impact and exact build. Prioritize crashes, progression loss, corrupted saves, inaccessible required actions and serious audiovisual faults. Treat visible defects reported by the player as evidence even when every automated check is green.

When authorized to fix, make the smallest durable correction at the source. Pair a logic check with an independent check of the player-visible result. Demonstrate the check fails on the original defect and passes on the correction where feasible. Confirm a clean control still passes. Retest adjacent states, interruption and replay. Re-export and repeat affected checks on the actual deliverable.

Use the [evidence and maintenance guide](references/evidence.md) to report what passed, failed, remains unverified or was excluded. Preserve useful evidence and scripts. Remove only session-owned, idle, reproducible artifacts. Carry forward each confirmed regression in the project's own QA record. Promote a general lesson to the living skill when maintaining it is in scope.
