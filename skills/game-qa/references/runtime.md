# Runtime and packaging

Record platform, hardware, engine and export version, graphics API, actual render size, refresh rate, frame cap, quality settings and focus. Separate cold start, warmup, normal travel, camera or streaming changes and worst-case load. Collect wall-clock frame intervals on a visible, uncaptured run. Avoid competing graphical tests. Offline movie speed and fixed-step timing do not measure frame pacing.

- Record sample count, elapsed time, median, p95, p99, maximum and visible hitches against the project's budget. Correlate spikes with asset loading, shader compilation, saving, audio and scene changes. Repeat in comparable conditions.
- Time first use of player actions that build data on demand, such as a route preview or a detailed hint. Prove the relevant cache is cold. Exercise the action through its normal handler, record handler cost and the frame containing the response, then compare later uses. Keep individual action timings alongside percentiles. One long stall on a rare action can disappear from a good p99. Use a fresh process if a prior logic test populates the cache.
- Check the first approach from each playable entrance with independent caches. A shortcut can skip the room that usually loads a shared character or prop. Check that each visible dependency is ready before departure after a normal dwell, then inspect the arrival frame and time the handler. Try an immediate departure while loading is still in progress. Track cache limits and duplicate requests. Report jumps between unconnected scenes separately from travel players can perform.
- Loop pause, scene transitions, interrupted dialogue, restarts and completions. Track memory, object and player counts, active voices, stale timers, logs and orphaned files. A short stable run cannot establish long-session stability.
- Exercise losing focus, suspend and restore, display changes and supported device changes. Record where simulation differs from a physical device.
- Build into a dedicated staging directory from the intended revision. Verify startup scene, version, resources, fonts, notices, save location, import filters and absence of test data, secrets or proprietary source masters. Launch the real executable without a test script. Run the critical path again from an extracted copy of the exact distribution archive with a clean profile.
- Track cumulative space for builds and evidence across milestones. Separate disposable test packages from designated releases before building. Keep a compact record of revision, settings, results and essential captures. After verification remove idle scratch copies you created, including temporary archives. Measure net retained bytes alongside space reclaimed. Flag growth early and obtain approval before pruning protected releases or unique evidence.
- Allow space for temporary copies made while signing, plus compression, extraction and host memory pressure. Verify the staged executable with the platform verifier before archiving. Repeat on the extracted app and launch it. Identical staging and extraction hashes can faithfully preserve a truncated executable even when the exporter reports success. Reject that build and keep the last verified artifact.
- Check archive integrity and platform-specific signing or installation requirements within authorization. Report local verification, signing, platform review, distribution and player testing separately. Never publish, notarize or transmit private materials just because a build passed.

When adding a regression, verify how the packaged test runner discovers it. Check the actual selection for the default suite and run the new case by name against the extracted build. A script can pass manually while every scheduled run skips it. Keep checks that need a visible window, real-time audio or a specific device in an explicit compatible run. Document how to invoke it. Verify the runner supplies the right clock, focus and output paths, rejects missing evidence and reports a failure when a required condition is absent.

During a timed route, count frames outside the expected gameplay state. A script can continue to change scenes behind a pause menu and produce plausible frame times. Reject interrupted trials, preserve the interruption count and rerun the entire route. Report pause recovery separately.

When frame intervals fluctuate, bracket active play with two short control periods at the same resolution, refresh and cap. Disable scene logic and hide the scene during controls. Measure update through draw submission separately from wall time. Document what still runs. A slow control signals uncertainty about attribution. It does not waive the player-visible budget.

On a round trip, separate the first frame of each destination from the frames spent there. Record the destination and a transition flag on every row. With columns named `scene` and `entry`, add `--group-by scene --group-by entry` to the frame checker. Compare counts above the p99 limit against the number of frames in each group. Inspect the original worst frame for each group. If slow frames cluster in one destination even between transitions, profile its active effects before changing the loader. Keep the full continuous trace for acceptance. Small groups are diagnostic only.

Preserve chronological frame numbers with phase timings. If slow intervals alternate, count them by frame parity and compare against the parity of scripted actions separately for each direction. Alternating the parity of each action still locks each direction to one parity on a round trip. Alternate the offset between successive round trips and verify the counts for both directions. A fixed even number of frames between transitions can put every transition on the fast half of a stutter. Vary the action interval or offset before clearing that path. Time the draw callback separately from the engine work between the callback and submission. A marker at the start of drawing cannot identify the cost of the callback alone.

