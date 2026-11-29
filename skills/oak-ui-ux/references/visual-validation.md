# Rendered visual acceptance

## Scope and evidence
- Identify changed screens, representative data, supported platforms, and baseline behavior. Capture before/after where feasible using a browser, simulator, or available native render tooling; inspect the actual images, not just their existence.
- For mobile web, sample widths around 320, 390 and 430 CSS px unless the project's supported range differs; also test tablet/desktop and landscape where relevant. For native UI use representative logical device sizes and safe areas. These are sampling points, not a claim of universal compatibility.
- Use realistic long names, numerical extremes, empty and populated lists, and relevant loading/error/disabled states. Verify light/dark themes if supported, text enlargement, reduced motion and keyboard-only access.
- Check visual hierarchy, contrast, text clipping, spacing, alignment, control size, consistency, scroll boundaries, keyboard occlusion and reachable actions. Verify navigation, back behavior, input persistence, focus restoration, list pagination, destructive confirmation, and state feedback as applicable.
- Exercise a complete primary journey on a narrow viewport. Use browser automation for repeatable interaction and overflow assertions; automated screenshots alone do not replace visual review. Test actual device/keyboard behavior where possible; viewport emulation is not physical-device verification.
- Fix material visual or behavioral defects and capture the affected views again. Run relevant regression tests, and record exact commands/results, screenshot locations, remaining limitations and deployment state. Do not invent evidence or mark a missing visual check as passed.
- Keep evidence free of personal or confidential content; use synthetic fixtures or redacted screenshots. Respect the repository's artifact policy.
