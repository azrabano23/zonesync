# Contributing

## Branches

| Branch | Owner |
|---|---|
| `main` | Stable, working code only. Never push directly. |
| `azra/planner` | Azra |
| `jesse/gateway` | Jesse |
| `ryan/power` | Ryan |
| `evan/hardware` | Evan |
| `amiran/firmware` | Amiran |

For a specific task, branch off your own branch: `azra/lag-prior`, `amiran/ld2410-driver`, etc.

## Daily workflow

```bash
git checkout <your-branch>
git pull origin <your-branch>
git merge origin/main            # stay up to date with everyone else's merged work

# ...work...
git add <files>
git commit -m "planner: add lag prior for cross-zone edges"
git push origin <your-branch>
```

## Merging into main

1. Open a pull request from your branch into `main`.
2. Say what it does and how you tested it (a photo or plot is fine for hardware).
3. One teammate reviews. If it touches the **MQTT contract** (`docs/ARCHITECTURE.md`) or **`configs/benchtop.yaml`**, tag everyone.
4. Merge once it's approved and nothing is broken.

## Commit messages

Start with the area: `planner:`, `gateway:`, `firmware:`, `dashboard:`, `hardware:`, `power:`, `docs:`.

## What not to commit

- Wi-Fi passwords, API keys, or tokens: put them in `secrets.h` / `.env`, which are gitignored. Copy from the `*.example` files.
- Large raw data dumps: put them on the team Drive and commit a link plus a small sample.
- Build output (`.pio/`, `__pycache__/`, etc.)

## Individual assignments

Some course assignments (e.g. the individual Project Cost assignment) must be done **without collaboration**. Don't put those in this repo.
