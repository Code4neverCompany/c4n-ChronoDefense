# c4n · ChronoDefense

Isometric sci-fi tower defense, ported from the original Pygame project to a single-page
browser game and deployed via the Higgsfield MCP game engine.

Play: https://winter-willow-800.higgsfield.gg/

## Run locally

Just open `index.html` in a browser. ES modules and audio autoplay policies are happy with
`file://` for a static, no-build page, but most browsers will gate the audio on first
interaction regardless.

For a real server:

```bash
python -m http.server 8000
# then visit http://localhost:8000/
```

## Files

```
index.html                  Game page — full client engine + UI + canvas renderer
logic.js                    Solo rules stub required by the Higgsfield deploy platform
assets/tiles/*.webp         Isometric tile sprites (grass / path / spawn / base)
assets/sprites/*.webp       Tower, 3 era-variants of enemy, projectile
assets/ui/*.webp            HUD icons (gold, life)
assets/audio/*.mp3          SFX pools (shoot, hit, explosion, build, wave-*, era-*, lose, win, game-over)
assets/audio/music.m4a      45s background music loop
```

## Controls

| Action        | Input                |
| ------------- | -------------------- |
| Build tower   | Click a grass tile   |
| Build mode    | `B` or `Space`       |
| Start wave    | `S`                  |
| Advance era   | `E`                  |
| Mute / unmute | `M` or header button |
| Restart       | `R` (after end)      |

## Tuning

Constants in `index.html`:

- `TOWER` — cost / range / cooldown / damage / barrel length
- `ENEMY` — base HP / speed / reward / sprite size / walk-bob amplitude
- `ERA` — max era, per-era HP multiplier (`2^(era-1)`), per-era speed multiplier (`1 + 0.2*(era-1)`)
- `WAVES` — wave count + spawn interval
- `MAP_LAYOUT` — 20×20 grid, `0`=path, `1`=grass, `3`=base, `4`=spawn

## Re-deploying

The game runs on the Higgsfield game engine. To update:

1. Edit `index.html` / `assets/`
2. Re-zip the project root (with `index.html`, `logic.js`, and `assets/` at the top level)
3. Upload via `mcp_higgsfield_media_upload` and `media_confirm`
4. Call `mcp_higgsfield_deploy_game` with the same `game_id` to update in place

## Legacy

`_legacy_v1/` is the original Pygame codebase — kept for reference. Not part of the deployed
build. The tile/era/wave/economy numbers were ported faithfully from there.
