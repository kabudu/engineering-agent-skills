# Visual and animation review

Inventory every actor, portrait, prop, camera state and effect. Include idle, turn, travel in each direction, stop, gesture, speech, pickup, transfer, reaction, disappearance and return. Review transitions in both directions, including early reversal.

1. Capture final rendered frames at fixed animation phases. Start with anticipation, lift, extreme, contact, release and settle. Increase sampling around fast movement and near-zero transforms. Include the loop boundary, mirrored views and all animation variants.
2. Lay out equal crops in time order with phase or frame IDs. Keep a full-frame example for scale and context. Inspect at native pixels and normal playing size. Watch the sequence at normal speed with audio and again slowly. A contact sheet can miss a one-frame flash or jerky easing.
3. Trace each limb from its origin to its end. Check silhouette, limb count, joint lengths, mirrored pivots, seams, texture bleed and drawing order. Inspect the space vacated by a limb. Look for old artwork behind it. Check shadows, plant versus slide, stride versus distance, clipping at travel bounds, turns and body scale.
4. Compare hand and prop in the same coordinate space at contact. Check the held object follows its socket until release, then follows its own path. Verify occlusion against furniture, clothing, foreground props and other actors. Confirm one owner and one visible copy at each phase.
5. Inspect eyelid shape at partial and full closure, hair and glasses, mouth corners, teeth, tongue, jaw, portrait crop and speaker reaction. Verify the base painting cannot show a second expression. Check silent and delayed lines, skip, pause, close-up and return.
6. Inspect menus and overlays over bright and dark backgrounds. Look for camera shake, clipped text, hidden targets, cursor mismatch, pop-in, texture shimmer and sudden brightness changes. Recheck in reduced motion. Compare the exposed margins before, during and after a modal. World effects, badges and lights must stay attached to their landmarks even when the active hit map switches to menu controls. Sample positions against the scene art independently of the current input bounds.

For a puzzle seen from opposing viewpoints, use an asymmetric arrangement. Trace the visible objects in order from each end. Keep their world identities fixed when reversing the viewing direction. Choose a move that changes which objects are visible without changing their count. Compare the rendered result with the preview, labels and accessible description. Correct totals can hide a reversed index.

When two faces of one object appear together and control alternates between them, predict each target’s screen position independently of the hit map. Use a move away from the symmetry axis. Check the new active face, keyboard focus, spoken position and pointer response at both the old and new coordinates. Try a delayed activation from the previous face, undo across a face change and reload halfway. Verify which marks belong to each surface before a symmetric final shape can hide an error.

When an interaction reframes the camera, test the last frame before the move, the new framing and the return. Pick points from the visible artwork independently of the hit boxes. Hover and click a landmark near each edge, a patch of empty ground and a fixed interface control. Compare cursor, focus marker, accessible bounds and actual destination. Repeat after a hint and a reload. Check that the actor still leaves the targets visible for every approach.

Where a panel combines permanent instructions with changing feedback, capture the busiest states at the smallest supported window and largest text size together. Show the longest hint, a multi-line refusal and the selected object's name in turn. Inspect the actual gap between the last instruction, the first feedback line and the nearest control. Separate text boxes can fit their bounds while the lines appear joined. Save the failing frame and repeat the same inputs after the fix.

Place a movable marker on each fixed landmark it can share a position with. Check that both are identifiable at the smallest supported display size, including during selection and after restore. Compare any enlarged or cropped explanation with the playable map. Preserve orientation, relative spacing and the number of steps to a relevant edge. Mark any omitted area clearly so a crop cannot suggest a false boundary.

When changing perspective on a playable surface, check which side of each line the player sees. Measure endpoints and landmark centres from the rendered surface independently of the rules. Try the closest misses on both sides, including wrong arrangements. Compare the visible result with the enlarged view, the spoken description and the outcome. For a small set of positions, enumerate every shape. If a thick stroke hides a distinction, provide a readable sign or text equivalent.

When the player solves a puzzle by comparing positions, test the comparison during selection. Put a correctly aligned pair next to a near miss. Capture the same edges at rest, hover, keyboard focus, selection, cancellation and after a move. Verify the intended match remains visible while deciding which piece to move. Compare the rendered endpoints with fixed landmarks at multiple scales and in reduced motion. If selection shifts the apparent answer, use an outline or a separate handle, or keep a clear reference at the original position.

## Direction previews

Compare the rendered arrowheads for each affected piece against an independent list of origins and destinations. Include unmoved pieces and verify that no arrow appears there. Test each direction at multiple scales. Sample the angled strokes away from the shaft and shared corners so an arrow pointing sideways cannot pass as one pointing up. Check the landing against the preview and verify that previewing alone changes no puzzle state.

## Crossing a stationary piece

Sample the whole arc in both directions. At the highest point a mover may clear its neighbour while clipping a label above it. During takeoff and landing the trailing edge can still cut through the neighbour. Compare the stationary piece and nearby labels against the settled board at each sample, including the edges between slots. Reverse the direction to expose occlusion caused by draw order. Verify a visible change in the flight path itself so a covered screen or disabled animation cannot pass. Check the reduced-motion result against the settled pose separately.

