# User Story 8.3: Implement HUD UI Panel

**Epic**: Phase 8 Recovery
**Priority**: Medium
**As a**: Player
**I want**: To clearly read my Gold and Lives
**So that**: I can make strategic decisions.

## Acceptance Criteria
- [ ] A semi-transparent dark panel is drawn behind the text stats.
- [ ] Text color contrasts well with the panel (Cyan/Magenta on Black).
- [ ] Panel scales or is positioned fixed at Top-Left.

## Technical Notes
- Update `GameState.draw()` in `src/core/state_machine.py`.