When changing frame limiters, compare identical exported routes with each launch mode. Record the active display, measured or reported refresh, effective cap and sync mode. Check the slowest frames as well as percentiles. If the engine consumes launch flags, preserve the initial window state across scene restarts. Reading back a mode changed by Auto can incorrectly disable player controls. Exercise automatic and manual settings, older preferences, scene reload, fresh launch with and without overrides, and display changes. Distinguish policy simulations from physical display tests. Timing traces alone cannot establish freedom from tearing.

## Stress and shutdown

Separate rapid state enumeration from live media playback. A graph walk can enqueue thousands of sounds before the mixer gets a frame. Suspend presentation during enumeration, compare its exported graph with the original run and keep a separate real-time route with playback enabled. Never suppress the diagnostic itself.

Exercise quitting during a load, changing course before prefetch completes, alternating distant scenes and immediate reload after entering a scene. Track pending jobs, cache residency and process exit. For an intermittent warning, compare one change at a time with the same route and state counts. Keep the console attached until process exit and repeat the corrected run. A success message before teardown is insufficient.

When later progress adds a character or prop to an earlier scene, walk back from each newly relevant neighbour in a fresh process. Check resource residency just before the transition, including layers that only appear after progression. Compare direct entry cost with the longest delivered frame. A cached background can hide a synchronous load of the new layer. Verify that prefetch keeps the cache bounded, works with rapid backtracking and leaves early visits unchanged.

For a shortcut unlocked elsewhere, compare the same approach with an early profile and a later one. Match the visible exit, accepted action and actual load queue. Check what starts decoding before the shortcut can be used and what it evicts. Keep the immediate destination of a local puzzle ready if solving it can open the exit in place. Recheck both directions with the shortcut unlocked, including resume and a quick return.

At a busy junction, unlock the most demanding combination of exits and optional artwork. Before each departure, check every visible destination and its first-frame layers, including unchanged paths. Repeat after returning from each branch. Compare slot count, retained bytes and delivered frames. Grouping layers by destination can prevent eviction while increasing memory use. Label direct test jumps separately from playable approaches because they can skip the game's normal preparation.

Trace speculative loads by resource and destination from enqueue through decode, retention and first use. Let jobs finish before crossing, then repeat with an immediate crossing. Count decodes on both paths. A cache may accept neighbouring textures yet discard neighbouring speech. Skip work the destination cannot retain, or prove the result survives until use within the memory budget.

## Frame delivery and pacing

Check delivered frame count divided by elapsed wall time independently of spikes. Consistent 18 ms intervals can meet a 20 ms tail budget while delivering fewer than 56 frames per second. Conversely, a brief stall may disappear from both the average and p99. Keep a separate maximum. Test the measurement with a deliberately lower cap, a single hitch and missing data. Set limits before running.

From the skill directory run `python3 scripts/check_frames.py capture.csv --minimum-fps 59.5 --maximum-fps 60.5 --minimum-seconds 30 --p99-ms 20 --maximum-ms 50`, substituting the project's thresholds. Omit the maximum FPS only for uncapped goals. Provide CSV headers `frame,previous_us,post_us` with consecutive frame numbers starting at one and contiguous monotonic timestamps in integer microseconds at the same pipeline stage. Extra columns are ignored. The p99 index is floor(0.99 × count) in zero-based sorted intervals. Exit 0 meets the supplied timing limits, 1 misses a limit and 2 indicates invalid evidence or arguments. Check focus, gameplay state, build identity and actual presentation separately. A renderer callback can move to a different thread or frame boundary under a different launch mode.

If a helper can resume a paused scene, record window focus and the active screen independently on every interval. A game can reach its ending in the background. For a route intended to stay in play, add `--require focused 1 --require page play` using your trace’s column names and literal values. The checker reports the first mismatch and affected count for each field while retaining all timing samples. Test intentional interruptions separately. Hold the pause longer than a line or timer, visit a nested menu, then verify the original audio position, animation and exactly one transition on resume.

## Validate the benchmark route

Check the starting state and first available action before timing. For repeated transitions, verify the source before issuing each command and the destination after it settles. Stop on the first mismatch, log the expected and actual states and discard that timing sample. A direct action call can bypass interface checks and send a benchmark into unrelated areas. Deliberately start one step early to exercise the guard. If a run crashes, retain its diagnostics and separately replay the reachable sequence through normal controls.

## Intermittent slowdowns

When a hitch appears only after sustained play, repeat the same actions across consecutive equal windows in one process. Keep each window’s verdict and the uninterrupted trace. Compare with fresh launches. A clean restart can hide a problem that recurs during a longer session.

