# Where should my eye focus?

[Open the interactive study](index.html) in a browser from this checkout.
Focus a version and use the left and right arrows to compare. Tap a detail
to zoom in on it or use **Full size**. Escape returns to your place.
The [UI skill](../../template/.agents/skills/ui-craft/SKILL.md)
and [short case notes](../../template/docs/ui-judgment.md) travel with each
generated project. These research materials stay in the starter.

## What the owner contributed

A recurring weakness in these two products was that every individual addition
had a good local explanation. A changed setting deserves a Reset. A merge
deserves a preview. A new way to choose a folder can reuse the existing
dialog. Enough individually reasonable decisions left the user to work out
which of them mattered now.

The owner supplied three kinds of judgment that an agent can learn to apply.

1. **A point of view.** Term2's owner asked, “if I look at this page from far
   away, where should my eye focus?” Try it. If the outlines win and the
   model names disappear, the composition has failed the chosen priority.
2. **A comparison with a purpose.** In the Branchwork design conversation the
   owner asked the agent to study what makes the Git experience in a mature
   IDE pleasant and then apply the reasoning across the product. The
   [repository study](https://github.com/qduc/branchwork/blob/c61662a/docs/git-ui.md)
   makes this concrete. Selecting a branch can filter a log while the actual
   checkout stays visible. A developer can investigate without moving HEAD.
   That is a much more useful brief than matching an IDE's palette.
3. **A standard for stopping.** The owner asked the agent to define what the
   finished experience should be and continue beyond the first set of journeys.
   For a scoped change, finish the route through interruption, recovery and
   the next decision. When the same problem appears elsewhere, identify the
   common cause and respect the scope of the assignment.

The agent can take on the expensive part. Map the routes, build comparable
alternatives, exercise awkward states, explain the trade-off and turn the
chosen direction into shared components and tests. Keep the owner involved
where two credible directions optimize different human priorities.

## What a useful second pass sounds like

Term2's [record of the design sessions](https://github.com/qduc/term2/blob/ae6156a34/.agents/skills/web-ui-design/SKILL.md#L96)
preserves the owner's preference for seeing options and refining the winner.
Here is an illustrative response an agent could give to the focus question.

> I saw the outlines of the dropdowns before I could tell which model was
> selected. Dimming the controls would still leave you hunting for the
> value. I recommend lining up the names
> and opening one editor at a time. The cost is an extra click to see the
> second Smart model. Do you need to compare the full lists at a glance?

Show the alternatives with that recommendation. If the answer is yes, try
listing the extra names on a second line while keeping the editor closed.
The preference for clearer hierarchy still holds. A different compromise
may serve it better.

## Four visual comparisons

| Task | Earlier view | Revision | Check the adjacent state |
| --- | --- | --- | --- |
| Identify the Balanced model | [All editors](models-before.png) | [Summary](models-after.png) | [One editor open](models-edit.png) |
| Resolve a blocked Merge | [Full review](merge-before.png) | [Recovery first](merge-after.png) | [Ready to merge](merge-ready.png) |
| Predict which files Commit includes | [Composer under patch](changes-before.png) | [Composer under files](changes-after.png) | Try a filter that hides a staged file. |
| Choose a coherent visual direction | [A](style-A.png) · [B](style-B.png) · [C](style-C.png) | [Owner's combination](style-Chosen.png) | Compare link color, visible lines and title truncation independently. |

### 1. Term2 Web · The first simplification was insufficient

On November 24, [#390](https://github.com/qduc/term2/pull/390) grouped the
helper models and reasoning effort. Seven rows became four. The vertical
distance shrank while every option still competed for attention.
[#391](https://github.com/qduc/term2/pull/391) changed the reading order.
The model name became the strong element common to each row. Repetition now
helps comparison. In the desktop fixture, the whole page went from 31 buttons
and three comboboxes in the accessibility tree to 17 buttons and no
comboboxes at rest. Those counts include navigation. They describe this one
screen and say little about how fast a person can use it.

[The owner's recorded choice](https://github.com/qduc/term2/blob/ae6156a34/.agents/skills/web-ui-design/SKILL.md)
favored the summary over restyling the always-open controls. The next lesson
came from extending that choice. In [#683](https://github.com/qduc/term2/pull/683)
single values remained directly editable. Touch needed a cue visible without
hover. A reserved save slot kept the line still, and spacing grouped wrapped
descriptions with the right setting. The actual column width determined the
layout. A wide browser can still contain a narrow pane.

**Carry forward** — Compare two columns with your eyes, then change a value
without a mouse. Protect the actual default and row-specific reset, as in
[settings.flow.ts](https://github.com/qduc/term2/blob/c9162109f/tests/web-client/browser/settings.flow.ts#L125).
A table for editing hundreds of values may deserve permanent controls.

### 2. Branchwork · A wording complaint changed the interaction

The [decision record](https://github.com/qduc/branchwork/blob/c61662a/DECISIONS.md)
attributes two requests to the owner. Ground the change in design guidance
and shorten the wordy mockups. The [dialog audit](https://github.com/qduc/branchwork/blob/c61662a/docs/dialog-design.md)
also found a hierarchy problem. When Merge was unavailable, the way forward
looked almost exactly like Cancel. [The revision](https://github.com/qduc/branchwork/commit/d2e1c8d)
put the blocker first, moved IDs beside their subjects and reassigned emphasis.
Full review became conditional on being able to act.

The audit changed other surfaces too. [Comparison moved into tabs](https://github.com/qduc/branchwork/commit/b3dd6d6)
and [stash save became a popover](https://github.com/qduc/branchwork/commit/e94359d).
Applying or dropping a stash kept review. A mistake there can introduce
conflicts or permanently lose work. The same noun can require several
interaction patterns.

**Carry forward** — Draw the blocked, ready and stale states side by side.
Identify the safe next action in each. [The Merge test](https://github.com/qduc/branchwork/blob/c61662a/ui/src/lib/modals/branch-operations.test.ts#L550)
checks the disabled command, one emphasized recovery action, deferred evidence
and absence of a write. A reviewer still needs to look at the composition.

### 3. Branchwork · The five pixels that came back

[The December 10 redesign](https://github.com/qduc/branchwork/commit/eca3a00)
moved the composer and let narrow diffs use one column. [The polish pass](https://github.com/qduc/branchwork/commit/f37eed3)
aligned headers across screens, put the chevrons and navigation icons on one
axis and made the checked-out branch plain text beside the repository.
A small visual distinction helps separate what is true from what is clickable.

The redesign also reported stable file rows when entering selection mode.
After [a frontend rewrite](https://github.com/qduc/branchwork/commit/98c2919),
the existing verifier timed out on obsolete markup. [Restoring the walkthrough](https://github.com/qduc/branchwork/commit/387040f)
revealed that file icons shifted five pixels when checkboxes appeared.
The original promise had survived in words while the behavior had regressed.

**Carry forward** — Observe the same file icon before, during and after
selection. Check displacement in either direction. The historical
[verification script](https://github.com/qduc/branchwork/blob/c61662a/.agents/skills/verify-branchwork/verify.js#L89)
only bounds rightward movement of a row button. Measuring the icon itself
would catch a shift inside an otherwise stationary button.

#### How far should the agent take one correction?

Try the same distinction in a different workflow. In both pictures the
previewed file happens to be the only staged file. Predict which files
Commit includes if the user previews another file. What happens if a filter
hides a staged file? The [current design](https://github.com/qduc/branchwork/blob/c61662a/DESIGN.md#L63)
calls for the hidden count and a way to review the whole commit, then return
to the original filter. Static alignment alone cannot communicate that.

Now [inspect one outgoing commit](https://github.com/qduc/branchwork/blob/c61662a/DESIGN.md#L53)
out of three. Would Push publish one or three? The [regression test](https://github.com/qduc/branchwork/blob/c61662a/ui/src/lib/modals/branch-operations.test.ts#L603)
checks that the patch changes, “Push all 3 commits” stays visible and no
write occurs. Selection controls the preview in both workflows. The action
needs to name its actual scope. This is the inference worth carrying to the
next task. A photo editor might preview one image while exporting a whole
album. If selecting an image really does narrow the export, the label and
the output should change together.

### 4. Term2 Web · Taste can be specific without becoming a universal style

The [token plan](https://github.com/qduc/term2/blob/0628424f9/docs/plans/web-client/web-ui-token-system.md)
recorded 35 teal variations and adjacent chips with different corners.
The owner mixed three alternatives on a [working specimen](https://github.com/qduc/term2/blob/0628424f9/docs/plans/web-client/web-ui-token-system-specimen.html).
A versus B isolates accent. C versus Chosen isolates the gray family. The
owner kept neutral grays, indigo cues, compact spacing and crisp corners.
That left agents free to apply the choices consistently. [#678](https://github.com/qduc/term2/pull/678)
checked that the resulting classes actually produced CSS.

**Carry forward** — Keep content constant, isolate a visual variable and
describe what the difference buys. For a museum visitor choosing a gallery,
a tall artwork may deserve an uncropped image and a quiet caption. Copying
a developer tool's compact density would defeat that purpose.

## What the pictures cannot tell you

- **A polished destination can serve the wrong task.** Term2 moved folder
  management into the sidebar in [#376](https://github.com/qduc/term2/pull/376).
  [#677](https://github.com/qduc/term2/pull/677) removed 259 style findings
  in the folder selector. Seven entry points still led to a dialog mixing
  three jobs. [#682](https://github.com/qduc/term2/pull/682) split switching,
  revealing and adding. The [draft test](https://github.com/qduc/term2/blob/c9162109f/tests/web-client/browser/composer.flow.ts#L260)
  follows unsent text and an attachment through a folder change and reload.
- **Visual stability can require a data change.** Sorting by latest activity
  let streaming chats continually reorder themselves. [#607](https://github.com/qduc/term2/pull/607)
  used the last human message and refined what counted as human input.
  Animate the original sort and the target still moves.
- **A preference can reverse.** [#381](https://github.com/qduc/term2/pull/381)
  placed Settings in the header. [#610](https://github.com/qduc/term2/pull/610)
  restored it to the sidebar with a header fallback. The [lasting check](https://github.com/qduc/term2/blob/c9162109f/tests/web-client/browser/settings.flow.ts#L192)
  asks whether one Settings action stays reachable in both states.

## How to tell whether the next agent learned anything

Use an [unseen task](../../template/docs/readiness.md) in your own product.
Give two fresh workers the same brief, content and time, one with the guidance
and one without it. Hide authorship and vary which version reviewers see
first. Keep three observations separate.

- **First glance.** Before giving a tour, ask a prospective user what they
  noticed and what they expect to happen next. Compare that with the intended
  priority. Note any detail that made the product recognizable.
- **Use.** Give them the task. Watch the first action, mistakes, recovery
  and final state. Repeat with a cramped pane or a delayed response. Verify
  the result independently.
- **Taste.** Ask which version they would keep and what they miss from the
  other one. Record the specific choice and the reason. Preserve disagreement
  between audiences. A strong preference cannot excuse a lost draft.

Count the corrections a human still had to supply. Try another task before
turning a choice into a project convention.

## Evidence and limits

Reviewed Term2 at `c9162109f` and Branchwork at `c61662a`. Follow the links
with repository access or use `git show` in the corresponding checkout.
Owner preferences come from the Term2 design skill, the token plan,
Branchwork's decision record and the owner's earlier Branchwork direction.
The design interpretation and transfer exercises are ours. A commit records
a change. It does not establish who noticed the problem or how users performed.

- **Models** uses `web-client/components/term2/settings/Term2SettingsPage.tsx`
  and global CSS from `e4cc78043` and `3102c12fd`. Both renders use the same
  synthetic settings and a stubbed settings client, 1152 × 864 in light mode.
  Opening Smart, focusing Balanced and pressing Enter closed Smart and opened
  Balanced. The fixture did not test saving.
- **Merge** uses `ui/src/lib/modals/GitOperationModal.svelte` and app styles from
  `24bed5a` and `d2e1c8d`, 1060 × 660 in dark mode. Both show the same synthetic
  diverged branches with tracked changes. Ready is a separate render of the
  latter with clean status. No live Git operation or native window was involved.
- **Local Changes** uses the original `docs/redesign/changes-{before,after}-dark.png`
  images from Branchwork, unchanged since `35d9bb7`, 1600 × 900. They span
  multiple changes and predate the current desktop design.
- **Style** uses the chat frame from the tracked HTML specimen at `0628424f9`,
  with synthetic session titles and request text, scrolled to the bottom.
  These are design options. The sample transcript is part of the specimen.
- Fresh renders used Chromium 153 on Linux with available dependencies and
  fonts. Expect small differences from the original machines. Screenshots
  document visual structure. Cited source tests were inspected separately.
  No controlled study of speed, preference or agent effectiveness was run.
