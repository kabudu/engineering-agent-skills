# Player journeys

Map state transitions before counting clicks. A useful row looks like this.

| Starting state | Input | Expected result | Recovery |
|---|---|---|---|
| Two uncombined items | Select A then B | Replace both exactly once, play cue, update goal | Reload retains the combined item |
| Same state | Select B then A | Follow the intended order rule | Retry without losing either item |
| Missing prerequisite | Use destination | Explain what is missing | Acquire prerequisite and succeed |

## Explore and interrupt

- For a puzzle or document inside a general overlay, start a move and click the gaps between targets, the heading and the reading surface. Test the outer margin separately. Check that the overlay follows its own dismissal rules, keeps any selection and accepts the next action. Repeat as the contents change. Verify the explicit close control and keyboard cancel still work. A parent overlay may interpret every missed click as a request to close.
- Before meeting an entry condition, read the sign or inspection text, try the action and compare the refusal with what the sign promised. Earn the requirement, return and repeat both interactions. Include alternate inputs and reload. Derive the expected condition from the successful route. A test that compares the rendered text only with its own content file can preserve a contradictory clue.
- If several visible objects lead to one action, click each object on the rendered scene. Verify that inspection and activation agree with the primary control before and after completion. Check nearby empty space, inventory and modal overlays for accidental activation. A helper that clicks the primary control by name can pass while a second painted target is dead.

- For repeatable controls, Tab to a noninitial choice once and activate it repeatedly through a full cycle. Check the focus indicator, selected control and value after each press. A helper that reacquires the target before every action can hide lost focus.

- Cover every reachable interaction and dialogue branch, including repeated and out-of-order actions, early triggers, item-on-self, invalid combinations, empty slots, cancelling, revisiting and using an already consumed object. Compare reachable lines to the shipped dialogue and audio manifest in both directions.
- Check hints and goal text at every milestone. They should help without solving future steps. Repeated hints, log browsing and inspection should preserve progress. If a puzzle can be opened early, request every hint tier before and after its prerequisite. Follow each instruction literally. A correct local solution can still strand the player when submission requires an undisclosed item or conversation. When a prerequisite has several steps, solve the local puzzle first and stop between each pair of steps. Compare the hint and the blocked submission message with the actions still available. Both should advance the missing step without sending players back to a spent clue. Check that secondary clicks never silently advance a hint tier.
- For small puzzles that redistribute a fixed quantity, independently enumerate legal moves from the starting arrangement. Compare accepted saves with that set. A correct total and legal individual values can still describe an impossible position. Follow successive hints using the independent rules from every reachable arrangement, including a partially selected move. Check that they terminate without cycling or needing a reset.
- Invoke help inside each puzzle or conversation panel as well as in the room. Check that it describes the visible task and preserves the current choice and progress. Dismiss one layer at a time and verify the next input reaches the intended panel. Repeat after the room changes purpose.
- Interrupt navigation with a new target, hint or menu. Skip before, during and after speech, delayed replies, object exchanges and camera changes. Double-click, hold, repeat and release inputs across scene boundaries. Check duplicate effects, stale destinations, stolen focus and input leaking through overlays.
- During a temporary input lock, operate each visible global control through its own input path. A pause shortcut can work while a pointer filter discards clicks on the menu icon. Confirm the action really freezes, resumes from the paused phase and resolves once. Repeat at the start and end of the lock, with reduced motion and with a held pointer.
- Verify start, pause, focus loss, resume, restart confirmation and cancellation, win, replay and quit. Repeat the ending and ensure one reward, one completion cue and a clean next run.
- For procedural or timed play record seed and input timing. Compare outcomes at low and high frame rates. For connected play cover disconnect, reconnect and ownership only on authorized test systems.

## Conversations that offer help

Ask the same question with empty pockets, after each pickup in either order, after combining or handing over an item, and after the person or place changes. Try a first conversation late, then repeat it after a reload. Check the offered question, the recorded answer and what the player can actually do next. Follow the spoken directions literally using the current controls. Flag instructions to find an item already held, a greeting that forgets a discovery, or advice that names a gesture the game cannot perform. Verify that optional conversation leaves progress intact and that an unchanged question can still retrieve the right new reply.

## Save and restore

After adding a system with numeric defaults, round-trip a pristine profile and a save from an earlier location through the actual serializer before unlocking it. Verify Continue and the first unlock. Some formats decode integers as floats. Accept equivalent integral values after validating type and range, reject fractional or forged progress, and check older profiles without the new fields.

Add a permanent round-trip assertion to a shared early-game regression. Test three distinct states for a new subsystem. Cover fields absent from a legacy save, explicitly present with untouched defaults, and active. Comparing a whole nested record with a typed default can reject equivalent decoded values even when individual range checks pass. Prove the regression fails on the affected build and check actual disk reload as well as the in-memory assertion.

Before changing a spoken or written line, check whether saves store its wording as a key. Use the previous package to earn the line, then load a copy in the candidate. Compare the entire decoded record with only the intended replacements, replay the corrected exchange, save again and reopen. Check an almost matching string and a malformed value to catch overbroad migration. Prefer stable IDs for new history formats.

Record the save contract. Distinguish checkpoint progress, transient animation and durable preferences. Quit and relaunch at the start, before and after each irreversible transition, during a conversation and at completion. Compare inventory, unlocked targets, characters, log, goals and settings. Verify the restored game remains finishable. Test absent, malformed, older and unwritable profiles in isolation. Preserve a known-good save through a failed write. Check for silent resets and leftover test profiles.

When several editable choices compose a later scene, check the contribution of each choice independently. For a small set, enumerate the combinations. Distinct outputs alone can hide swapped or inverted branches. Change one early answer while a later draft is open, then after completion. Compare the affected line or illustration and all unrelated details before and after reload, including the unfinished work. Check the last page as a read-only destination if that is its intended role.