Compare the recurring slow frames with ordinary frames performing the same action. Inspect the worst frame separately. Align timings for suspected work with frame boundaries and check whether the same work grows across the cluster. Distinguish a first-use cost, a sustained slowdown and an isolated stall. After a fix, repeat the long run on the exported build without detailed probes. Report remaining failures even when the targeted work is cheaper.

For brief events, mark the frame where each event starts separately from later frames where it remains visible or audible. Count how many frames exceeded the budget in each group and divide by the number of frames in that group. Include a group without the event. A rare action can account for a small share of all hitches while hitching on most attempts. Check that the comparison run contains the same sequence of events, including repeats. Use nested timings to investigate the association before attributing a stall to one operation.

A fixed walk can make elapsed time and location look like the same cause. Record position, action and monotonic time for each frame. Compare every pass through the suspect area, then vary the starting end or delay the first action by a known amount while keeping other settings fixed. Check both the original time window and the original location. A repeat in another scene is useful as a control. A clean repeat alone leaves the cause unresolved.

## Attribute a slow frame

Record start and end timestamps on the same monotonic clock as the frame trace. Match the slow interval to the calls that actually ran in it. A draw call that took 8 ms including a 6 ms overlay accounts for 8 ms of the frame. For exclusive time subtract the union of child intervals. Distinguish queuing a write from doing the write. An interval between render callbacks can include waiting and scheduling. Use a GPU trace before attributing that entire interval to GPU work.

Buffer samples during play and flush after the measured section. Confirm the result in the ordinary packaged scene with the extra instrumentation removed. Keep failed samples alongside repeats.

## First appearance of a symbol

If a frame stalls when a label first gains an icon or a new script, check whether the primary font contains those characters. In a fresh process at the actual display scale, compare the same label with and without the symbol and record first and repeated draw costs separately. Align the frame trace to the action that reveals it. Repeat on the packaged build and verify legibility at each supported size. Attribute only the measured component of the delay to font fallback.

## Reusing rendered artwork

When profiling points to repeated drawing, separate what never changes from what carries live state. If you replace drawing commands with a texture or cache, compare the same route and scene state before and after. Measure both ordinary frames and transitions. Check the exported build at minimum size and a fractional scale. Exercise every variant in a different position, restore a changed layout, undo it and verify the final view against an independent expectation. Watch for clipped edges, neighbouring pixels leaking into a tile, doubled shadows and lighting frozen into a moving object. A reproducible texture proves the generator is consistent. Only the rendered scene can show whether the right object appears at the right moment.

## Focus during capture

Run foreground recording and windowed performance tests one at a time when losing focus pauses gameplay. Keep the pause behaviour enabled. Require the expected final scene, interaction checks and clean log before encoding the recording. A valid movie file and a normal frame count can hide several minutes of a pause menu. If a recording stalls, compare the first stalled frame with the launch time of other windows, preserve a sample and rerun in isolation. Track the exit and completion marker of each background check separately so a failed recording cannot silently cancel unrelated coverage.

## Testing automatic performance adjustments

Feed the decision logic ordered frame times from a failing session and from clean controls, including a single hitch and a pause. Record when the adjustment activates and whether it oscillates. Verify the effective setting in the running game, then try a manual override, a display change and a restart. Separate three claims in the report. Did the detector recognise the problem? Did the device accept the change? Did delivery improve when the problem actually occurred? A repeat that stays smooth without activating recovery answers only how the normal path performed.

When recovery fires, mark the decision and the observed setting change separately in the trace. Label any inferred timing. Compare equal intervals before and immediately after the change and again near the end. Report time to sustained improvement, any relapse, and the original whole-run verdict. A smooth ending alone cannot establish when or why the stalls stopped.

Test the case where the device accepts an automatic adjustment but sustained delivery gets worse. Replay both sides of the switch in order. Check that an isolated burst cannot reverse it, a consistently poor result has a bounded exit, and the original trigger cannot immediately start another cycle. Verify when adaptation becomes eligible again and that explicit player settings survive.

## Retaining a static view

Count drawing work separately from delivered frames. Keep a stationary screen open, then change one visual input at a time. Include keyboard focus, pointer movement inside a drag target, cancellation, paging, resize, text size and re-entry. Compare captures with the uncached build at the same states. Check hit testing on the first changed frame. Repeat the live timing trace and report both the reduction in drawing work and the frame intervals. Fewer redraws alone cannot establish smoother delivery.
