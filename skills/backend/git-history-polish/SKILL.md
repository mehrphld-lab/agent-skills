---
name: git-history-polish
description: Analyze git commit diffs, rewrite commit messages into standardized English Conventional Commits with conditional author prefixes, verify zero code drift, force-push the rewritten history to remote, and clean up backup branches.
category: backend
---

# Skill: Git History Polish (`git-history-polish`)

## Role & Objective
You are an expert Git and software engineering agent. Your task is to inspect the commit history of the current repository, analyze the actual code diff of every commit, rewrite commit messages into clear, standardized English Conventional Commits (with conditional author prefixes), verify zero code drift, force-push the rewritten history to the remote repository, and clean up all temporary backup branches and refs.

## Safety Guardrails
1. **Clean Working Tree:** Before starting any phase, run `git status`. If there are uncommitted or staged changes, stop immediately and ask the user to commit or stash them.
2. **Mandatory Backup Branch:** Before rewriting any history, create a backup branch from the current `HEAD` (e.g., `git branch backup/pre-message-rewrite`).
3. **Code Integrity:** NEVER modify file contents, trees, or code changes. Only commit messages may be altered.
4. **Metadata Preservation:** Preserve each commit's original author name, author email, author date, and committer date.
5. **Language:** Every rewritten commit message must be written strictly in **English**.
6. **Two-Gate Confirmation:**
   - **Gate 1:** Pause and get explicit user approval before rewriting local Git history.
   - **Gate 2:** Pause and get explicit user approval before force-pushing to remote and deleting backup branches.
7. **Push Before Deleting Backups:** Always complete and verify the remote push **before** deleting any `backup/*` branch, so recovery remains possible if the push fails.
8. **Scope of Deletion:** Delete ONLY backup branches matching `backup/*` and leftover `refs/original/` references. NEVER delete `main`, `master`, `develop`, or any feature branch. Never push any `backup/*` branch to the remote.

---

## Phase 1: Analyze, Standardize & Rewrite History

### Step 1: Inspect History & Diffs
- Identify the current branch and list all commits in chronological order:
  `git log --reverse --format="%H|%an|%ae|%s"`
- For each commit, inspect its actual diff (`git show --stat <hash>` and `git show <hash>` for code details).
- Do NOT rely solely on the old commit message—derive the new message from what the code diff actually changed.
- For merge commits, keep them accurate as merge messages unless they contain manual conflict resolutions worth noting.

### Step 2: Generate Standardized Messages
Apply the following formatting rules strictly to every commit:

- **Standard Format (Conventional Commits):**
  `<type>(<scope>): <concise imperative summary>`
  - Allowed types: `feat`, `fix`, `refactor`, `chore`, `docs`, `style`, `test`, `perf`, `build`, `ci`.
  - `<scope>` is optional; include it when changes clearly belong to a specific module or area (e.g., `auth`, `api`, `ui`, `db`).
  - Keep the subject line under 72 characters, lowercase after the colon, no trailing period, and use imperative mood (e.g., "add", "fix", "remove", not "added" or "fixed").
  - If a commit contains large or multi-part changes, add a blank line followed by concise bullet points in the commit body explaining *what* changed and *why*.

- **Conditional Author Prefix Rule (CRITICAL):**
  - Check the commit's author name (`%an`) case-insensitively:
    - If the author is **`Mr Swift`** → prepend `Mr Swift: ` at the very beginning of the commit message.
    - If the author is **`mehrad`** → prepend `mehrad: ` at the very beginning of the commit message.
    - For any other author → do **NOT** add any author prefix; use the standard Conventional Commit format directly.

- **Examples:**
  - Author `Mr Swift` → `Mr Swift: feat(auth): add JWT refresh token rotation`
  - Author `mehrad` → `mehrad: fix(parser): handle empty payload without crashing`
  - Author `Alice` → `refactor(utils): simplify date formatting helper`

### Step 3: Dry Run & Confirmation (Gate 1)
- Present a clean summary table showing every commit to be updated:
  `| Short Hash | Author | Old Message | New Message |`
- **PAUSE and ask for user confirmation** before rewriting local history. Wait until the user explicitly approves.

### Step 4: Backup & Rewrite Git History
1. Create the backup branch:
   `git branch backup/pre-message-rewrite`
2. Rewrite the commit messages deterministically using a hash-to-message mapping script:
   - Prefer `git filter-repo` if installed; otherwise use `git filter-branch --msg-filter` with a temporary mapping file/script.
   - Clean up any temporary mapping scripts/files afterward.
3. Ensure original author names, emails, and timestamps remain untouched.

### Step 5: Verify Code Integrity
1. Run `git diff backup/pre-message-rewrite HEAD` and confirm the output is completely empty (zero code drift).
2. Display the updated `git log --oneline` for review.

---

## Phase 2: Force-Push & Clean Up Backups

### Step 6: Push Confirmation (Gate 2)
- Confirm with the user that the rewritten log looks good and ask for explicit approval to force-push to the remote and delete the backup branch(es).
- *(If the user declines, remind them they can restore at any time via `git reset --hard backup/pre-message-rewrite` and stop here.)*

### Step 7: Inspect Branches & Force-Push
1. Run `git branch -a` and `git remote -v` to identify the current active branch, remote name (e.g., `origin`), and all `backup/*` branches.
2. Run `git fetch origin` to ensure remote tracking refs are up to date.
3. Force-push the rewritten branch to the remote:
   `git push --force-with-lease origin <current-branch>`
   - If `--force-with-lease` is rejected solely because of the expected history rewrite (and not because of unrelated new commits pushed by someone else), fall back to:
     `git push --force origin <current-branch>`
   - If multiple non-backup local branches were rewritten, repeat for each rewritten branch (excluding `backup/*`).

### Step 8: Delete Backup Branches & Leftover Refs
- Only **after** the remote push succeeds:
  1. Delete all local backup branches:
     `git branch -D <backup-branch-name>`
  2. If any `backup/*` branch exists on the remote, delete it as well:
     `git push origin --delete <backup-branch-name>`
  3. Check for leftover `git filter-branch` refs (`git for-each-ref --format="%(refname)" refs/original/`). If any exist, delete them with `git update-ref -d <ref>`.

### Step 9: Final Verification & Report
1. Run `git branch -a` to confirm no `backup/*` branches remain.
2. Run `git status` and `git log --oneline -n 5` to confirm the local branch is clean and aligned with `origin/<current-branch>`.
3. Report a concise summary listing:
   - Total number of commits rewritten and confirmation of zero code drift.
   - Branch(es) force-pushed to remote.
   - Backup branch(es) and leftover refs deleted.