## Controls and legibility

Finish with each supported primary input method independently. Test focus order, reverse traversal, visible focus, remapping where supported, switching devices and mouse-free menu exit. Test target centres, edges, overlaps and letterbox bars with the actual viewport transform. Compare hover, cursor, prompt, activation and cancellation.

When a character arrives, replay every nearby focus action. A generous character hit area can intercept a keyboard command that simulates a click on a prop. Compare the focused label, pointer inspection and actual action after activation, including after a reload. Keep the visible prop usable and test that the player can still deliver an item to the character from either side.

When a moving or tilted object settles over another target, use the visible outline in the final frame to choose test coordinates. Probe just inside each transformed corner, on the nearest neighbouring feature and through transparent gaps. Check which action fires and what changes after reload. Repeat with reduced motion and when resuming directly in the settled state. Rectangles can be disjoint while a painted corner falls into the wrong one.

When collecting an item or completing an objective adds a control to an existing scene, repeat the input checks on the combined layout. Test before the unlock, after dismissing the reward and after reloading. Probe the edges of the new control against nearby world targets even if both centres work. Sweep the pointer and keyboard focus across those neighbours and compare the visible control with its unobstructed state. A label can cover an action even when the click regions are disjoint. Check the onward journey as well as the return trip.

After selecting a target by keyboard, move the pointer in unused display margins and outside the window while the game retains focus. Verify the highlight survives and the next key acts on the same target. Check that a deliberate move back onto the scene restores mouse control. Separately drag an item or adjust a slider across the boundary and release it outside. Filtering incidental motion must still allow an active gesture to finish. Log window focus and the selected target independently.

When progress adds a travel button or another overlay to an earlier scene, return to every scene where that control can appear. Compare available actions before and after the unlock, including after reload. Probe the centre, corners and edges of the new control against the underlying scene. Assert the actual destination after clicking. Verify the exposed character or object still responds. A shared screen position can work in one location and land on a character in another, even when both keyboard routes pass.

For a character or other foreground object in front of an exit, probe the visible silhouette as well as the registered bounds. Check which action wins at shared pixels, then confirm the exposed exit still works. Assert the active scene immediately after each probe. Stop or restore on an unexpected crossing so later clicks cannot trigger unrelated actions.

Check minimum size, intended size, alternate aspect, high DPI, fullscreen and live resize. Use long lines, largest text, reduced motion, mute and persistent interaction markers. Verify names, choices, inventory, hints and subtitles remain legible and no essential cue depends solely on sound, colour or movement. Separate scripted event coverage from physical device and first-time player testing.

## Moving several objects with one action

When one move controls several objects, predict each destination independently. Test each object blocked alone, all blocked, both moving and a reversal where one object cannot retrace its step. Compare hover, keyboard focus and spoken previews with the result. Commit from each object that can lead the move. Undo must restore the prior state even if the opposite move would give a different result.

For a surface drawn in perspective, sample just inside each visible corner as well as the centre. Compare with the rendered seams. Try blocked and empty areas that share the scene with walking or interaction targets. Confirm a rejected move leaves the character still and that the same area works normally once the activity ends.

## Inherited layout helpers

When screens share a controller through inheritance, check new helper names against ancestor methods. A later screen can silently replace an earlier layout even while inactive. Reopen both screens through the shipped entry point. Derive expected targets independently of the rendering helper. Probe the centre, both edges and the intended dead space between adjacent controls. Compare a capture with the previous layout. Drawing and input can agree on the same wrong coordinates.

## Knowledge and input parity

When a familiar object receives a new item after a decision, inspect the visible item before using it. Compare the response with the branch, the original description and the result of primary activation. Repeat after leaving and loading. Confirm that reading the result does not retroactively mark the original clue as discovered on a route that skipped it.

When inspection reveals a complete clue, try the dependent action immediately using that knowledge. Repeat with every supported way to inspect, then save, reload and retry. Check that the visible information and the recorded discovery agree. Keep passive inspection distinct from collecting an item.

Exercise secondary clicks, wheel events and held reveal keys over focused navigation, replay and puzzle controls. Check that they cannot submit, travel or discard progress. Compare a direct transition with a cold load from its preceding result screen. Verify the spawn, first line, fade and sound play once in both cases.

## Independent paths and data-driven puzzles

List each prerequisite and the earliest point where it should matter. Exercise independent paths in both orders and try each gate with every proper subset of its requirements. Backtrack and reload between steps. Check that collecting an optional clue late still works and that revisiting a solved puzzle cannot grant the reward twice. For a small graph, enumerate reachable states and check that every one has a path to a valid ending.

Load the actual authored answers through the shipping parser. Compare them with inputs produced by real controls and repeat after a save round trip. Numeric types, string normalization and ordering can change across serialization. For short codes test every combination against an independently specified answer. After each rejection try the correct input without restarting. Include a deliberately broken fixture that makes the correct input fail.

## Detect stranded cycles

A winning route and an exit from every room can coexist with an inescapable loop. Collect directed transitions from the game, including backtracking, withdrawal and reload. Keep distinct states when location, items or knowledge change future actions. Canonicalize equivalent states. Explore from the start, then follow reversed edges from every accepted ending. Every reachable state should be in that second set.

Run `python3 scripts/check_routes.py graph.json` from the skill directory. Supply a JSON adjacency map, for example `{"start":"a","ends":["c"],"edges":{"a":["b","c"],"b":["a"],"c":[]}}`. Exit 0 means the supplied graph passes. Exit 1 reports unreachable or stranded states and a shortest path to the first reachable trap if present. Exit 2 indicates invalid input. A missing transition can create a false alarm. An omitted state can hide a defect. Confirm reported paths in the actual game and disclose omitted actions.

