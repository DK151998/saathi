# Git Cheatsheet — 12 Commands for Daily DevOps Work

## 🔄 Daily Sync (start of every work session)
| # | Command | What it does |
|---|---|---|
| 1 | `git status` | Show current branch + dirty/clean state. Run this constantly. |
| 2 | `git checkout main` | Switch to main branch. |
| 3 | `git pull origin main` | Fetch + apply latest changes from GitHub. |

## 🌿 Branching
| # | Command | What it does |
|---|---|---|
| 4 | `git checkout -b <type>/<desc>` | Create AND switch to a new branch. Types: `feat`, `fix`, `chore`, `docs`, `refactor`. |
| 5 | `git branch` | List local branches (`*` marks the current one). |

## ✏️ Making Changes
| # | Command | What it does |
|---|---|---|
| 6 | `git add <file>` or `git add .` | Stage changes for the next commit. |
| 7 | `git commit -m "<type>: <message>"` | Create a commit with a conventional-format message. |
| 8 | `git diff` | See unstaged changes. `git diff --staged` shows staged ones. |

## ☁️ Working with GitHub
| # | Command | What it does |
|---|---|---|
| 9 | `git push -u origin <branch>` | Push branch to GitHub (first time). After that, just `git push`. |
| 10 | `git log --oneline` | Compact history of commits on current branch. |

## 🚑 Panic / Recovery
| # | Command | What it does |
|---|---|---|
| 11 | `git reset --hard origin/main` | NUCLEAR: reset local main to match GitHub exactly. Loses uncommitted work. |
| 12 | `git stash` then `git stash pop` | Temporarily set aside uncommitted work, then bring it back. |

## 🧠 Conventional Commit Types
- `feat:` — new feature
- `fix:` — bug fix
- `chore:` — maintenance / setup
- `docs:` — documentation only
- `refactor:` — code restructure, no behavior change
- `ci:` — CI/CD pipeline changes
- `test:` — adding/updating tests

## 🔁 The Daily DevOps Git Loop
1. `git checkout main && git pull origin main`
2. `git checkout -b feat/your-thing`
3. (edit files)
4. `git add . && git commit -m "feat: your thing"`
5. `git push -u origin feat/your-thing`
6. Open PR on GitHub → review → squash and merge
7. `git checkout main && git pull origin main`
8. `git branch -d feat/your-thing`
9. Back to step 1.
