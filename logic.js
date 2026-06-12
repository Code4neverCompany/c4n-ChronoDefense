// c4n-ChronoDefense — solo game stub. Game runs client-side in index.html.
// Platform composes this with the room kernel for state/persistence.
export const meta = { game: "c4n-chronodefense", minPlayers: 1, maxPlayers: 1 };

export function setup() {
  return {
    era: 1,
    wave: 0,
    lives: 20,
    gold: 100,
    towers: 0,
    kills: 0,
    score: 0,
    gameOver: false,
    won: false,
  };
}

export function validateAction(state, action) {
  if (!action || typeof action !== "object") return { ok: false, reason: "bad-action" };
  return { ok: true };
}

export function applyAction(state, action) {
  if (!action || typeof action !== "object") return state;
  if (action.type === "stats" && action.stats && typeof action.stats === "object") {
    return { ...state, ...action.stats };
  }
  return state;
}

export function isGameOver(state) {
  return { over: state.gameOver === true };
}

export function viewFor(state) {
  return state;
}
