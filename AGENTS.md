# AGENTS.md

## Cursor Cloud specific instructions

This repository is a static front-end project (the "número secreto" / secret-number guessing game). It consists only of `index.html`, `style.css`, `app.js`, and static assets in `img/`.

- **No build step, no package manager, no dependencies, no tests, no linter.** There is no `package.json`, lockfile, or CI config. The update script is intentionally a no-op.
- **Run (development):** serve the folder over HTTP and open `index.html`, e.g. `python3 -m http.server 8000` from the repo root, then browse to `http://localhost:8000/index.html`. (Node.js and Python 3 are both preinstalled.) Opening the file directly via `file://` also mostly works, but a local HTTP server is preferred so relative asset paths behave consistently.
- **Gotcha:** the game logic in `app.js` picks a secret number between 1 and 10 (`Math.random() * 10 + 1`) even though some on-screen prompt text says "1 a 100". This is existing behavior, not a bug to fix during setup.
- The site is in Portuguese; core UI: `Chutar` = Guess, `Novo jogo` = New game.
