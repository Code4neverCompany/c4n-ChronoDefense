# User Story 8.1: Fix Sprite Transparency

**Epic**: Phase 8 Recovery
**Priority**: High
**As a**: Player
**I want**: Game entities to look like objects, not squares
**So that**: The game looks professional and immersive.

## Acceptance Criteria
- [ ] `AssetManager` detects sprites without alpha channels.
- [ ] `set_colorkey(WHITE)` or `BLACK` is applied based on file artifacts.
- [ ] Base, Tower, and Enemy sprites render with transparent backgrounds.

## Technical Notes
- Legacy assets use `(255, 255, 255)` as background.
- Update `src/core/assets.py`.