For an animation confined to one slot, fill adjacent slots and vary placement order so every piece lands in each position. Freeze unrelated motion. Capture the settled board for that move, then compare every animation frame against it outside a fixed rectangle around the destination. Include instructions, totals and controls in the comparison. Require visible movement inside the rectangle and an immediate settled image in reduced motion. Set the rectangle from the layout before sampling so it cannot grow to hide an excursion.

## Showing a player’s solution

When several arrangements win, inspect the first success frame the player can read. Check whether the final move is visible and the result preserves the player’s exact order and orientation. Capture different winning paths with the same endpoint. At each fixed position compare repeated labels and expected differences within one scale. Inspect the reference text and any invariant positions separately. A generic success message or a single example solution can conceal a missing last piece or a rewritten route.

## Reading a puzzle through scenery

For a small set of arrangement-dependent signals, derive each expected display from an independent description of the rules. Exercise every arrangement, including unsolved ones. Sample the rendered result after the frame has been drawn, using the viewport transform to locate each signal. Check known off and on examples at both display sizes. Repeat with the target hidden, then discovered. Compare what the player sees to the accessible description. A shared calculation can make two views agree while both are wrong.

Inspect the whole composition too. A bright sample cannot prove a symbol is readable. Check adjacent light spill, a character walking in front, highlighted controls and success text obscuring the result. Confirm the reward remains understandable when motion or sound is disabled.

## Reversing a move in progress

If Undo reverses a moving piece, capture the composite immediately before and after the input at the same animation time. Check the piece, its carrier and stationary neighbours. Repeat during pickup, travel and placement. A second Undo may refer to an earlier move by a different piece. Verify that it starts at the correct endpoint instead of inheriting the first reversal’s elapsed time. Compare the final layout and saved state with the original. Check the idle position of an empty carrier before the first action.

Also interrupt an occupied trip with an empty return. The passenger and carrier may share a position at interruption and need different destinations afterward. Check each before the input, at the same timestamp after it and at rest. If focus or help markers move across the sampled area, isolate the moving pictures for the continuity comparison and inspect a separate composite with the markers enabled. Include evidence that the pictures actually moved.

When a game accepts several moves while the first is still animating, distinguish the visible move from the last accepted move. Start one move, queue a different piece and undo before that piece starts. At the same timestamp, check that the first piece stays in place and the second never departs. Let the first finish and compare with an isolated single move. Repeat with two rapid undos so the second press reverses the visible piece. Compare the final picture, saved progress and next available actions with a fresh start. Include a control run that lets both moves finish.

## Stopping beside interactive objects

Check for accidental tangencies in the composite. A bright fixture touching a hat can read as part of the costume. A companion’s tail behind a shoulder can look like a new limb. Compare the empty set and occupied frame at the smallest supported size. Scrub through idle and speech extremes and check both approaches. Preserve intentional contact such as feet on a ledge while separating unrelated silhouettes. Recheck readability and hit areas after moving or scaling an actor.

Test label clearance and movement together. From each authored stop, focus every target and reveal all markers, including those of neighbouring objects. Compare the name, shadow and icon against the player, other actors, clues and unlocked controls. When a stop changes, verify it lies inside that room’s actual walking boundary, approach it normally, save there and reload. A stop just outside the boundary can look fine in a still and jump on load. Include the original failure as a negative test.

Walk to every hotspot from both directions. Repeat from the exact interaction position while facing away. A zero-distance action can skip the turn that normally runs at the end of a walk. Check that the actor turns toward the target without stepping and the action fires once. Inspect the frame after the character settles and again after closing the interaction. A valid click target can still place the player over a companion’s face or a clue. Keep the approach position separate from the point the character should face. Verify gaze, feet, nearby silhouettes and the next clickable target together. Recheck after a character or prop changes position.

For a close-up opened by a separate control, put the control and the depicted object on opposite sides of the actor. Enter from the object and from the control, then close the view without making another move. Compare the first uncovered frame and the settled pose. The actor should face the subject of the interaction even if the control sits on the other side of the screen. Another click can conceal an incorrect turn.

When a status effect changes a character’s visible height without changing their floor position, test the same stopping points with the effect off, at both extremes and in reduced motion. Check the full range of the head against painted details, including thin supports that can appear attached to the character. Verify the rendered result after approaching from either side and after resuming. A valid floor coordinate alone cannot establish clearance.

## Review staging across the playable world

Compare existing areas alongside new work. Hide names and look for a repeated horizon, an identical walking strip and rows of unrelated objects at a single depth. Separate repetition that helps navigation or serves a puzzle from repetition that flattens the space. Record where an existing scene needs a change and what that change should let the player see or do.