## Shared locations and independent goals

Reach a shared location through every legitimate entrance, including the one with fewer prerequisites. Save inside after a partial change, cold-load, then take Back. Check the actual destination. Re-enter from the other side and confirm the shared changes survived. Include the entrance in the graph state whenever it changes a later exit. Reject impossible combinations of origin and access rights while preserving older profiles.

A graph can be fully finishable while silently forcing one quest order. Require a reachable example for each promised independent milestone with the other still unfinished. For cyclic mechanisms enumerate each legal control setting and confirm that every reachable combination admits recovery without a restart.

For mutually exclusive rewards or settlements that should stay open until commitment, compute reverse reachability from each outcome separately. Require each uncommitted state to reach every promised outcome, across every prior entry route. The union can hide a lost choice. Interrupt at the last reversible input, reload and choose the other path. After commitment, retry and confirm no double reward or switched outcome.

When large graphs are tested in separate parts, list the state each part omits. For each shared consequence, finish one branch before the first visit to another and again after a partial visit. Save and reload at the boundary. Check the greeting, inspection and primary action, objective, inventory label and next hint against the same world state. Include a combined ending route and state which combinations remain untested.

For a reversible rule that affects several areas, test the state between reversing the rule and collecting its reward. Visit every return path in that interval. Follow the hint from each location and verify the player arrives where the next action is possible. Restore a save on each side of the boundary and check motion, sound, interaction and evidence independently in affected and exempt areas.

For an animated diagram with matching controls, identify the fixed parts by sight and click them. They should stay inert. Turn a movable part again with a different input before its animation finishes. Check each input counts once, the motion continues from the current angle and the settled drawing, labels and saved state agree. Repeat with reduced motion and with a hint covering the diagram.

In a sequence puzzle with numbered shortcuts, choose the last control first. Check that shortcut numbers remain attached to the same controls and that the order of choices is shown separately. Switch input methods halfway through. Try a repeated choice, a rejected sequence and a reload. Confirm the next key still selects the labelled action and the player can tell which positions are filled without relying on colour or sound.

When an overlay repeats the name of an object in the scene, verify each visible choice by hitting its displayed position. Confirm the underlying object cannot intercept it. Recheck keyboard focus and numeric shortcuts independently, since a shortcut can bypass a misplaced button.

When a recording teaches a clue, identify the precise moment when the game credits it. Pause and reload before that moment and again after it. Try manual advance, rapid skips, automatic playback and replay. Check the journal, unlocked action and dialogue history independently. Confirm that an interrupted player can recover the clue, replay never duplicates a reward and leaving stops all playback layers. Inspect close-ups at full size during a blink and an open vowel, including the most tightly cropped shot.

## Long exchanges in automated play

Run a conversation longer than the test driver’s usual advance limit. Check the actual final line, the action that becomes available after dismissal and the absence of early credit. Use a bound that accommodates the authored exchange and fail explicitly if lines remain. When a route stalls, report the last line reached and whether the driver stopped sending input. Include printed dialogue and accessible actions.

## Skipping into a follow-up message

When a skippable action leads to a new message, test each skip input before, during and after contact. Check the rendered message immediately after one input, including a click on a dimmed background control. One gesture should finish the action and leave the new message readable until separately dismissed. Pause during the action and verify that motion and delayed effects resume together. Compare with reduced motion and reload, checking that the reward is granted once and the clue remains recoverable.

## Presses and releases at window borders

Test a taller window and a wider one. Measure the actual play area in window coordinates, then inject presses just inside and outside each visible edge. Bypass any test helper that rejects offscreen points. For inert borders, check that a new press leaves speech, overlays and movement unchanged. Restore the same starting state before testing the opposite edge. Start a drag inside, cross the edge with the button held, verify the drag is active, then release in the border. Check cancellation or completion according to the control’s design and confirm the next click works. Filtering every outside event can strand a captured gesture.

## Click and drag on the same item

Test both interaction paths from the same save. A press can become a click, a drag or a cancellation. Verify that nothing is consumed before release, even with a different item already selected. Check slight hand movement, a quick drop without a motion event, both combination orders, an invalid target, and releasing over an unrelated control. Try a missed release, a cancelled pointer event, keyboard cancellation, focus loss and a save reload while holding an item. After each interruption, send the late release and verify that the restored screen, inventory, navigation and rewards stay unchanged. Finish a normal interaction afterwards. Check the preview and drop location at multiple scales, including near the edges.

## Ordered pieces with shared constraints

When the same piece contributes to more than one clue, work out the legal arrangements from the clues players see. Check each clue independently. Include a wrong answer that satisfies only the first clue and one that satisfies only the second. Verify the message identifies the failing clue without discarding the arrangement. For small sets, restore every legal partial sequence, including wrong starts. Follow the visible guidance to completion with a step limit. Compare removing a placed piece directly with using its original selector. Check which later pieces return to the supply, that each piece exists once and that an error message blocks clicks on the pieces behind it.

## Transfers from a fixed supply

Select a source, attempt a transfer into a full destination and follow the retry instruction literally. Check both quantities and the selection. If the prompt says to choose another destination, that next action must transfer from the held source. Compare the preview with the result. Repeat across any alternate view and check explicit cancellation separately.

For a small distribution puzzle, enumerate every legal allocation independently of the game. Restore the same allocation before testing each outgoing action. Check the exact source, destination, unchanged stores and total, including a transfer from an empty store. A fixed total alone misses a transfer to the wrong neighbour. Round-trip allocations through the save format before and after acceptance. Reject fabricated totals, fractions and negative values. Verify a route from each failed attempt to a solution without starting a new game.

