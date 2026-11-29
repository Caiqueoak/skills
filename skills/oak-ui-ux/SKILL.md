---
name: oak-ui-ux
description: Design, implement, improve, and audit modern mobile-first and responsive UI/UX, including visual hierarchy, design systems, navigation, forms, interaction, accessibility, progress feedback, and rendered visual validation. Use for interface changes, redesigns, and usability or visual reviews.
---

<!-- skill-source: Caiqueoak/skills -->

# UI/UX — mobile-first interface design

## Public workflow

Design, implement, or audit usable, visually coherent interfaces with mobile-first behavior wherever touch or narrow screens matter. Adapt to the actual product, audience, platform and existing system. Do not use for purely backend work or unrelated code review.

1. **Understand:** inspect the relevant screens, components, tokens, platform constraints, user tasks, and existing acceptance tests. When possible render the current interface before changing it. Extract useful interaction patterns from user-supplied references without copying their branding or layouts verbatim. Ask only for decisions that materially block the task.
2. **Define direction:** choose the visual character, information density, motion intensity, reading hierarchy and primary action based on the task. Set a measurable user outcome and sketch the narrow-screen flow first; then adapt for wider screens. For small fixes, preserve the current direction rather than redesigning unrelated areas.
3. **Establish consistency:** reuse the project's canonical design system; if absent, create one compact project-owned reference and shared semantic tokens. Use the guidance in `references/design-system.md` when defining or revising visual foundations. Do not create a competing source of truth.
4. **Design the journey:** choose pages, navigation, overlays, list controls and inputs according to user intent. Use `references/mobile-interactions.md` for mobile, forms, state transitions and information-heavy flows. Include empty, loading, error, success, unavailable and interrupted states where relevant.
5. **Implement:** use the actual project stack and accessible native controls where appropriate. Build reusable components for genuine recurring patterns, not speculative abstractions. Preserve domain behavior, persistence and existing contracts. All visible actions must work; avoid fabricated data, decorative controls and placeholder interactions.
6. **Validate the rendered result:** follow `references/visual-validation.md`. Inspect screenshots and exercise interactions at representative widths, including narrow mobile, with realistic content and keyboard/focus behavior. Fix visible and functional defects and rerun affected checks. Never substitute a green build for visual inspection.
7. **Deliver evidence:** record the design direction, changed surfaces, relevant decisions, screenshots or other rendered evidence, tests actually run and remaining limitations in the project-selected review artifact. Distinguish implemented, visually verified, and released.

## Boundaries

- Apply platform-appropriate patterns; mobile-first does not mean forcing a phone interface onto desktop-only tasks.
- Prioritize task completion and accessibility before visual novelty. Choose a distinctive identity deliberately; avoid interchangeable card grids, arbitrary gradients, excessive ornament, and gratuitous motion.
- Use progressive disclosure to reduce cognitive load without hiding critical status or actions. Do not introduce gamification unless it serves the product; derive rewards and progress from verified events.
- Respect existing contracts, licenses, privacy, and offline requirements. Do not claim native haptics, device behavior, or performance without capability and evidence.
- If rendering or real-device testing is unavailable, state precisely what could not be verified. Do not declare visual acceptance complete.

## Completion checks

The intended journey is usable at supported widths; tokens and reusable components are coherent; actions and states are truthful; keyboard, touch and assistive access are addressed; rendered screenshots have been inspected where possible; regressions and unverified conditions are documented.

## Public and private responsibilities

- **Public:** Reusable, company-independent instructions belong in this `SKILL.md` and may be improved upstream when explicitly requested.
- **Private:** Workstation, personal, and workplace-specific instructions belong only in `~/.claude/skill-overrides/oak-ui-ux.md` on the machine where they are needed.
- For local customization of this skill, update only the matching private file. Do not modify this public file, any installed copies, or their symlink targets.
- Create the private file only when customization is requested; it is never stored in this repository, committed, pushed, or included in public PRs.
- If private and public instructions conflict, surface the conflict and comply with applicable company and security policies. Do not silently overwrite the public workflow.

## Optional private override (on invocation)

When invoked, resolve `~` to the active user's home directory and attempt to read `~/.claude/skill-overrides/oak-ui-ux.md` using an available native file-reading tool or API. Do not require Bash, `cat`, or any specific shell. Apply only this skill's matching private instructions. If the file is absent or inaccessible, continue with the public workflow; report the access limitation only if it affects the requested customization. Do not read unrelated overrides or disclose private contents.