Review the first controllable views in travel order as well as by location. Include the reverse route and shortcuts. Compare the actor’s silhouette, depth and gaze against the door just used, the first useful landmark and the intended next action. Repeated staging can orient a player on a return journey. Change it where it hides a clue, points out of the scene or makes different arrivals look interchangeable. Check for an unintended step or turn as the transition ends.

If the game restores the player’s pose, turn in place, save, leave and reload from disk. Check facing and position independently. Compare an older save without orientation and a save with an invalid value. A test of position alone can miss the actor facing away from the action.

Check the composition and movement separately. Changing an actor’s stopping position cannot by itself change the painting. For a receding route, compare apparent character size against nearby doors, sample the whole walk and check draw order when crossing another actor. Use actual clicks on the painted details as well as scripted poses. Revisit with later characters, acquired objects, new interface controls and older saves. Check both sides of the walkable boundary after changing it.

For games that save an exact position, keep two kinds of old saves after changing the floor. Pick one spot that is still clear and one now blocked by visible scenery. Classify them from the old and new scenes independently of the movement code. Confirm that the clear position survives, the obstructed one resolves to reachable ground and neither drifts on a second save and reload. Walk away from both with normal controls. A test demanding that every old position move can encourage unnecessary teleports.

Test bare ground separately from object interactions. An object can send the actor to a valid destination even if the pointer handler ignores direct clicks there. At every newly reachable depth, click unobstructed floor through the normal viewport, check the requested destination and wait for arrival. Click just beyond the floor against the intended wall behaviour. Include points on both sides of any old screen-space cutoff. Check a nearby object still takes priority.

When scenery projects into a path, test the space between valid stops. Walk both ways from each entrance and between targets across the obstruction. Redirect mid-stride and restore a save from the old floor. Check foot clearance along each segment, changes in stride and facing at bends, and that only the final target triggers an action. Confirm the actor leaves the next clue visible.

For free movement, add ground samples at both ends of every slope, either side of each bend and along the front edge. Combine them with authored stops. Sweep ordered pairs using the actual path follower and check whether a save at each intermediate position would resume at the same point. A straight segment can clip a curve even when its endpoints are legal. Replay a failing pair on screen and verify a real interrupted save as well.

For a character passing behind scenery, capture the same frame with the character elsewhere and at several crossings. Compare a patch above the edge where the character must appear and one below where the scenery should be unchanged. Include any opening through which the character should still show. Keep camera, lighting and animation phase fixed. Checking the hidden patch alone can pass when the character disappears entirely.

## Check painted detail at delivery size

Measure source pixels, imported texture size and the largest on-screen use of each important painting, including inspection views and camera pushes. Review the most enlarged details at native display size. A large screenshot can contain a small texture stretched to fill it. Distinguish an intentional low-resolution style from an unintended loss of detail.

If detail is missing, check import limits and find the original layers before repainting. Preserve the source. Verify any higher-resolution replacement in motion and recheck alignment, transparency, loading time and texture memory.

Also check the smallest on-screen use of a detailed sprite. A high-resolution source drawn very small can turn fine paint into speckles or make thin contours flicker. Compare identical native-size views on the packaged renderer at rest and in motion. Check texture filtering and mipmap generation together. For painted assets try a filtered reduction and confirm that outlines, small clues and transparent edges survive. Preserve deliberately crisp pixel art.

For a repeatable comparison, sample adjacent-pixel luminance differences inside a known smooth surface, away from its outline. Calibrate on matched broken and corrected captures and keep the threshold specific to that view. Independently check a salient detail and silhouette. A blank patch or excessive blur can also produce a low score.

## Match moving figures to painted light

Compare a standing figure with neighbouring objects at several points along the path. A small contact shadow can hide a missing cast shadow. Check direction, length, tint and softness against the scene’s light sources. Watch the shadow at a planted foot, a raised foot, a turn and a change of slope. Try both directions of travel. Flipping a sprite should leave the sun in place.

For a walk on a changing slope or at changing scale, track the sole relative to its supporting surface from touchdown through lift-off. Check contact throughout the stance, including the first and last steps. The body can translate and rotate while the planted contact stays fixed. Sample the other foot at mid-swing to catch a slide without lift. Compare the rendered contact against terrain features as well as checking animation coordinates.

Separate paint defects from motion defects. Inspect the background alone and with the actor moving. Retouch a fixed seam on a separate layer. Fix a sliding or detached shadow in the animation or renderer. Retest in the playable view, including places where foreground objects or the interface hide part of the shadow.

## Example regression

A resting sleeve was baked into a scene. The animated arm passed every joint constraint while both sleeves appeared in the final frame. Check the resting region *and* the moving elbow at the same phase. For a fixed camera, sample small regions of the rendered image and compare colour or silhouette coverage against reviewed examples. Calibrate on idle, the broken build and a repaired build. Under camera motion, transform regions from actor space or use aligned crops. Document thresholds, rendering scale and their limits. Preserve the before/after frames. Recheck the full scene whenever art or lighting changes.

## Comparing renderers