When local success marks imply that a group can stay as it is, check that at least one complete solution preserves it. Keep the total constant and swap items that have different obligations elsewhere. Include a group with no explicit restrictions that holds an item required by another group. Compare the visible marks with independently enumerated solutions, including every valid alternative. Distinguish a correct subtotal from a completed group with words or shapes as well as colour. Repeat after a transfer settles and a save reloads.

When animated quantities share a fixed supply, measure the displayed values during the transfer. Start another transfer before the first finishes, then reset from a state where several stores must drain into one. Check the total and each store’s bounds every frame, including frames after interruption. Compare the settled indicators with the expected allocation using the rendered image. Different travel distances at a common speed can briefly create or lose stock even when both endpoints are correct.

## Autosave without movement

After changing a dial, accepting a decision or collecting a reward, leave the character stationary. Let the normal autosave interval elapse. Check the persisted profile before any helper forces a checkpoint, changes location, opens a menu or quits. Load a copy through the normal resume path. Restore tests that force a save can prove serialization while hiding a missing notification that progress changed. Compare a stationary change with a change followed by movement.

If autosave compares a cached snapshot before serializing, derive a separate coverage check from the live serializer. In an isolated profile, make one field of the comparison snapshot stale at a time and call the normal save check without forcing it. Verify that it notices each change, repairs the snapshot and reports no write failure. Document any fields derived solely from another tested field. This probe supplements the real input, disk and resume tests above.

## Autosave on arrival

Correlate frame spikes with the exact moment a character stops. Repeat at different destinations and compare arrival frames with continuous walking and idle frames. Record time before update, before drawing and after drawing. Report outliers even if average FPS is steady.

If position saves run in the background, delay one write in an isolated profile. Change progress without moving again, quit, restart and change options in separate trials while a write is pending. Reload from disk and verify the latest intended state wins, including an intentionally empty profile. Check a failed replacement, the visible error, recovery on the next successful write and cleanup of temporary files. Keep the worker away from live game objects.

## Conversation history and journal layout

For each new speaker, play a line, open history by shortcut, then resume a saved conversation and open history from the menu. Verify the visible name, words, order, pagination and return to play. Check the render log for exceptions even if navigation succeeds. Exercise recorded messages and written replies as well as voiced lines. Compare each identity with the expected speaker independently of the display lookup.

Populate a journal with every clue that can coexist with its action button. Measure the final text bounds using the shipped font, wrap width and baseline at every text size. Check clearance against the first control and inspect the rendered page on the smallest supported viewport. Button hit rectangles alone cannot detect text covering a button.

## Local clues and changing objectives

When a journal, map or roster can change progress while it stays open, read a dependent entry before acting. Commit the change through a different entry. Return to the first without closing the panel and compare with reopening and reloading. Check the displayed answer or action on all three paths. Reopening alone can rebuild a stale view and hide a missed refresh. Cancel once as well and verify the original entry remains intact.

Bookmark an older journal page, close the journal, discover a clue and reopen it. Verify the new entry is discoverable according to the game's navigation design. Repeat after a milestone, an interrupted save and a return visit. Revisit the physical source of an earlier clue after the active objective changes. Confirm its own text or consequences still make sense independently of the current inventory document. Check both objects separately, including secondary inspection.

When a journal doubles as a puzzle, test the boundary between reading and acting. While a new request is pending, reopen an older answer. Try an unearned entry, a previously valid action, an inspection and an empty part of the page. Verify nothing answers the pending request or spends a reward. Return to the current request, solve it, then reload and review every unlocked entry. Compare each displayed question and response with the actual history, including any earlier decision that changed the wording. Check all secondary controls while the page is open for input passing through to the scene underneath.

## Guidance when a room changes purpose

Track location coverage separately from the ordered tasks completed there. Assert each task by its active controls or state. A second visit can add a puzzle without adding a room, and repeating the first puzzle twice can pass a count alone.

With guidance enabled, revisit a solved location when it offers a different task. Follow the markers through the new puzzle and then open each optional conversation or personal choice in the same interface. Verify that no answer inherits a marker from a previous task or from its position in a list. Check that the guide stays silent on choices even after a reload. Include a positive control where the same setting visibly marks a known puzzle step so a disabled guide cannot pass the test.

## Repeated guidance on cycling controls

A recommended control can stay the same while its value changes. Follow the marker through each intermediate value and compare the state before and after each action. Flag an unchanged state or a repeated full state with no progress. Include the last accepted result in the comparison when submission clears the inputs. Check that the written hint and the marker agree when they specify a single next move.

## Hints during a partial move

For a two-step command, ask for help before selecting anything, after selecting the recommended source and after selecting a different source. Follow the displayed instructions literally. Check whether they explain how to cancel or change a selection when needed. Include an empty source, a valid but inconvenient move, an already solved arrangement and a save made with a selection pending. Verify that hints do not change the puzzle state.

When several finishes or equally short routes exist, test every possible first selection on a small board. Independently compute the distance to the nearest finish from each state. Group all moves that reduce that distance by their first selection, including reversed orders when permitted. If the player holds a useful piece, check that the guide continues with it even when another solution comes first in the solver. Compare the hint and marker after each change of selection without moving any pieces.

When solving and confirming are separate actions, test help in the interval between them. A solver that returns no further moves may be correct while the visible help control appears broken. Check that help names the next available action, leaves confirmation to the player and updates if the solution is disturbed. Test after reload too.

## First contact outside the usual introduction

If a character can speak through a prop, remote device or event before a direct conversation, play both orders. Check the greeting, displayed name, current objective, prior knowledge and next reply. Distinguish hearing a voice, learning an identity and obtaining testimony. Interrupt after first contact, resume, then verify that the character recognises completed actions without awarding undiscovered clues.

