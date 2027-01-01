# Audio and dialogue review

Make a cue sheet covering state, trigger, expected onset, source, bus, position, interruption, completion and persistence. Include silence. Resolve each cue to a shipped resource and check imports, sample rate, channel count, codec, loop metadata and first-play latency.

## Listen and measure

- Drive automatic dialogue tests from the end of the exchange and the resulting interactive state. Bound the wait in playback seconds for the full set of replies, including speed changes and per-line reading holds. Trace each cue. A frame cap sized for one line can send the next action during a second line on a faster display.

- For dialogue cut from timed batches, compare the first and last audible syllable with the file boundaries. Identical clip lengths can conceal very different waits. Measure the combined delay from source padding, playback speed, mixer tails and the automatic reading hold. Preserve intentional beats and quiet consonants. Rebuild mouth timing after edits and replay consecutive lines in story order with short and long subtitles.

- After moving a source or reversing a camera, replay each localised cue from the new view. Compare the visible source with the emitter position, channel routing and stereo capture. Check explicit playback overrides as well as defaults. Use an isolated cue to distinguish reversed channels from music masking. Leave intentionally centred dialogue and interface sounds alone.
- Capture isolated groups and the final stereo mix at default settings. Keep an event log aligned to the recording. Listen across each transition and the whole critical route. Use overlapping excerpts for long takes. Recheck encoded playback. Identify which captures were actually heard.
- Measure integrated loudness, loudness range, true peak and short passages with dialogue over the busiest effects. Compare representative voices and quiet lines. Check left, right, mono fold-down, unexpected silence, DC offset, distortion and repeated transients. Choose targets for the platform. A limiter cannot fix masking.
- With FFmpeg, run `ffmpeg -hide_banner -i play.wav -af ebur128=peak=true -f null -`. Record units and version. The optional [PCM window checker](../scripts/check_mix.py) checks measured silence and audibility against an explicit timeline. It accepts 16-bit PCM WAV. See its help for syntax. Preserve the original when converting. RMS and sample peaks cannot establish true peak, loudness or artistic quality.
- Audition the same mix at low listening level and on available headphones and speakers. Do not change the user's system volume. Report untested output devices.

## Puzzles that use sound

Write down the intended sequence independently of the playback code. Include overlapping sounds, rests, repeated notes or effects and the final tail. Capture an incorrect arrangement and a correct one. Compare the audible events with the visible indicators, including which events occur together. Where practical, match the dry effects against the recorded mix and check timing against an actual clock. Confirm that an omitted, swapped or extra sound fails the check. A running audio player alone cannot establish what reached the speakers.

Solve again with audio muted and motion reduced. Check that the same distinctions survive in shapes, text or static positions and that the player can inspect them without racing a moving cursor. Change a control during playback, stop, replay, leave and reload. Check for stale cues, stuck indicators and any change to the saved solution. Measure timing separately during an isolated real-time run if concurrent test jobs affect recording speed.

For a sequence players assemble, deliberately swap two entries in a full answer. Compare each preview's audible cue, visible marker and caption with the player's actual order. Distinguish slot positions from input shortcuts. With audio muted, keep the description available on focus or hover at the player's reading pace. Interrupt a replay with a preview, pause and resume, then wait beyond the next expected cue. Confirm no extra cue plays and the saved answer and progress survive a reload unchanged.

## Exercise transitions

When the last reply leads directly into another scene, compare the visible subtitle, playback, active speaker and cue identifier on both sides of the transition. Check the quiet destination before interacting. A leftover ID can inflate measured reading time or keep effects active after speech has stopped. Verify an upper bound on display time as well as a minimum. Keep the last history entry separate from current playback.