Confirm each image contains the intended visible subject before comparing pixels. A logically active scene can still be hidden by a fade. Check a landmark and a feature that changes between poses. Two identical captures of a transition are a failed setup. Wait for the reveal before freezing animation, then recapture both sides.

When art changes, check whether a pixel test still measures the visible state or merely the previous palette. If a surface covers an object, compare each covered region with an independent sample of the same material visible in that frame. Also check that the underlying object is absent. Exercise both directions, including earlier and later saves. Require a clear difference between those states so an empty or uniformly dark capture cannot pass.

For repeated thin strokes, measure each stroke separately. A renderer can distribute a single stroke over different numbers of pixels at different scales. Sample a narrow band along each expected line and count distinct positions along its length so a thicker neighbour cannot compensate for a missing line. Verify real captures at each scale, then mask each stroke in turn on a test copy and require a failure for every omission.

Freeze the same simulation time, animation phase, camera, settings and input state in each build. Capture into fresh folders. At readback, assert the expected screen and check for focus-loss menus or unexpected overlays. Require the same complete set of image names and dimensions before computing differences. Inspect the composites and local detail, especially text, thin strokes, alpha edges and lighting. A low whole-frame error can hide a missing cursor or a covered scene. Keep image readback out of performance trials.

### Reflections and paired views

Use an asymmetric pattern with landmarks on and off the reflection axis. Check that the first stays fixed and the second changes sides. Compare rendered markers and text independently of the solution function. Try the same arrangement in both views, then reload and recover from the wrong view. Keep an undiscovered reference hidden in both words and pictures. Give small graphical targets a larger labelled control and verify that either input changes the same component exactly once.

### Deforming artwork

For a mesh intended to stay flat, sample motion through an entire cycle and combine extreme expressions with those poses. Compare each triangle’s signed area with its rest pose to catch unintended folds or collapsed faces. Inspect the actual composite at the smallest size, including any secondary portrait. Correct triangle orientation alone cannot prove a natural expression.

When optimising a mesh, compare old and new vertex positions across the cycle and all expression extremes, then compare the rendered results. A correct CPU array can coexist with a stale GPU buffer or clipped bounds. Test the first pose, a repeated pose, a changed pose and a return to rest. Measure the cost of the changed operation separately from full frame intervals.

## Check what should stay still

A mesh can keep every triangle facing forward while stretching a neighbouring feature. Compare open, partial and closed expressions at the same head pose. Track stable landmarks such as the eye sockets and the base of the ears relative to the head, accounting for intended motion. Check the result at gameplay and portrait scales. Verify that each capture contains the character after the transition and that the expression actually changed.

## Preview and execution

Compare the physical object in the scene with its close-up, instructions and keyboard order. Use asymmetric values so a swapped pair is visible. If a clue describes spatial relationships, check that the same directions make sense on the interactive surface. Read both sets of rendered indicators independently after a partial move, a wrap and a reload. Identical starting values or a solved screenshot alone can hide a reversed mapping.

When a drag preview changes the size or shape of the object, check the result under the original drag handles. Compare the held frame with the released frame across the full transformed object, including labels between highlighted areas. Mask only intentional differences. Verify that cancel restores the original controls and that release does not briefly replay a move already shown in full.

When a control previews several changes at once, capture the display before focus, during the preview and after activation. Derive the expected changes from the player-facing rules. Check that focus preserves the current values and marks every affected target. Compare each predicted direction with the actual change and check that unmarked targets stay put. Include a mixed case where one value rises and another falls. Move focus to an unrelated control and verify the prediction clears. Repeat with keyboard focus and pointer hover.

Leave focus on the last control after solving a puzzle that needs a separate confirmation. Check the very next frame and the settled display. A forecast of another move must not obscure the completion cue or prompt players to undo their solution. Move away from the solution, return and reload. Verify that the preview and confirmation prompt each reappear at the right time.

When the player controls a target and an area of effect independently, verify both on the same frame. Hold the area fixed and move the target, then change the area without moving the target. Read the target marker, the affected objects and any count independently. Include edge positions and areas that cover everything. Check that pointer shortcuts preserve the other setting and that a failed attempt lets players see and correct their previous choice.

For an aiming guide, route preview or predicted landing, check sightlines from every control position once the character arrives. Compare the farthest reachable markers and all alternate routes. The controls may remain readable while the character hides the feedback needed to use them.

Independently mark the expected checkpoints in play space. Sample the actual moving object there and at its destination in the rendered build. Distinguish the object from a static guide or a success flash. Check that its interaction moves with it, that the previous target retires and that a skip, reload or exit mid-action leaves exactly one usable result. Verify reduced motion conveys the same outcome.

## Returning to altered scenery

When progress adds or moves a large prop in an earlier scene, compare each arrival point, restored position and interaction stopping point against the prop at both ends of its travel. Inspect a composited frame before moving and another after approach. Keep faces and actionable details readable. Check secondary inspection and focus markers against the visible prop in motion, with reduced motion and after reloading. Passing a center-point click alone misses a character covering the clue.