For a one-time introduction, dismiss it and leave before touching anything else. Return immediately and after reloading elsewhere. Then make a move, undo it or cycle every control back to its initial value, leave and return again. A familiar scene can have exactly the same puzzle arrangement as a fresh visit. Check the visible prompt and the first usable action on each return. Include a repeat trip with the introduction enabled when measuring transition timing.

## Linked controls and save validation

A setting can be within range on every dial and still be impossible to reach. For a small linked puzzle, derive the reachable combinations independently from the initial layout and documented moves. Compare that set with what the save loader accepts, including valid alternative solutions. Round-trip each reachable arrangement and follow the hints after loading. Verify that unreachable combinations are rejected or safely repaired before they can strand the player.

For a limited undo history, save snapshots after a varied sequence that exceeds the limit. Check the moves just before, at and just after the limit. Reload, undo to the oldest retained state and compare every step with the snapshots. One more undo must explain the limit and leave the board intact. Verify reset still reaches the original start. Include a sequence whose oldest retained state differs from the start. Repeating the same move and its inverse can hide a shifted history.

Return to the starting layout through a cycle of legal moves. Compare it with a fresh board and with a different cycle that ends at the same layout. Preview Undo and Reset before activating either. Check the exact previous state, which history will be lost, and the result after reloading. A preview cached by layout alone can be stale even when the displayed pieces are correct.

## Deductions that survive a reset

For a deduction puzzle, calculate each possible answer’s predicted observation independently of the game. After each experiment, compare the displayed possibilities with the answers consistent with every observation so far. Check an invalid experiment, a repeat, a different experiment that gives no new information and a valid shortcut. Repeat after clearing the apparatus and after reloading a partially prepared experiment. Keep the current setup separate from established facts. If the game requires proof, a guessed answer must stay locked until the observations uniquely identify it. Try a damaged history containing individually legal observations that cannot all be true.

When a scene displays a recorded result beside an editable setup, check both regions in the same rendered frames. Capture a settled result, edit one input, then commit a second experiment with a visibly different outcome. The edit should change the setup while preserving the recorded display. The new result must then replace the old one. This last check catches a frozen display that would pass an unchanged-image test. Exclude unrelated animation from the comparison and verify the same distinction in the spoken descriptions.

## Revisiting optional quests late

Take an advanced save from before the quest existed or omit its new fields in a verified copy. Return to the original giver, try a wrong answer, leave and complete the quest later. Compare the entire serialized progress record before and after. Name the fields allowed to change, including incidental movement, and fail on unexpected additions, removals or edits. Check the new reward, later objectives and exits after a cold load. Repeat without earning the reward to prove the main route remains open.

## Character registers and cross-references

Compare a fresh profile, partial discovery, both routes through a decision and an advanced save. Check whether names, titles, relationships, page totals or empty slots disclose future encounters. Test the link in both discovery orders. Reopen after a choice, reload and restart. The description should reflect what the player actually learned.

If a register lets the player introduce characters, build an independent list of intended matches. Try each eligible sender against every discovered recipient, including themselves, a wrong match, an already matched guest and the correct partner in both directions. Check which signature is pinned across page turns, declines and cancellation. Verify that the reply belongs to the person approached. Reload after a match and confirm one shared outcome, one reward and no change to unrelated quests. Open the register from scenes that permit reading only. A shortcut must respect the same restrictions as the visible action.

Use the index to return to an actionable note from the wrong page after later notes have accumulated. Include two entries with similar headings. Follow the same link before and after a story event rewrites its heading. Check the destination again after reload, including when an unrelated heading starts with the same name. Check the recipient and available actions before following the link, after arriving and after explicit confirmation. Visiting the note alone must leave progress unchanged. Repeat away from the required location and check that cancelling goes back to the original page.

When adding a contextual control, compare its internal action name with existing actions across the game. Check both use and inspect in every location that reuses the name. An early return in a global handler can swallow a valid local command before routing reaches its owner. Run the dedicated location test even if the main story route passes.

Repeat this check for shared panel identifiers. When guidance is enabled, assert that the suggested action is available in the current panel, has a visible marker and activates the intended control. A valid answer from another location may disappear silently when the renderer filters out unavailable actions. Check the optional panel directly, including the alternative route where no choice should be suggested.

Exercise independent pickups in both orders. Include a visit with both items visible, a partially completed task, a reload and the state after one control retires. Check every visible button’s bounds, hit result and keyboard activation against what it displays. Capture the crowded state. Separate screenshots of each item alone can miss a shared slot.

A shared pause flag can be active for several unrelated screens. Verify that a new command belongs to the screen providing the controls. Repeatedly query each screen's actions before and after opening a shortcut, including fixed choice lists and lists with a single exit. Compare order, duplicates, hit targets and keyboard focus. Inspect engine errors even on a successful route. A caller that appends to a shared list may change the next frame or fail on a read-only list.

## Optional actions after a list grows

Leave an optional action pending, unlock several later entries, then return and restore a save. Verify the action appears on its intended entry and disappears on adjacent entries. Invoke it once and verify the correct recipient, updated entry and feedback on repeat visits. Bind the action to its owner. A check against the last page can silently transfer it to a different character as content grows.

After acquiring an item that replaces an earlier one in a shared slot, cross every exit that exposes that slot. Check the rendered label, the object opened by each input, and any instructions in its description against the current milestone. A correct objective and saved inventory can coexist with stale controls. Revisit the original physical source separately to confirm the historical record remains accurate.

