---
name: ui-craft
description: Design, implement or critique user interfaces. Use for new screens, visual polish, layout, copy, controls, navigation, keyboard behavior and feedback such as “busy”, “generic”, “hard to use” or “feels off”. Skip changes with no user-facing effect.
---

# Design around the user's decision

Use the project's design guidance and [decisions](../../../docs/decisions.md)
first. For a study, deliver observations and recommendations. For an
implementation, change the product and exercise the result. Scale this to the
task. A label fix rarely needs a prototype.

## Before drawing

1. Name a person, the moment they arrive, what they need to recognize first,
   the next action and the cost of a mistake. Predict the first three things
   their eye should find. State one plausible design this rules out.
2. Walk the current route with realistic data. Include other ways into the same
   destination and the return trip. For a new product, start with the real
   content and one comparable task in a mature reference. Identify the reason
   a pattern works and where the analogy breaks.
3. Separate recorded preferences, observed friction and your hypotheses.
   Translate “too busy” into a specific conflict. Which two elements compete?
   What useful information is harder to see? Read the closest
   [case in the field notes](../../../docs/ui-judgment.md) if unsure.
   If you only have a brief, mark the diagnosis as provisional and say
   which observation would change your recommendation.

## Compose and critique the rendered result

- Build the composition around something specific to the product. Give a
  reader a comfortable line length and a distinctive typeface, an operator
  aligned numbers and steady rows, a photographer a deliberate crop. Replace
  filler with representative content. Hide the logo. What still tells you
  which product you are using?
- At reduced size, see which shapes dominate. At actual size, check type,
  contrast, line breaks, alignment and rhythm. Put related details closer
  together than separate groups. Try removing one repeated border, label or
  action. Keep it if removal hurts recognition, access or safety.
- Compare the render with your predicted reading order. Name the strongest
  distraction and why it wins. Fix it and render again. Check that you can
  still find the quieter action. If you cannot see the result, say which
  visual judgments remain unverified.
- For visual direction, hold the task constant while comparing type, density,
  surface color and edge treatment. Mix the strongest choices. Give recurring
  roles shared styles once the composition works in real states.
- Match prominence to the current decision. Show values before editors for
  scanning. Keep frequent actions direct. Separate quick choices, sustained
  work and consequential commitments. Check what changes when blocked.
  Read the labels aloud. Could you predict the result from the shape and
  words of each control? Does the most visible action have the right scope?
- Compare two genuinely different arrangements when direction is uncertain.
  Use the same content and viewport. Change what stays visible, where the
  action lives or how the work unfolds. Recommend one and name the cost.
  Implement cheap reversible improvements directly. For a consequential
  preference only the owner can settle, show the rendered options and ask one
  question about the trade-off. Preserve what they liked on the next pass.
  Apply the reason to another state and look for a case where it breaks.

## Prove the interaction

- Inspect the running result at normal and constrained widths. Test the
  actual pane, long content, keyboard focus and a device without hover when
  relevant. Confirm the expected first read with someone unfamiliar if
  available. Label your own walkthrough honestly.
- Activate each changed control. Repeat the task, cancel midway, interrupt it
  with slow or failed work, and return. Check focus, target, scope, draft,
  selection and scroll. Verify what actually changed outside the UI. Keep
  meaningful confirmation where recovery could lose work.
- Follow [verify-change](../verify-change/SKILL.md). Protect a durable
  behavior with a focused test and prove it fails on the old mistake.
  Revisit [the hardening guide](../../../docs/hardening.md) for repeat failures.
  Automate observable promises. Leave visual quality to rendered comparison.
- Hand off the user's gain, comparison, trade-off and untested states. When a
  judgment is confirmed, record its reason, rejected alternative, exception
  and regression check. Retire outdated guidance and obsolete controls together.