After moving a fixture, check effects activated elsewhere or much later. Visit before the trigger, activate it through play and return. Compare each intended endpoint and the vacated area at the same animation phase. Check how the effect meets the object, including the last few pixels of travel. Save and resume, then repeat with reduced motion. Shared coordinates can prevent drift in production, but verify the attachment against the actual artwork independently.

When repetition carries meaning, check each pass and the quiet interval between passes. At the return entrance, compare the same phase on successive passes with the interval where the cue is absent. Look for occlusion midway through the path, including the actor’s head and the cursor label. Verify that reduced motion preserves the meaning through a still, caption or persistent record. Two identical frames prove little unless the cue is visible in both and disappears when expected.

## Interrupting a moving indicator

If motion reveals a clue, check the first visible movement, the overshoot and the resting pose against an independent answer. Start from neutral in both directions and include a tie. A decorative anticipation can tell the player the opposite answer for a frame. Interrupt a reset, replay with reduced motion and reopen a save. Check that players can distinguish an untested arrangement from a tested tie and recover the same deductions from the history.

When reduced motion also changes the lighting, test timing and outcome separately. Within reduced motion, compare the first result with a later settled frame under the same lighting. Across modes, identify each moved object and its destination independently of the background. Include a deliberately wrong placement to check that the comparison still catches a misplaced object. Two unchanged frames can also mean that the move never appeared.

When an input changes a target immediately but the rendered indicator moves over time, send a second input during that motion. Try both directions, reset and a move that reaches a limit. Compare the visible position just before the input with the new animation’s origin. Starting from the previous target can produce a jump even when every saved value and final pose is correct. Verify the settled value, instant reduced-motion path, disabled or redundant input sounds and resume during motion.

When a number, dial and moving object describe one quantity, compare them in the same frame during forward travel, reversal and reset. Allow for rounding at the displayed precision. Include a boundary where a digit rolls over. If one display intentionally shows a destination, label it as a target. Check the settled value after restoring a save made in transit.

For a swap, include a long crossing over an untouched item. Sample the visible bounds of all labels, including the stationary one, throughout travel. Check that a bystander stays still. Interrupt the crossing with a second swap and with reset. Verify the displayed order after settling and restoring. If the logical arrangement changes immediately, wait for the visual result before announcing a match.

## Following a relocated character

When an interaction moves a character onto another clickable object, test both targets independently. Click the character at its visibly occupied position, then the supporting object and the vacated position. Check hover labels, inspection, keyboard focus, approach direction and hotspot markers. Repeat after an early dismissal, a room revisit and a save reload. Verify that loading a pre-move save restores the original layout. A test that clicks the centre returned by the hit map can keep passing after the character moves away.

## Checking modal layouts

For a centred stack of actions, compare each rendered button midpoint against the panel centre. A narrow secondary action can inherit the left edge of a wider primary action and still pass every click and containment test. Check the single-action and multiple-action states at both UI scales. Use the intended alignment for each state and allow for pixel rounding. Inspect the composited frame and exercise dismissal and reopening to verify placement and focus together.

## After a prop is released

Follow the prop until its former support has finished moving. Capture contact, separation, landing and the return of the support. A prop can fall correctly and then rise when the launcher resets because its position still uses the live parent transform. Compare the final contact point with a stationary landmark, including on an instant finish and a restored view. If possible, replay with a different return speed and verify that only the support changes.

## Clearance around pointed shapes

A stroked corner can extend past every vertex of a moving illustration. A sharp miter join, rotation and fractional scaling can consume a small gap beside stationary text. Freeze the first visible pose, the closest approach and the settled pose. Compare the entire label and a narrow margin with an empty control at the same scale. Inspect changed pixels in context to distinguish a stroke crossing the margin from a covered glyph. Repeat at fractional scale and with motion reduced. If the outline intrudes, adjust the join, silhouette or motion and check again with the same margin.

## Repeated parts and drawing coordinates

When a loop draws matching assemblies, check each connection in the rendered frame, including the last iteration. A local transform used for one detail can carry over to the next assembly even when every computed joint is correct. Inspect the span between the anchors during rotation and at rest. Choose a sample band clear of trim, shadows and other parts. Include a pose that opens a visible gap if the connector disappears. If possible, reverse the draw order in isolation and check whether a missing part follows the order or the side.

## Reading silent performances

When a caption describes a visible sequence, cover just the words in the final composite and ask a reviewer to describe what happened in order. Compare against the caption, including reversals, refusals and punchlines. Check an early frame before the reversal as well as the completed pose. A final screenshot alone can pass when every beat appears at once. With reduced motion, verify the static alternative conveys the same meaning. Check the full silhouettes on both sides of the text panel after each approach.

## Nested messages after rendering changes

When an action opens a message and changes the scene at the same time, capture the first response with the message still open. Can the player see the intended feedback before dismissing anything? A brief effect can play entirely behind an opaque panel. If it carries meaning, show it on the panel, move it into view or cue it after dismissal. Check the lasting change separately after closing, on reload and with motion reduced. Reopening a receipt should never grant the reward twice.

