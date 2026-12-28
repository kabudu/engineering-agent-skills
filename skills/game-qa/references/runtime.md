# Runtime and packaging

Record platform, hardware, engine and export version, graphics API, actual render size, refresh rate, frame cap, quality settings and focus. Separate cold start, warmup, normal travel, camera or streaming changes and worst-case load. Collect wall-clock frame intervals on a visible, uncaptured run. Avoid competing graphical tests. Offline movie speed and fixed-step timing do not measure frame pacing.

- Record sample count, elapsed time, median, p95, p99, maximum and visible hitches against the project's budget. Correlate spikes with asset loading, shader compilation, saving, audio and scene changes. Repeat in comparable conditions.
- Loop pause, scene transitions, interrupted dialogue, restarts and completions. Track memory, object and player counts, active voices, stale timers, logs and orphaned files. A short stable run cannot establish long-session stability.
- Exercise losing focus, suspend and restore, display changes and supported device changes. Record where simulation differs from a physical device.
- Build into a dedicated staging directory from the intended revision. Verify startup scene, version, resources, fonts, notices, save location, import filters and absence of test data, secrets or proprietary source masters. Launch the real executable without a test script. Run the critical path again from an extracted copy of the exact distribution archive with a clean profile.
- Check archive integrity and platform-specific signing or installation requirements within authorization. Report local verification, signing, platform review, distribution and player testing separately. Never publish, notarize or transmit private materials just because a build passed.