When a new destination opens, request travel help from the departure point and distant locations before leaving. Assert both the place containing the exit and the exit label in the final displayed sentence. Follow that instruction. Recheck after arrival and after the next discovery. A shared text substitution that updates old evidence can turn “take the ferry at the harbour” into “take the ferry at the ferry” while a destination-only assertion still passes. Keep historical records, current leads and directions distinct.

Before judging a hint, assert which scene is active. List the places reachable at that stage independently of the full scene catalogue. Test the first locked destination separately. Attempt entry, verify the previous scene and progress are unchanged, and request help there again. After earning access, verify arrival and the new local hint.

For each promised single-device route, start at the title with a clean profile and finish at the latest objective through the viewport. Audit the helpers too. A keyboard dismissal, direct action call, seeded unlock or internal scene jump invalidates a pointer-only run. Wait for visible animation layers to clear or explicitly activate their skip controls before dismissing the message underneath. Verify the destination, earned state and return path. Preserve a separate fast logic suite for branch coverage. Repeat with a scaled or letterboxed window and distinguish injected events from hardware testing.

For puzzles that transform a visible board, compare the intermediate layout as well as the accepted final arrangements. Use a second model that follows individual pieces by position and orientation instead of duplicating the game’s grid operations. Inspect empty cells, overlaps and the order of stacked pieces. Distinct moves may yield identical results. Exercise each such route, undo at the point where they diverge, save and resume. Verify that the controls, visible instructions and evaluation all describe the same transformation.

A local hit test may omit higher-priority input handlers. List persistent controls such as pause, platform overlays and navigation separately from scene targets. Compare their screen rectangles at each scale. Send actual viewport press and release events just inside shared edges and confirm which screen opened and which action fired. A correct hover label alone cannot prove the click reached the intended control.

## Shared controls with different obstacles

When a single input moves several pieces, model their positions together. A wall can hold one piece while another moves, so reversing the control may fail to restore the prior state. For small boards, enumerate reachable tuples and transitions independently. Work backwards from the goal through incoming edges to measure the shortest remaining distance for each tuple. Replay each displayed hint from its actual state and check that it advances the solution. For shortest-path hints, each step should reduce the distance by one. Verify partial blocks, complete blocks, Undo and save restoration, including what happens when a blocked move opens a message.

## Hints after partial success

For a puzzle with several objectives, reach each partial success and ask for every hint tier through the UI. Include returning after a reload, when hint depth may have reset. A shortest-path solver can be correct while the introductory advice keeps telling players to repeat a completed step. Check that advice identifies the remaining work and preserves completed objectives where possible. If a solution requires temporarily undoing progress, explain why. Distinguish the right object arriving at a destination from another object occupying it.

For ordered moves with multiple solutions and a single-step undo, derive the winning sequences independently. Test every reachable prefix when practical. If any win still starts with the player’s moves, check that help continues one of those wins. Otherwise count how many moves must be removed before a win becomes possible. Verify text hints and markers stop undoing at that point, including after a reload. A valid alternate finish should lead to confirmation without replaying a preferred solution.

## Can the player reach every correction?

When several rules overlap, an earlier check can hide a later message even if the puzzle accepts exactly the right answers. Enumerate legal inputs for small puzzles, including incomplete attempts. Derive violations independently from the rules, submit through the player action and compare the displayed correction with the intended priority. Keep one reachable example for each promised correction. For larger spaces, construct examples and include combinations of mistakes. If a message has no example, change the priority or combine the advice, then replay both failing and successful attempts.

## Stale actions and invalid selections

Replay an action from the previous scene after a transition and a selection from the previous panel after the choices shrink. Check both ends of a route. In engines that allow negative indexing, a failed lookup can activate the last option or enter an unrelated scene. Verify that an unknown command cannot submit a choice, start a walk or change the saved location. Follow with a valid action to prove the interface still works. Distinguish deliberate injection into the dispatcher from a sequence a player can produce. If the release build crashes, compare the same trace in a debug build and record the first invalid operation.

## Order-independent choices

For puzzles that accept a set of choices, distinguish the number of successful input sequences from the number of distinct solutions. Compute the expected sets independently of the game’s solver. Before merging equivalent states, play each ordering on small boards, including reversed paths, and compare acceptance, feedback, saved progress and recovery. Include partial selections and attempts to add beyond capacity. If success depends on a drawn shape, check that its visible boundaries and landmarks agree with the geometric rule at the smallest supported scale.

## Choices that change the puzzle rules

When players can compare mutually exclusive offers in the scene, preview both in each order. Keep the first confirmation target and its assistive action. Switch offers, try the old target during travel and after arrival, then withdraw the new offer. Check that inspection, withdrawal and a save before acceptance leave the choice open. Confirm at the physical destination shown by the preview. Compare the committed layout and the restored layout with the last preview. Assistance must respect any choice the design reserves for the player.

If an earlier decision changes a later puzzle, pair identical board states across the branches. Include a position that wins on one branch and fails on the other, then reverse the test. Compare the displayed obstacles, rejection text, hints and save validation with independently derived answers for each branch. Load the two saves in alternating order within one session to catch rules cached from the previous playthrough. Check old evidence and local help after each solution.

## Verifying a network puzzle

For reversible connections, check the play logic by tracing backward from each destination with an independent table of port pairs. Derive this table from the visible connector shapes. Require a match on both sides of each joint. Test edges, row wrapping, isolated loops, a live path reaching the wrong destination and changes outside the connected path. Count valid solutions for each destination on small boards. Verify that changing an unused piece preserves a valid connection and that breaking one visible joint removes progress. Inspect the rendered highlights at the break and after restoring a partial connection. For one-way networks, reverse the edges explicitly before doing the backward check.

## Deduction from partial information