1. Hear the beginning, steady state and wrap of each music and ambience loop in the engine. Seek close to the boundary for rapid checks and allow a natural wrap when possible. Compare the last and first frames and listen for clicks, tempo slips, doubled accents and reverb tails.
2. Change puzzle state on and between beats. Reverse before a scheduled change, rush through milestones and restore directly into a later state. Check competing melodies, missing attacks, repeated stingers, silence, layering and stale cues. Time the recovery after a deliberate musical rest.
3. Match footsteps to contact and surface. Check room perspective, positional cues, distance, variation, cooldowns, foreground versus background and long idle repetition. Verify rare events with a controlled seed. Ensure one audio event per physical action.
4. Sweep all dialogue clips. Check speaker, subtitle, first phoneme, natural duration, facial movement across mouth shapes, close at rest and return of the music. Listen for cut tails and volume pumping. Measure audiovisual offset with output latency accounted for. Pose counts alone cannot prove phonetic alignment.
5. Isolate each slider at zero and maximum. Mute during speech, unmute, pause inside a cue, resume after focus loss, skip before delayed audio, replay, reload and exit. Confirm muted speech still drives captions and lip timing where intended. Listen for stale playback, doubled buses and startup leakage. Inspect the waveform after allowing for the actual mixer buffer and reverb tail. Also start a one-shot effect while already muted. If the action should be silent, unmute before the sample would finish and check for a leftover tail. Compare with an audible trigger. Keep deliberate continuous playback such as music or timed dialogue on its own contract.

## Distinguish interrupted playback from a mixer defect

Record the expected screen and playback state during every timed wait. A window losing focus can pause the simulation while the capture keeps recording. If multiple unrelated cues fail together, inspect the first affected frame and note when the game left the expected screen. Keep the failed evidence, repeat in isolation and require one uninterrupted pass. Exercise intentional focus loss and resume separately. Never disable the player's pause behaviour to make a test pass.

## Cast clarity

Compare adjacent speakers on the same exchange before and after a mix change, first isolated and then over the score. Listen without the portraits or subtitles. Check low-frequency masking and intelligibility at matched playback level. Confirm each actor reaches the intended dialogue bus, including new scene variants. A different bus name or pitch setting alone cannot demonstrate distinct performances. When speed changes, check mouth cues against source time, subtitle holds against playback duration and pause recovery against both clocks. Audition each line in a generated batch against an approved character reference. A voice can change mid-batch and switch back before the last cue. Isolate the accepted takes, verify their subtitle mapping after cuts and listen again through the character bus.

For a filtered voice, distinguish the first measurable sample from the peak of the initial attack. Capture from before onset. A high detection threshold can discard early samples, distort frequency measurements and falsely flag reflections. Measure the attack peak before the earliest expected reflection. Check the passband and both sides of it against the intended response. Record where the probe sits relative to gain and limiting. Verify the final level again in the scene, especially over continuous noise.

For a voice that belongs to a physical object, preserve a direct attack and test the effect on its own route. Send an identical low-level pulse through the processed route and a dry neighbour. Capture downstream at the device mix rate, count sample frames across channels and measure the direct peak, reflection timing, relative gain and decay. Repeat after bypassing the effect to prove the check is sensitive. Verify that the shared dialogue path stays clean. Listen to full words, numbers and cutoffs in mono and in context. A passing impulse check says nothing about whether a listener recognises the character.

When screening a whole cast, reconcile the captured cue IDs against the dialogue index before ranking any clips. Record isolated lines through the shipped mixer with enough silence to separate tails. Reject missing, duplicate and silent samples. If you compare a line to a typical voice for each role, exclude that line from its own reference and from the scale used to compare roles. A small part with two lines is a useful test of this rule. Verify that a deliberately mismatched line is flagged even without pitch data. Listen to the flagged pair and to examples the screen missed. Acoustic distance helps choose what to audition. Only a listening test can measure recognition.

For recognition over a long game, compare characters who never share a scene. Choose short clips without names, catchphrases or obvious plot clues where possible. Keep one line per character for familiarisation and shuffle different lines for recall. Hide labels, portraits and answers, include an unsure response, and record which pairs listeners confuse in each direction. Repeat after a delay and in representative mixes. A developer who knows the script can screen for problems but cannot stand in for an unfamiliar player. Compare old and new versions on the same words, then check other lines for consistency. Separate an intentional callback from accidental reuse of the same performance. Keep any private listening kit offline.

After separating two similar voices, listen for a new resemblance elsewhere in the cast. For example, speeding up one speaker may bring them closer to another fast speaker. Include that third voice in a shuffled check using unfamiliar lines. Compare at matched perceived loudness first, then at shipping levels under the scene mix. Record both the original pair and any newly confused pairs before accepting the change.

