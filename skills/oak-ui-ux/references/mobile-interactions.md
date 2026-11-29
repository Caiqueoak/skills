# Mobile interactions

## Navigation and layout
- Design from the narrowest supported viewport, then expand with layout changes rather than scaling everything down. Preserve readable content and avoid page-wide horizontal scrolling.
- Keep frequent top-level destinations within easy reach. Use a small set of labeled primary destinations when bottom navigation is appropriate; keep secondary settings and contextual actions out of the primary path.
- Give complex collections, editing, and record details dedicated screens when their state or navigation depth warrants it. Use transient sheets/dialogs for brief contextual actions; provide accessible close/back controls, sensible focus restoration and predictable platform/browser back behavior when supported.
- Keep active tasks resumable. Preserve draft values, filters, selected records and meaningful scroll/page context when navigating or returning. Confirm destructive or irreversible changes; offer undo when safely supported.
- Use bounded pages, incremental loading or virtualization for long collections based on retrieval cost and navigation needs. Preserve stable ordering and selection, expose result/page status, reset pagination on query changes, clamp invalid pages after mutation, and handle empty results. Prefer explicit navigation where users need location or repeatable access.
- Account for safe areas, orientation, system bars and onscreen keyboards. Sticky controls must not obscure content, focused inputs, or dialogs. Do not rely on hover, fine pointer accuracy, or swipe alone.

## Touch and entry
- Aim for 44–48 logical-unit touch targets, adequate separation and one-handed access; prefer platform guidance and applicable accessibility criteria. Use a visible action hierarchy and accessible names.
- Use labeled input fields with appropriate keyboards, input modes, units, precision and validation. For mobile web, 16px text inputs are a useful default to avoid browser zoom; honor text scaling. Keep values and labels readable without pinching.
- For repetitive entry, minimize keystrokes and focus movement; show prior or suggested values separately from actual saved data. Require explicit commitment when the distinction matters. Support editing, cancellation and recovery without losing input.
- Prefer inline feedback near the relevant field; explain errors and recovery in plain language. Keep primary actions reachable during entry, with safe-area and keyboard-aware layout. Prevent duplicate submissions and preserve pending state.
- Provide accessible alternatives to drag, swipe or long press. Use motion or optional haptics only when supported and useful; never rely on them as the only feedback.

## Progress and engagement
- Make the next useful action obvious. Distinguish completed, available, pending, blocked and unavailable states with truthful text and visuals.
- Show progress with a known denominator or explicitly indeterminate state. Use real event history for charts and milestones; label uncertainty and distinguish plans from outcomes.
- When engagement mechanisms are appropriate, use transparent, bounded rewards for meaningful completion and supportive feedback. Avoid coercive streaks, fabricated metrics, unsafe incentives and shame. Make celebrations brief and dismissible.
- Design for interruption and failure: offline, reconnect, stale data, retry, conflicts, and partial completion where the product supports them. Never falsely claim a save or sync succeeded.