Group hidden answers that would produce the same observations. For each group, derive the remaining possibilities independently from the observations available to the player. Check that hints give the same next experiment for indistinguishable answers and that each outcome retains every possibility consistent with it. Include experiments that reveal nothing. Restore a partial history and compare the displayed possibilities, available actions and hints. Require enough evidence for a unique conclusion before awarding proof, even when a guess happens to be correct. Test every possible answer on small boards.

## Checking the meaning of puzzle clues

For a small logic puzzle, construct an independent answer table from the exact statements shown to the player. Record who each sentence refers to, what it asserts and any negation or exception. Reject unknown wording instead of silently treating it as the opposite claim. Check the number of solutions, the reason shown for each rejected answer and whether the suggested changes lead to a solution. Repeat when a prior choice or translation changes the clues. As a negative control, invert one visible claim without changing the rules and confirm that the check fails.

## Player guesses and puzzle hints

Keep confirmed observations separate from editable guesses. Enter a guess that fits nearby clues but conflicts with the full set, save and reload, then request help. Check each suggested correction against deductions from visible evidence alone. If more than one answer remains possible, the hint should explain the uncertainty or suggest an experiment. For puzzles designed to offer stepwise recovery, follow hints from an empty attempt and a completely wrong one. Record repeated states, hints that require a reset and any correct work lost along the way. Verify undo and the next input after a correction.

## Repeated labels on distinct targets

When guidance proposes recovery, compare the highlighted action with the nearby instruction and explicit hint in the same frame. A correct highlight can contradict an instruction still asking for the next forward move. Check both after each undo, reload and change of assistance mode. Preserve the unaided challenge when guidance is off.

If a clue can describe more than one selectable object, follow each matching choice. Record which object received the input by position or stable identity. Two paths can display the same words so far while only one can finish. Save each path and verify that loading restores the exact selections, their order, the next legal actions and the available recovery. Check whether the most explicit hint distinguishes the right copy using a visible or accessible cue. Follow the hint using the actual controls. Repeat for translations that turn previously distinct labels into the same word and for layouts that reorder the choices.

## Routes that change with a decision

For each alternative outcome, check the same walk before the decision, immediately after dismissal and after loading. A shortcut may open for one solution while another clears the entire area. Compare the rendered barriers with the paths taken and click each newly exposed patch of floor. Test from both sides, interrupt the walk, and resume from an older save inside a new obstacle. Check that the character reaches a safe point without changing the decision. Sample the transition with normal and reduced motion. A flag and a final destination alone cannot prove the route was clear.

### Recovery when a legal move closes the route

For a one-way puzzle, work backwards from each goal using only forward transitions. Mark the positions that can still reach it. Test both a position with no moves and a position that still offers moves but has already lost every forward solution. Save and reload inside the losing branch. Follow the visible hints through the real controls until solved. Include a case where one undo leaves the player in another losing position. Check that advice keeps recommending recovery until a winning choice is available and never sends the player straight back into the branch. Compare the restored history as well as the board.

When more than one route wins, take a longer valid route and ask for help. The hint should preserve that route. Now make several moves that prevent completion. Independently find the most recent point where a solution was still possible. Check the displayed undo count, the named return point and the suggested next move against it. Count player actions, including a jump or a move that changes several pieces in one turn. Repeat after a reload.

## Play consecutive scenes for variety

Play through neighbouring objectives without chapter jumps. Describe what the player actually does, leaving out proper names and art direction. Record how the player discovers the problem, what decisions change the rules, where the interaction happens and how the result becomes visible or audible. Check whether the same sequence keeps returning under different artwork. Keep familiar controls and recurring story motifs. Flag stretches where the next action is predictable before the player understands the situation.

For a revision, compare the entire sequence again. Can the player explain why this activity belongs here? Did something happen in the world that they can point to? A short reaction can carry the story without delaying the next action. Check it while moving, with reduced motion, with sound off, after an interruption and on a return visit. A replayable reaction must never award progress twice.

## Preview, local test and delivery

When a puzzle simulates an outcome before applying it, separate the preview, a successful local test and the actual change elsewhere. Set a correct preview before meeting the prerequisites. Verify what the player can see and hear, what guidance recommends and what remains locked. After a successful test, revisit the destination before delivery. Confirm that only the intended intermediate result exists. Complete delivery, reload and compare the destination, records and any follow-up messages on each branch. A shared success flag can make an effect or a reply appear too early.

When a move can meet the final requirement and enter the goal at once, preview it before committing. Compare three cases from independent fixtures. Arrive with one requirement missing, finish it on arrival, and finish it earlier. Check the visible prediction against the actual transition, including after a reload. A counter checked before the move can reject a valid finish in the preview even when play succeeds.

## Optional puzzle guidance

Replace the known solution in a playthrough with a loop that follows the suggested action through ordinary controls. Check that the marker, hit target and keyboard action agree. Inspect the rendered result on small controls and with focus, hover and accessibility overlays active. Bound the loop and report the state and last move if it stalls.

Start again after a wrong move, a partially selected tool and an undo. Check that advice updates after another hint, a reload and a mode change. Preserve the player's choice between valid routes. Verify that a solved board still waits for any required confirmation and that guidance disappears after completion or when another screen owns input. Compare progress with guidance disabled and time the most expensive hint in live play.

For small puzzles that promise the fewest actions, seed a reverse breadth-first search with every solution for the chosen goal. Derive predecessors from legal inputs, including one-way turns. For equal-cost actions, the suggested move must reduce the distance by one. Check that a solved alternative asks for confirmation without disturbing any pieces. Show the requested destination separately from the destination actually reached. Change the goal while holding the layout fixed and check both indicators.

## Inventory across locations

