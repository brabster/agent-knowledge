---
{
  "type": "Playbook",
  "title": "Simplicity by default",
  "description": "Prefer the simplest viable approach, including a practical workflow for HTML-native decks.",
  "tags": ["steering", "simplicity", "html", "decks"],
  "generated": {"by": "agent:github-copilot-coding-agent", "at": "2027-01-01T22:07:19Z"},
  "stale_after": "2027-03-26T00:00:00Z"
}
---

# Simplicity by default

- Start with the lowest-complexity approach that meets current needs.
- Add tooling layers only when there is evidence the simpler approach is insufficient.
- Revisit if reliability, maintainability, or contributor experience degrades.

## HTML-native decks

For a new deck or a migration from Reveal.js, consider a portable `index.html`
with local assets and browser-native HTML, CSS and JavaScript. No build step or
third-party runtime is needed for the reference approach. This is a starting
point, not a requirement to remove frameworks or a promise of feature parity.
Keep repository-specific content and decisions in the consumer's own knowledge base.

### Evidence and scope

Reviewed at revision `c873f098efde702d89f89c2a1f6bbc9756560a74` of
`brabster/talk-ml-intro`:

- [Captured guidance](https://github.com/brabster/talk-ml-intro/blob/c873f098efde702d89f89c2a1f6bbc9756560a74/README.md#building-and-migrating-html5-decks)
  explains authoring and manual verification.
- [Working deck](https://github.com/brabster/talk-ml-intro/blob/c873f098efde702d89f89c2a1f6bbc9756560a74/index.html)
  implements the layout, captions and navigation described below.
- [Framework migration](https://github.com/brabster/talk-ml-intro/pull/22) and
  [caption adaptation](https://github.com/brabster/talk-ml-intro/pull/28)
  record the move from Reveal.js and presenter-only notes to a self-guided deck.

These are implementation evidence, not proof of accessibility conformance or
cross-browser correctness. The source has no automated deck suite; its manual
checklist must be repeated for each consumer. Check licensing before reusing
source code or assets; preserve required attribution.

### Build or migrate

1. Inventory slide order, text, images, links, attribution, notes and interaction
   requirements. Decide explicitly what to preserve or adapt, including plugins
   and presenter features; retain a framework if native primitives cannot meet
   the requirements simply. Remove only tooling made obsolete by the migration,
   after verifying the replacement; keep tests for behavior still required.
2. Use `<main class="slides">` with one `<section class="slide">` per slide,
   unique stable IDs and an accessible name (`aria-labelledby` or `aria-label`).
   Preserve semantic headings, descriptive links and meaningful image `alt`
   text. Keep runtime assets local when offline use is required; external
   destination links can still require a network.
3. Keep content visible by default. Hide unrevealed `.fragment` elements only
   after JavaScript adds the `.js` class. Provide print rules that show every
   fragment and caption and hide navigation controls.
4. Adapt presenter notes into short, accurate explanatory paragraphs in a
   `.captions` container, marking each as `.fragment`. Adapt live polls or
   audience prompts for independent use, and label later factual updates rather
   than silently changing the original message. These are manually advanced
   narration, not timed audio/video captions.
5. Align markup with the intended reveal sequence: the reference reveals all
   fragments on a slide in document order and hides them in reverse order.
   Content fragments before the captions therefore appear first, not in
   alternating content/caption pairs. Caption paragraphs overlap in a grid;
   only the most recently revealed caption is visible during presentation.
6. Fit a 16:9 frame to the viewport, letterbox other aspect ratios, and use
   container-relative sizing. Keep slides in a vertically scrollable document
   and allow overflow within each slide rather than clipping content.
7. Use labelled previous/next buttons and keyboard controls to reveal or hide
   fragments before changing slides. The reference supports arrows, Page Up/Down
   and Space, with Home/End for the first/last slide. An intersection observer
   tracks the visible slide, count and URL hash; stable IDs enable direct links.
   Do not let deck shortcuts hijack focused links, controls or editable content.
   The reference guards links, details/summary and Space on buttons, not all
   controls or editable elements; extend that guard when adapting the handler.

### Verify in the consumer

- Compare every slide, asset, link, attribution and reveal sequence with the
  source; review narration for accuracy and suitability for self-guided use.
- Open the file directly in supported browsers, including offline. Exercise
  forward/backward fragments, buttons, keyboard navigation, first/last-slide
  boundaries, scrolling and an initial slide hash. Check for console errors.
- Check wide, narrow and short viewports, slide overflow, readable text,
  keyboard focus and interaction with links and controls. Verify reduced-motion
  behavior for both scrolling and fragment transitions; the reference's
  reduced-motion rule changes scrolling, not its opacity transition.
- Disable JavaScript: all content and captions must remain readable. In print
  preview, check every slide and caption without presentation controls.
- Run existing consumer checks where applicable. Passing this knowledge base's
  evidence-integrity tests does not validate a deck or evaluate agent behavior.

Related concepts:
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [CI as enforcement gate](./ci-as-enforcement-gate.md)
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
