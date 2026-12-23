# Dev setup: ai-engineering-learning

| | |
|---|---|
| **Machine** | Personal Mac |
| **Repo** | `ai-engineering-learning` (public, GitHub) |
| **Recorded** | 2026-12-20 |

## Setup rules

1. Keep the system clean. Everything that can be project-level is project-level.
2. Never install packages into the global Python. Always use the project's `.venv`.
3. Git is the one exception: it is a shared tool that manages projects from outside.

| Tool | Managed by | Scope | Where it lives |
|---|---|---|---|
| Git | Apple Command Line Tools | Whole Mac | System |
| Python versions | mise | Shared store, pinned per project | `~/.local/share/mise/installs/python/<version>` |
| Packages | `.venv` + pip | This project only | `.venv/` inside the repo |
| Editor | VS Code | Whole Mac | Applications |

## Directory structure

The repo sits beside the other project folders, never inside one.

```
<projects-folder>/
├── <other-project>/              # keeps its own Python 3.15 and .venv
└── ai-engineering-learning/
    ├── .git/                     # created by the clone
    ├── .gitignore                # Python template
    ├── .venv/                    # local only, never committed
    ├── LICENSE                   # MIT
    ├── README.md
    ├── LEARNING_LOG.md
    ├── mise.toml                 # pins Python 3.14, committed
    └── week-01/
        └── day-01-first-program/
            └── hello.py
```

- One folder per day: `week-NN/day-NN-<topic>/`
- Avoid iCloud-synced locations (this can include Desktop and Documents). Syncing can cause trouble with `.git` and `.venv`.

## Step 1: Git

### Check for an existing Git first

```bash
git --version
```

**Recorded result:** `git version 2.54.0 (Apple Git-157)`

`Apple Git` means Apple's own build from the Command Line Tools. If a version prints, do not install Git again. Only if it is missing:

```bash
xcode-select --install
```

### Check the existing config before changing it

```bash
git config --global --list --show-origin
```

This shows each setting and the file it comes from. If `user.name` and `user.email` are already correct, skip the next part.

### Set identity (once per Mac)

```bash
git config --global user.name "Your Name"
git config --global user.email "ID+username@users.noreply.github.com"
```

- The name appears on every public commit, so use the one recruiters should see.
- The noreply address is in GitHub > Settings > Emails. Turn on **Keep my email addresses private**.

### Git config command reference

| Command | Use |
|---|---|
| `git config --global --list` | Show the settings for all projects |
| `git config --global user.email` | Show one value |
| `git config --global user.email "..."` | Change the value for all projects |
| `git config user.email "..."` | Change the value for the current repo only (run inside it) |
| `git config --global --unset user.email` | Remove a global value |

A repo-level value overrides the global one. Global settings are normally stored in `~/.gitconfig`.

## Step 2: Create the repo on GitHub

- Name: `ai-engineering-learning`
- Visibility: Public
- Add a README, the **Python** `.gitignore` and the **MIT** license

## Step 3: Clone with VS Code

1. Press Cmd+Shift+P and choose **Git: Clone**, then **Clone from GitHub**.
2. Sign in and select the repo.
3. Select the **parent** folder that holds the other projects. Do not create a repo folder by hand, because Git creates it.
4. Click **Open**.

Check in the VS Code terminal:

```bash
pwd          # ends in /ai-engineering-learning
ls -a        # shows .git, .gitignore, LICENSE, README.md
git status   # "nothing to commit, working tree clean"
```

## Step 4: Python 3.14 with mise, plus `.venv`

Run inside the `ai-engineering-learning` folder:

```bash
mise use python@3.14                      # installs 3.14 and pins it to this folder
mise exec -- python --version             # must say 3.14.x before continuing
mise exec -- python -m venv .venv
source .venv/bin/activate
python --version                          # 3.14.x again
```

Then in VS Code, press Cmd+Shift+P, choose **Python: Select Interpreter** and pick `.venv`.

- **Why 3.14 and not 3.15:** on 2026-12-20, `onnxruntime` (needed by Chroma in Week 5) had no 3.15 build for Apple silicon.
- **Do not use `mise use -g`.** It changes the default Python everywhere.
- 3.14 installs beside 3.15. The other project is not affected.

### If `.venv` was made with the wrong Python

A venv can't simply be switched to another version, so delete it and make it again:

```bash
deactivate          # only if it is active
rm -rf .venv        # run inside this repo only
```

Then repeat Step 4.

## Step 5: Commit the setup

```bash
git status          # mise.toml listed, .venv NOT listed
git add mise.toml
git commit -m "chore(setup): pin Python 3.14 with mise"
git push
```

| Commit | Never commit |
|---|---|
| `mise.toml`, `.gitignore`, `requirements.txt` (from Day 10), `.env.example` (from Day 17) | `.venv/`, `.env`, API keys, company, customer or program data |

## Daily start

```bash
cd <projects-folder>/ai-engineering-learning
source .venv/bin/activate
python --version    # 3.14.x
git pull
```

Run `deactivate` when finished.

## Check where this project's Python comes from

```bash
cat .venv/pyvenv.cfg
```

The `home` line should point to the mise 3.14 folder, for example `~/.local/share/mise/installs/python/3.14/bin`, shown as a full path.

## Setup checklist

- [x] Git installed: 2.54.0 (Apple Git-157)
- [x] mise and Python 3.15 already present (used by another project)
- [x] VS Code installed
- [x] GitHub account with 2FA
- [ ] Git name and noreply email set
- [ ] Repo created and cloned beside the other projects
- [ ] Python 3.14 installed and pinned with mise
- [ ] `.venv` created, and `python --version` shows 3.14.x
- [ ] VS Code interpreter set to `.venv`
- [ ] `mise.toml` committed and pushed