If an overlay skips drawing the world behind it, capture its edges before, during and after a nested hint, rejected action or confirmation. Check that hidden controls stay hidden and that dismissing the message restores focus and the working state. Compare fixed landmarks outside both panels in the same viewport. Mask deliberate animation or lighting changes. Include the transition back to the world after closing the whole overlay. A screenshot cropped to the message misses flashes at the edges.

## Reading the same instrument in two views

For a puzzle solved by matching visible edges, measure the joins in the final image. Compare the intended arrangement with the closest wrong one at the smallest supported size. If the set is small, score every arrangement by its worst mismatch and verify that the intended solution is distinguishable under the same tolerance. Check the underlying marks again after selection, hover and magnification. Decoration or a raised piece can make the correct join look broken. Keep the measurements independent of the internal answer key.

When a puzzle has a close-up and a smaller instrument painted into the scene, compare both at initial, partial, solved and restored settings. Dismiss the close-up before capturing the scene. Read the displayed values independently from the final pixels or by inspection. Reject ambiguous readings. A test that checks the game variable twice will miss a dial frozen in the background art. Keep an example with the original static art as a negative control. For moving, finely detailed props, compare consecutive frames near the smallest rendered size and verify the exported texture’s mipmaps and filtering if fine details sparkle.

For a pointer moving over a graduated scale, sweep every marked value using the actual control. Read the pointer direction separately from numeral legibility. Inspect the ink under the pointer, especially on diagonals and at the smallest supported size. A correct angle and matching text readout can still hide the very number the player needs. Verify the return sweep and intermediate transfers between linked instruments.

For a bank of indicators, test each position independently. A reversed row can still pass all-off and all-on checks. Use asymmetric patterns and include a transition that turns a light back off. Enumerate small input sets where practical. Derive the expected pattern from the puzzle rules independently of the renderer, then compare positions as well as counts. Check that collecting an adjacent reward leaves the correct pattern visible.

Exercise every possible connection on small boards, including wrong answers and shortcuts between distant points. Check the full width of each line against key legends, labels, symbols and focus marks. Compare the readable parts of each symbol with an empty board. Place legends beyond the reach of the lines where possible. If a visible shortcut shares a control, click both the legend and the main control and verify that each performs the same action exactly once.

When the player draws a path, check the rendered connections as well as the selected points. Trace a partial path, change an endpoint, finish it and reload. Compare the segments with the unmarked artwork in each view, including any closing edge. Check that deselected segments disappear. If the outline determines which objects count, verify the same landmarks lie inside and outside after projecting onto an angled surface.

For ordered objects shown in two views, capture both views after the same move. Read the identity in each occupied position, including which end is accessible, and check empty positions too. Include two layouts with identical counts but different contents. Close and reopen the detail view, reload a partial move, undo it and repeat at the smallest supported size. A colour sample can validate order, but inspect the silhouettes separately to verify that players can distinguish objects without colour.

## Checking alignment against a fixed target

When a puzzle requires absolute alignment, move every part the same distance away from the target. The parts may still fit together and look solved. Check that a stationary reference distinguishes this near miss from success in both the close-up and the room. Read each part against that reference in the rendered image. Include the smallest adjustment, the extremes and an asymmetric setting. For a sloped or tilted surface, follow the projection of the surface when sampling positions. Confirm the reference stays visible and stationary as the parts move.

## Keeping interactive clues visible

Leave the pointer on the object that opened a close-up. Dismiss the close-up and capture the scene with that object hovered, keyboard-focused and marked by persistent accessibility cues. Compare with an unobstructed frame. Check that labels, focus rings and markers leave the clue legible in every state, including the result of a successful action. Use the smallest supported viewport and largest text. A reachable target can still hide the information the player needs.

Check character markers against the full motion of the eyes, brows and mouth. Freeze the same pose with markers off, on and focused. Repeat at the extremes of speech and idle motion and during a blink. A label can be readable while the marker hides a reaction. If that happens, move the marker to a stable part of the costume or body, keep the face clickable and verify both targets still select the speaker.

Where players can reveal every target, freeze the scene and compare each focused label with the other markers hidden and visible. Check the rendered text, especially when neighbouring markers draw later. Then check the reverse direction. Does the label conceal another marker or a clue painted on the scene? A label moved clear of a symbol can land on an unmarked puzzle detail. Recheck the original puzzle evidence as well as the interface, at each supported scale.

When an object becomes a readable working surface, repeat the marker comparison after the change. Its own marker may now land on text inside its own valid hit area. Crop the rendered clue, toggle all markers with no hover and compare the letters. Include a control crop where a marker must appear so a disconnected toggle cannot pass. Repeat with focus and after restoring the active surface.

## Collecting output from a machine