Compare the bag with the world after pickup, use, transformation, handover and reload on each branch. Check the empty bag and a late save with optional duplicates. Count physical copies separately from catalogue entries. Read both sides of changing documents before and after discovery. Keep future clues hidden and spent evidence readable only where intended.

Try the same action through the bag and the scene from equivalent saves. Compare travel, prerequisites, dialogue, animation and resulting progress. Try again while another screen owns input. Check pause and resume during speech, including sound and focus. Browse the fullest collection with pointer, wheel and keyboard at the largest text size. Check the last partial page, removal of a selected item, return to play and real-time frame pacing.

When players can compare clues, try both selection orders and compare drag with persistent selection across pages. Test the relationship finder with only one half collected, an unrelated entry selected, several matches and the complete collection. A suggested match, marker or heading can leak a discovery even when the action itself is locked. Read the comparison before and after solving its puzzle. Confirm that the action still requires the correct location, approach and any remaining puzzle steps. Cancel a drag outside the window and on focus loss, then release over another entry.

### New scenes for previously earned relationships

Start with a save containing completed relationships from the previous version. Open new correspondence from both participants. Verify the speaker on each line against the script, including the first line when entering from the second participant. Distinguish messages that follow the reader’s perspective from a fixed exchange. Page away mid-conversation, change the selected character, close and reopen. Check that text, attribution and button actions reset together. Complete a new relationship, reload and compare both old and new rewards. A new way to inspect an old reward must work without replaying the quest.

When two views should show the same signed exchange, compare the rendered body and attributions from both entry points at the same scale and language. Exclude changing titles, focus marks and animated decoration. Compare against a different branch as a negative control. Identical empty regions or the same stale reply could otherwise pass. Inspect the reference against the authored text, since two copies may share the same error.

### Switching subtitle languages

Check silent and spoken lines separately. For stable message IDs, compare the translator’s stored source text with today’s script, including clues that differ by a single number, direction or negation. A complete table can still describe an old puzzle. Deliberately change one source while keeping its ID and verify the audit flags it. Treat this as a check for stale references. It cannot establish the translation’s meaning.

When a later scene replays excerpts, count distinct translations once and verify each appearance separately. Compare the ordered playback to an independently recorded list of expected lines, including deliberate repeats. Try a missing, swapped or repeated excerpt that leaves the catalog unchanged. Inspect the replay layout and log for the right words and speaker after a language switch.

List the scope for each language, including dialogue, player choices, hints, interface, logs and audio. Exercise an old save, an unsupported language setting, a missing entry and a language change during paused speech. Check the active line, a past conversation and the next decision after resuming. Selecting a translated response should execute the same action as its original. Verify that the speaker, animation timing, recording and story facts survive the switch. Confirm the intended language persists after quitting and that an untranslated section falls back cleanly.

Test the extracted package with the actual game font and the largest text option. Check the full set for missing glyphs, lost variables, wrap limits and clipping. Inspect rendered examples in every layout, including buttons with number prefixes and history rows with attribution. Time unskipped playback with longer translations and short recordings. Confirm the text stays long enough to read while the voice and mouth still finish together. Ask fluent players to solve wordplay and puzzles without the source text. Track that editorial work separately from technical coverage.

Switch languages between the live scene and its history. Compare speaker headings as well as lines in letters, filmed sequences and logs. A silent message should remain silent, and a replay should keep the right recording and shot order. Check that changing the language never changes which event a saved transcript refers to.

## Where the puzzle happens

Trace a full playthrough and mark where the player learns a rule, makes the decisive move and sees the consequence. Separate direct actions in the scene, inventory use, dialogue, close-ups, full boards and journal pages. Include custom boards that reuse the journal or pause state. A runtime flag can locate candidates for review. Check the actual screen before classifying one. Count puzzles separately from rooms, clicks and commands.

Compare puzzles across chapters with character names, props and artwork removed. Write down the state the player can change, the legal moves, the cost of mistakes and the winning condition. Try applying the earlier strategy to the later puzzle. If it transfers unchanged, check whether the repetition serves a deliberate purpose such as teaching or recall. For a proposed variation, identify a decision the earlier strategy gets wrong and play through that case.

Look for runs of rooms where the scenery merely opens another panel. If the player can already see the relevant objects, try manipulating them in place. Verify that the actors, props and sound react, including on mistakes, and that the changed state survives leaving and returning. Keep close-ups where they enable precision or legibility. Test the same interaction with reduced motion, keyboard and nonvisual controls, and check that any alternate view uses the same state and rules.

For concentric or curved controls, sample the visible track and both edges of its active band at several angles. Round to real display pixels at each supported scale before mapping back to the scene. Check the hub, gaps and rim separately. Click the moving marks themselves, then verify which part changed and which stayed put. A passing test of a large equivalent button says nothing about the smaller physical target.

When the centre has its own action, start drags at the diagonals where a rectangular hit area can extend over the inner track. Confirm that a drag across the angle wrap takes a single step in the intended direction. Compare the live preview with the committed result and cancel once after crossing the wrap.

When an action includes collecting a prop, carrying it and placing it, interrupt each stage separately. Cancel, change destination, pause and reload. Verify where the prop belongs, which step advances the puzzle and what Undo removes. Inspect the moving hand, the source and the destination in the same frames. Check for duplicate or floating props, especially where a character turns. After completion, hit-test the scene again. Retiring an interaction can expand a neighbouring target over a control that still matters.

## Check shortcuts into completed scenes

When a test skips ahead by setting progress directly, compare its visible props, active targets, keyboard order and available actions with normal play and a restored save. A valid record can leave the test scene showing controls from an earlier state. Run the production transition or rebuild the derived interaction list through the same code the game uses. Keep a separate test that completes the activity through real input and checks that obsolete targets disappear. Preserve overlap and reachability assertions when repairing the shortcut.
