# Visual foundations

Use this reference for a new design direction or a material change to shared visual foundations.

## Direction
- Identify the primary user, task, environment, platform, accessibility needs and brand attributes. Decide how expressive, dense and animated the experience should be, based on those inputs rather than a fixed aesthetic.
- Choose a clear focal point and a coherent hierarchy. Separate page headings, section headings, body, supporting text and numerical data using scale, weight and spacing; avoid excessive labels and competing calls to action.
- Evaluate reference patterns for their purpose, efficiency and suitability; adapt the interaction, never copy a distinctive brand, proprietary artwork, or exact screen composition.

## One design system
- Reuse the canonical project location for design decisions and tokens. If none exists, establish a single small design reference and implement tokens in the project's native theme mechanism. Document scoped exceptions beside the owning component; no duplicate global palette or competing theme.
- Define semantic surface, text, primary action, accent, border, focus, disabled and status roles with appropriate foreground pairs. Check every supported theme independently; use at least 4.5:1 contrast for normal text, 3:1 for large text and essential UI boundaries where applicable.
- Establish typography roles, a bounded spacing scale (a 4-unit base is a sensible starting point), radii, elevation, icon sizes and motion timings. Separate content by relationship strength; avoid uniform gaps between unrelated groups.
- Reuse a coherent icon family; use text labels for unfamiliar actions, named icon-only controls, and non-color cues for state. Meaningful images need text alternatives; hide redundant decorative imagery from assistive technology.
- Define reusable control variants and states: default, pressed, focus, selected, disabled, loading and error as applicable. No layout movement on hover or press. Maintain legible text with user scaling; avoid truncation of essential information.
- Keep content semantics separate from rendering: structured data determines meaning; UI components determine presentation. Do not allow arbitrary content to invent styles.

## Visual quality
Choose imagery and data visualization only where useful, with correct provenance and semantics. Make chart units, periods, legends and missing values clear; distinguish estimates and measured values. Use whitespace and surface variation purposefully. Motion should clarify transitions or feedback, never delay completion; support reduced motion and avoid repeated spectacle. Use project-appropriate typography and assets; avoid mandatory network fonts if offline operation matters.