Separate completion of a process from collection of its product. Capture the source, output slot and inventory before processing, while the product awaits collection and after transfer. Interrupt the handoff, then reload on either side of the moment ownership changes. Inspect the actual scene after closing any confirmation. A collected item can remain painted in its slot or a machine can still ask for collection even when inventory and save data agree. Verify that an unclaimed product stays recoverable and a claimed one cannot be collected twice.

When checking that a reward appeared, include a failed attempt that leaves a panel or dimmer over the expected location. A large pixel difference can come from the dimmer alone. Confirm the room is visible, then identify the reward by details in distinct locations. Measure those details against a clean capture at each supported scale. Try the empty scene, the covered scene and versions missing one detail at a time. The test should reject each of them.

## Reading layered status indicators

Check the symbol and its background independently. A bright check mark, a reflection or a border can cover the very pixel chosen to measure the fill. Inspect the samples on both states at gameplay size. Choose a patch that stays inside the fill in every state and separate points that distinguish the symbols in greyscale. Test two broken examples, one with the correct symbol on the wrong fill and one with the correct fill under a stale symbol. Each should fail for its own reason. Repeat after rescaling and restoring progress.

## Sampling a letterboxed scene

Identify which image the test reads. A window capture can include borders that the viewport texture omits. Use the window transform for window events and map pixel samples into the captured content rectangle. Verify the mapping against a known landmark away from the centre at both matching and mismatched aspect ratios. Sample the result during its confirmation as well as after dismissal. Keep the same frame and change only the coordinate conversion when diagnosing a false failure. Never relax the colour threshold to compensate for a displaced sample.

## Comparing repeated symbols

Test both a known match and a known difference in the same capture. Verify that each symbol is visible before comparing masks. When a symbol appears at different fractional pixel positions, measure the rasterisation difference separately from changes in identity. Limit any tolerance to the affected axis and require coverage in both directions. A partial symbol can fit inside a complete one. Keep exact checks for aligned copies and repeat the negative control at every scale.

## Verify the view from the actual stopping point

An image test that positions the actor out of the way can pass while a normal interaction hides a clue. Use fixtures to initialise puzzle state. Reach the control through player input from each approach, close the panel and read each visible indicator in the occupied scene. Repeat immediately after confirmation and after loading. Keep a known obstructed capture as a negative control for the image check.

## Reading a rotating pointer

Test a one-step move across the wrap point in both directions. Inspect intermediate frames for a full revolution in the wrong direction. Interrupt the move with an adjacent control that also drives the same pointer. For a small dial, sample a band between the hub and labels along each candidate bearing, compensating for perspective, scale and borders. Require a clear winner over every other bearing. Include a blank face and a face with a second pointer as negative controls. A bright sample at the expected angle alone can accept both an old painted hand and its moving replacement.

For coupled motion, interrupt a move affecting A and B with one affecting B and C. Sample all three at the same timestamp before and after the input. B should continue from its visible pose, C should start from rest, and A should finish on its original schedule. Repeat with Undo before the second move settles. Check the completion time as well as the final pose. A shared timer can restart an unrelated part without changing its destination.

## Distinguishing places

Start with the intended player experience. List which places should feel related, which boundaries should signal travel and where repetition or disorientation is deliberate. Agree on a landmark or other cue for each decision the player must make. For a deliberately repeated layout, check whether players can still find the required exit or recognise a meaningful change.

Compare destination entrances, later rooms and return visits together at thumbnail size with names and interface hidden. Shuffle them. Ask a reviewer to group scenes by place and identify each room’s purpose from the image. Record confusions and the cues used. Repeat in greyscale to expose dependence on colour. Keep a shared illustration style, give each destination recognizable construction, materials and light, and give each room a distinct silhouette or activity. A different prop on the same stage can still imply the same building.

Check for a pattern across the whole game. Include ordinary interiors with different purposes from each destination alongside the starting area. Let reviewers answer “unsure”. Tally guesses by intended destination, keeping “unsure” separate. If several destinations are repeatedly mistaken for the same place, look for a shared layout, doorway, trim or lighting setup that signals that place. Keep the common art style and change the misleading cues at their source. Recheck affected interiors alongside the original location and a previously clear example. Add new areas to this comparison as the game grows.

Where several places offer the same service, compare those rooms directly. Show two familiar places with one example of each, then shuffle unlabelled views of their shops, clinics or other shared facilities. Ask which place each belongs to and what players can do there. Score the two answers separately. Include the starting area as a possible answer to catch later scenes that inherit its architecture. If players recognise the service but put both rooms in the same place, keep the interaction readable and revise the surrounding structure. Retest both questions at gameplay scale.

Check where players think a room connects. A unique facility can still look like part of the starting building. When geography should be clear, enter through normal play and ask a first-time reviewer where they are, what lies outside and how they would return to the starting area. Record their prediction before they use the exit or open the map. Compare it with the actual route. If the room implies a false connection, inspect the threshold, sightlines and recurring architectural details on both sides. Recheck the outward and return journeys after changes. Preserve intentional surprises and test orientation again after the reveal.

