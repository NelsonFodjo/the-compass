# Contributing to The Compass

Thank you for being part of The Compass team. This document explains everything
you need to know to contribute effectively — how to set up your environment,
how branches work, how to commit, and how pull requests flow.

Please read this fully before writing a single line of code.

---

## Team

| Name | Role | File(s) | Branch |
|---|---|---|---|
| Nelson Fodjo | Repo Manager | `main.py`, `README.md` | `feature/main-and-readme` |
| Leatitia Mizero | Database & Helpers | `database.py`, `utils.py` | `feature/database-and-utils` |
| Edith Amondi | Models & Auth | `models.py`, `auth.py` | `feature/models-and-auth` |
| Patience Conscience | Navigator | `navigator.py` | `feature/navigator` |
| Bright-Angel Kalungi | Pathfinder | `pathfinder.py` | `feature/pathfinder` |

> **Rule:** You own your file. You write it, you commit it, you can explain
> every line of it during the defense. Do not write code in someone else's file
> without telling them first.

---

## Getting Started

### 1. Make sure Python is installed

```bash
python --version
```

You need Python 3. Download it from https://www.python.org/downloads/ if needed.

### 2. Make sure Git is installed

```bash
git --version
```

Download from https://git-scm.com if needed.

### 3. Configure Git with your details (do this once)

```bash
git config --global user.name "Your Full Name"
git config --global user.email "your.email@alueducation.com"
```

### 4. Clone the repository

```bash
git clone https://github.com/NelsonFodjo/the-compass.git
cd the-compass
```

### 5. Create your branch

Use the exact branch name from the table above. Do not invent a new name.

```bash
git checkout -b feature/your-branch-name
```

Push it to GitHub immediately so it exists there:

```bash
git push origin feature/your-branch-name
```

---

## Branching Rules

- **Never push directly to `main`** — it is protected and will be rejected
- **Every member works on their own branch only**
- **Branch names must match exactly** what is in the team table above
- If you need to fix something in another member's file, tell them — do not
  edit their file yourself

---

## How to Commit

Commit after every meaningful chunk of work — not after every line, and not
only at the very end.

```bash
# See what you changed
git status

# Stage your file
git add your_file.py

# Commit with a meaningful message
git commit -m "add register_student with email validation"
```

### What makes a good commit message

| Bad | Good |
|---|---|
| `update` | `add login function that queries students table` |
| `fix` | `fix email validation to only accept alueducation.com` |
| `changes` | `add search_navigators with JOIN across 3 tables` |
| `done` | `add view_my_pathfinders with active match filter` |

A good message tells Nelson and your future self exactly what changed and why.

**Every member must commit.** The faculty tracks commits per person in GitHub
Insights. Zero commits = zero GitHub marks.

---

## Pulling the Latest Code

Do this every morning before you write any code, and every time Nelson
announces a merge in WhatsApp:

```bash
# Switch to main
git checkout main

# Pull the latest
git pull origin main

# Switch back to your branch
git checkout feature/your-branch-name

# Bring main's updates into your branch
git merge main
```

If it says `Already up to date` — you are fine. If it pulls new changes,
a merged branch is now in your code too.

---

## Opening a Pull Request

When your file is fully written and tested:

### Step 1 — Push your branch

```bash
git add .
git commit -m "your final commit message"
git push origin feature/your-branch-name
```

### Step 2 — Open the PR on GitHub

1. Go to the repo on GitHub
2. Click **Pull requests** → **New pull request**
3. Set **base** to `main` and **compare** to your branch
4. Write a clear title — example:
   `Add navigator.py — add_courses and view_my_pathfinders`
5. In the description, write:
   - What you built
   - How to test it
   - Any issues or questions you have
6. Click **Create pull request**

### Step 3 — Tell Nelson

Message Nelson on WhatsApp:
> *"PR is ready — [your branch name]"*

### Step 4 — Wait

Do not merge your own PR. Nelson is the only person who merges.
Wait for his review. He will either approve and merge, or leave comments
asking you to fix something.

---

## Responding to Review Comments

If Nelson requests changes on your PR:

1. Read every comment carefully
2. Fix the issues on your branch
3. Commit and push:

```bash
git add .
git commit -m "fix issue flagged in PR review — [describe what you fixed]"
git push origin feature/your-branch-name
```

The PR updates automatically — you do not need to open a new one.
Message Nelson: *"Fixed — PR is updated."*

---

## After Your PR is Merged

Once Nelson merges your branch:

1. Pull the latest main:

```bash
git checkout main
git pull origin main
```

2. Your work is now in the main codebase — well done.
3. You can delete your local branch if you want (optional):

```bash
git branch -d feature/your-branch-name
```

---

## Merge Order

Branches will be merged in this exact sequence. Do not open a PR if the
branch before yours has not been merged yet — wait for Nelson's signal.

1. `feature/database-and-utils`
2. `feature/models-and-auth`
3. `feature/navigator`
4. `feature/pathfinder`
5. `feature/main-and-readme`

After each merge Nelson will announce in WhatsApp. Everyone must pull main
before continuing.

---

## Code Standards

Before opening a PR, make sure your code meets these standards:

- **Your file runs without crashing** — test it yourself first
- **Every function has a comment block** explaining what it does, what it
  takes as input, and what it returns
- **Basic error handling is in place** — wrong inputs do not crash the app
- **You import `get_connection()` from `database.py`** — never open your own
  sqlite3 connection
- **You use helper functions from `utils.py`** — do not rewrite things that
  already exist there
- **Functions do one thing only** — if a function is doing three things,
  split it

---

## Communication Rules

- If you are stuck for more than 30 minutes — message the group. Do not
  stay stuck and silent.
- If you will be unavailable for a day — tell the group in advance.
- Tag Nelson directly when your PR is ready.
- No one goes silent during an active sprint.

---

## Code of Conduct

All contributors are expected to follow our
[Code of Conduct](CODE_OF_CONDUCT.md). Please read it before contributing.

---

## Questions

If anything in this document is unclear, message Nelson Fodjo on WhatsApp
or leave a comment in the relevant PR on GitHub.
