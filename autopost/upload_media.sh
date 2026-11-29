#!/usr/bin/env bash
# Send big video files to GitHub Release <tag> WITHOUT adding them to main's git history.
# Pushes a throwaway orphan branch media-inbox/<stamp>; the media-inbox workflow uploads the files
# as Release assets and deletes the branch. Then set `media_release: <tag>` on the queue entry.
# Usage: autopost/upload_media.sh <tag> <file> [file...]
set -euo pipefail
TAG="$1"; shift
ROOT=$(git rev-parse --show-toplevel); STAMP=$(date +%Y%m%d%H%M%S)-$$
W=$(mktemp -d); git -C "$ROOT" worktree add -q --detach "$W" HEAD
cd "$W"; git checkout -q --orphan "media-inbox/$STAMP"; git rm -rq --cached . >/dev/null; find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
mkdir -p "inbox/$TAG"; for f in "$@"; do cp "$f" "inbox/$TAG/"; done
git add inbox; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media inbox $TAG"
git push -q origin "media-inbox/$STAMP" 2>&1 | grep -v -i "warning\|lfs" || true
cd "$ROOT"; git worktree remove --force "$W"; git branch -D "media-inbox/$STAMP" >/dev/null 2>&1 || true
echo "pushed media-inbox/$STAMP; the media-inbox workflow will upload to release $TAG"
for f in "$@"; do echo "https://github.com/moneyincloud/reels/releases/download/$TAG/$(basename "$f")"; done