Run a second pass within each place. Include the most similar pair of rooms and a repeat visit to one of them. Ask the reviewer to find a particular room again and point out what guided them. Repeat once a temporary character, objective marker or collectible has gone. Record wrong rooms separately from wrong destinations. A player can recognise the district every time and still keep entering the wrong workshop. For persistent spaces that need to be recognisable, preserve a cue such as a stepped floor, roofline or distinctive work area across state changes.

Play the approach, crossing and return at normal speed. Check the view from the actual spawn point and the reverse angle. In a 3D or procedural game, sample several camera directions or seeds. Listen for changes in ambience, surface sounds and acoustics. Repeat muted and with the normal interface restored to check whether markers obscure a landmark. For audio-led games, run the equivalent recognition test using sound alone.

Record the expected location, the reviewer’s guess, the cue they used and any wrong turn. If testers repeatedly confuse two places that should be distinct, revise the layout, skyline, material or landmark causing the confusion and repeat the comparison with a fresh reviewer when possible. Separate an internal art review from evidence gathered with first-time players.

After a repaint, compare the playable composite with the old frame. Check entrances, foot contact, moving light sources, target centres and edges. Test before and after collecting painted objects and after reload. Recheck any patches sampled from the old scenery. A logical hit test can pass with the control over empty space.

## Check intermediate images when paths converge

Some puzzles let different inputs reveal the same picture. Capture the editable surface, the result of the player’s operation and the final reveal separately for each path. Identify which details must differ and when they should become identical. Read the rendered marks against an independently specified example at each supported scale. A check of the final picture alone can miss a machine that always displays the same input. Try swapping the intermediate captures and require the check to fail.

## Keep state changes out of the base painting

For local lighting, compare the source, its intended subject and an area that should stay unchanged. Hold actor position and exposure constant and sample the same patches after transitions settle. Check that another light stays off and that the illuminated detail remains legible. Check the path against the visible interface too. New foreground scenery can force an otherwise clear walk under an inventory bar.

Review the idle background alone before approving an illustration. Then place the idle, active, stopped and restored composites side by side with the same framing. If a machine emits light, liquid, smoke or debris on activation, ensure the base layer does not already show that output. Check that motion reduction still leaves a distinct active state. A test that only measures the difference between frames will miss a permanent false signal visible in both.

## Match descriptions to visible details

When a line describes something the player can see, list its checkable claims about count, direction, order and distinguishing marks. Have a reviewer independently describe the object in the playable frame before showing them the line. Compare that observation with speech, subtitles, journal and close-up views at the smallest supported size. Check mirrored views and sample motion where a moving piece could hide a number or change the apparent count. If the discrepancy is an intentional clue or a character is lying, verify the player can discover the reason. Otherwise correct the inconsistent source and repeat the comparison after reload.

## Whole-game creative review

Once every location and ending is playable, repeat the review in campaign order. A good isolated encounter can feel repetitive between two others. Include hubs, travel spaces, optional areas, alternate outcomes and early scenes that passed before the rest existed. Compare each area against the closest neighbour and a similar space elsewhere.

Before showing names or screenshots, ask what the player remembers, who wanted what, what made them smile or pause, how they would get back and why the solution worked there. Record actual responses separately from designer intent. Look for a recognisable personality, a distinctive silhouette and route, a comic or emotional beat appropriate to the moment, and an action linked to local clues. Check whether a puzzle could move unchanged to another setting. Preserve deliberate quiet and useful recurring rules. A decorative change alone cannot fix a repeated experience.

Reconcile a review register with the full world inventory. Track whole locations separately from individual spaces. Include build identity, evidence, findings, changes and replay. Reopen affected comparisons after revisions. Coverage checks can find missing or stale records. Creative acceptance needs judgement in context.

## Check overlapping motion in the final scene

Watch moving props against every nearby character at normal speed. Freeze the approach, the nearest pass, release and follow-through with the full silhouette visible. A line on a different depth plane can appear to grow from a face or hand for only a few frames. Check facing, walk stops, camera crops and the reduced-motion pose. For unintended contact, change the blocking or trajectory and replay. Where practical sweep the path against the vulnerable region in screen coordinates and keep before and after captures. Geometry alone cannot show which object a player sees as the attachment point.

## Compare motion at each viewing scale

When a mechanism works both in the scene and in a close view, check the clearance of the rendered pieces independently in each. The spacing, outline thickness and arcs can scale differently. Sample each path through its closest pass, including the return trip. Measure the gap between visible edges. Where Undo should reverse a move, compare the same piece at complementary phases and try reversing midway. Check the actual image at the smallest supported size, including the player's standing position. Switch views between a move and its reversal and verify a single shared history.

## When several objects can occupy one position

Check each object alone, then put all of them at one position that also contains a permanent feature. Repeat with each editing layer active. At the smallest supported size, identify every object and the fixed feature independently, including without colour. Check the accessible description of the shared target. Move one object away, verify the others remain and check for a stray copy elsewhere. Switch layers and try a queued or retired action for the same coordinate. It must not silently edit a different object.
