# Godot 4 examples

Identify the installed executable and matching export templates. Read the project settings, presets, scene entry point and test scripts. The commands below are patterns. Replace names with real paths and inspect the scripts for writes before running.

```sh
godot --version
godot --headless --import
godot --headless --script tests/logic.gd
godot --resolution 1440x810 --script tests/window.gd
godot --resolution 1280x720 --fixed-fps 30 --write-movie "$capture" --script tests/route.gd
godot --headless --export-release "$preset" "$target"
```

- If accelerated headless playback alone reports audio resources at exit, identify the resource types with verbose logging. Compare the same test at normal speed. Stop scheduling new sounds, stop the players and allow the mixer to finish using a bounded wall-clock interval while yielding frames. A simulation timer may expire before the next real mix. Repeat both runs and check shutdown logs.
- Make SceneTree test drivers finish with an explicit count and a nonzero exit on mismatch. Use a watchdog and require a completion marker. Inspect both output streams for parse, rendering, audio and teardown errors.
- In a shared test driver, require a distinct end marker from the deepest awaited route after its final state assertion. An inner coroutine can abort while the outer driver still reports zero failures. Regression-test the log reader with a clean outer summary alone, a duplicated inner marker, and a script error followed by both success messages.
- A replaced control can still receive a signal until Godot frees it at the end of the frame. To test that interval, keep the old control, cause the rebuild, verify the replacement has a different identity and emit the old signal before yielding. Assert that only the first action took effect. After a frame, verify disposal and exercise the replacement. If the control is already gone, test delayed delivery through the real queue or a captured callback with its original identity. Calling a freed object only tests the driver. Place a completion check after the last awaited action and reject script errors even when the outer runner prints success.
- Run the normal shell as well as any isolated scene harness. Use a test-only profile set before adding the scene to the tree. Confirm that deferred callbacks and scene reloads keep the isolated profile. Do not allow fixtures to fall back to player saves.
- Before rounding input to pixels, log the effective viewport size and transform. A headless display can keep a tiny dummy viewport despite a requested resolution. If the dummy scale changes which object receives a rounded click, preserve the failure and compare it with a real window. Use explicit target transforms for headless geometry tests and label those results as simulated. Repeat in rendered windows using the actual transform and offsets.
- Send input through the viewport using its actual transform. Distinguish direct handler calls from dispatched events. Wait for destination, state or completion signals with a timeout. For gameplay waits, use a simulation timer sized for the entire sequence. A fixed number of frames allows half as much dialogue at twice the frame rate. Keep a separate wall-clock watchdog for a stopped process. Run the same long sequence at capture speed and at the shipping frame cap. Capture after RenderingServer.frame_post_draw. A headless renderer cannot validate final pixels or an audible mix.
- Pin animation phase and random seed for diagnostic images. Preserve camera, scale, sprite transforms and all occluders. Sample segments just before and after cutoff values, especially thin polygons. Recheck real-time reversals at variable delta.
- Inspect loaded streams, bus names, send order, loop flags and limiter. Capture final output through an audio-capable run. Compare playback position with time since the last mix and output latency. Check voice pause separately from a muted bus. Stop players, allow mixer cleanup and verify exit logs.
- Run release tests against the exported binary where supported. Keep test scripts outside the shipped pack. An external script can bypass the main scene, so also launch without overrides. Recheck extracted artifacts after any rebuild.

- Compare the window dimensions, viewport transform and captured texture dimensions before sampling pixels. Input may include a centering offset for black bars while a viewport texture contains only the game area. Derive image coordinates from the actual capture and verify a known feature near each edge. Repeat with horizontal and vertical bars. Assert the intended screen and focus at capture time. Run graphical tests serially when a focus change pauses the game.

## Verify that captured play progressed

A growing Movie Maker file can contain repeated frames if another window obscures the game. Keep the capture visible. Compare decoded frame count and duration with engine progress and the expected simulation time. Require the final gameplay assertion and inspect motion across several timestamped beats. A static accessibility mode or deliberate pause needs its own expectations. Reject a stalled capture even if the process reaches its frame limit and exits successfully. Run real-time performance checks separately.

## Separate simulation, rendering and speech clocks

Return from screenshot helpers before awaiting a draw when capture is disabled. A headless run can otherwise stop at its first screenshot hook until the frame watchdog ends it. Require a completed assertion summary for each script, even on a zero exit code.

Before testing natural dialogue advance, check whether the audio driver follows simulated time. Fixed FPS can advance a simulation timer while a live speech stream is still playing its first lines. Compare the first failed action and active subtitle with a normal-speed run and a synchronized Movie Maker run. Keep accelerated input skipping separate from natural playback. Avoid treating later failures as independent gameplay defects until the first timing mismatch is understood.

When a test extends a shared scene driver, compare new helper names with every ancestor. GDScript dispatches a base method’s helper calls to the derived implementation. An accidental override can call setup again before the frame watchdog advances. Give independent helpers distinct names, document intended overrides and run both drivers separately. Use a wall-clock timeout outside the engine and bound repeated diagnostics while preserving the first stack trace and exit status.

Apply the same check to scene scripts. A new helper can replace the condition for a button in an older scene. Open both panels with their respective prerequisites satisfied. Verify the expected action is visible, focusable and usable in each, and inspect the entire frame for stray labels. A drawing call with a missing rectangle can still put text at the viewport origin even if the input list is correct.