When the cast grows, reconcile the credited speakers, shipped recordings, comparison page, quizzes and test fixtures. Check actual playable controls and unique answers, including small review groups. A new role can have a reference and a separate recall line without a prior take. Omit the unavailable comparison and reject fabricated or duplicated baselines. Confirm that a test double cannot silently create a button missing from the real page.

When a character starts speaking after communicating in writing, compare the speaker identifiers with every existing message type, including silent notes. Play a written response and a spoken response in both orders. Check the sound source, mouth at rest during text, portrait, speaker label and transcript after reloading an older save. Verify that the player can still request the written response. Exercise each unlock path and confirm that refusing the conversation leaves progress intact.

## Room ambience tails

Measure the outgoing layer during the fade and again after its stop threshold. Check the recorded mix and the player state separately. Derive the deadline from the fade law, starting gain, target gain, stop threshold and mixer latency. An exponential fade in linear gain is nonlinear in decibels when its target is nonzero. A quiet player can still consume resources indefinitely. Reverse direction during the tail and check that only one layer returns, without a volume jump.

## Sounds deferred until a panel closes

When an arrival cue waits for an introduction to close, test a visit where that introduction is skipped. Check the intended sound on entry, then dismiss an unrelated hint, inspection and menu. None should release a stale cue. Repeat after leaving before answering, loading a checkpoint and completing the event. Verify the trigger count and the audible result separately, since replaying a still-active sound can mask a duplicate trigger.

For controls that share a sound with a preceding action, prove the cue starts again. Test once after the previous sound has ended, then repeat rapidly while it is active. Compare the new onset or playback event count and the rendered output. Disable only the second trigger in an isolated test fixture and require a failure. A player that is still busy from setup can make a silent button pass. For a timed rest in a single layer, measure that layer before, during and after the rest while verifying that the rest of the mix continues.

## Playing a sound puzzle in silence

Complete the puzzle from a fresh state with sound muted, using only visible clues. Check that the player can identify each cue, its position and any repeated occurrences without relying on colour. Include a wrong attempt, correction and resume. With sound enabled, compare each visible indicator to the actual cue onset, including the last cue. Pause midway through a sequence and verify that the indicator and playback resume together. Cancel, reopen and start another pattern. Check for stale highlights, overlapping playback, skipped steps and premature rewards.

When a decision changes cue order, derive each expected sequence from the design. Follow the same sound into different positions and compare its audible identity, caption and accepted answer. Replay after an interruption and verify a fresh onset with no overlap or extra progress. A test that reads the expected answer from the current sequence can miss a caption and sound that are both bound to the wrong slot.

## Checking what a recorded signal says

When dialogue or a caption describes a rhythm inside one clip, have a listener transcribe the audible pattern before showing them the script. Compare the source and the shipped mix under speech and music. Mark each attack, the gaps and the audible lengths. A longer gap before a note can sound different from a longer note. Check the final decay through the next interaction. One successful playback event can still contain a missing beat. Use a version with a beat removed to check whether the review catches it.

For repeated movement sounds, mark the intended contacts on a video timeline for each moving figure. Compare them with the audible attacks in the exported mix. When one audio player handles successive contacts, sample its playback position in real time. A backward jump between contacts can reveal an accidental restart even when the player stays active. Exclude intentional loops, seeks and pauses. Check a deliberately doubled contact to confirm the test catches it.

When a character crosses a change of surface, compare the sound with the planted foot in the artwork. The character’s centre can still be on the old surface when the leading foot lands on the new one. Cross both ways near the foreground and farther back. Check a stride along the boundary, a turn, a short stop and movement with the feet off the ground. Verify that the sound returns on the first grounded contact.

An accelerated simulation can advance several steps before the device finishes the previous one. Use isolated triggers to check selection, then record the uninterrupted walk at normal speed. Listen for the difference between a lingering room reflection and a second attack. Calibrate onset detection against the quietest contact, the loudest tail and a silent control. Keep jumps between unrelated test scenes separate from measurements of travel through playable exits.
