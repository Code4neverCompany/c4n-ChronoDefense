# User Story 8.2: Harden Input Handling

**Epic**: Phase 8 Recovery
**Priority**: Critical
**As a**: Player
**I want**: The game not to crash when I click or press keys
**So that**: I can play without frustration.

## Acceptance Criteria
- [ ] `WaveManager` checks `isinstance(current_state, GameState)` before spawning.
- [ ] `GameState.handle_input` guards against `game.running` being false.
- [ ] No key press (S, E, Mouse) causes a stack trace.

## Technical Notes
- Fix `src/systems/wave_manager.py`.
- Fix `src/core/state_machine.py`.
