#!/bin/sh
# Install the git hook that backs up every commit to the "drive" remote.
#
# The working copy lives outside Google Drive (fast, no .venv/node_modules syncing);
# a bare repository inside Google Drive receives every commit automatically.
# Usage (from the project root): sh scripts/install-git-hooks.sh
set -eu

hook_path="$(git rev-parse --git-path hooks)/post-commit"

cat > "$hook_path" <<'HOOK'
#!/bin/sh
# Push every branch to the "drive" backup remote after each commit.
# A failure (Drive paused, drive letter missing) never blocks the commit:
# the next successful push sends everything that is missing.
if git remote get-url drive >/dev/null 2>&1; then
    git push --quiet --all drive 2>/dev/null \
        || echo "warning: backup to the 'drive' remote failed; run 'git push --all drive' later." >&2
fi
HOOK

chmod +x "$hook_path"
echo "Installed $hook_path"
