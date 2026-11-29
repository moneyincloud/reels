#!/usr/bin/env bash
# Send big video files to GitHub Release <tag> WITHOUT adding them to main's git history.
# Builds a tiny orphan commit (inbox/<tag>/<files>) with git plumbing (no checkout, no disk copy of the repo),
# pushes it as branch media-inbox/<stamp>; the media-inbox workflow uploads the files as Release assets
# and deletes the branch. Then set `media_release: <tag>` on the queue entry.
# Usage: autopost/upload_media.sh <tag> <file> [file...]
set -euo pipefail
TAG="$1"; shift
STAMP=$(date +%Y%m%d%H%M%S)-$$
files=""
for f in "$@"; do
  h=$(git hash-object -w "$f"); files+="100644 blob $h	$(basename "$f")"$'\n'
done
t_files=$(printf "%s" "$files" | git mktree)
t_tag=$(printf "040000 tree %s\t%s\n" "$t_files" "$TAG" | git mktree)
# the workflow file must be inside the pushed commit for GitHub to run it
wf=$(git hash-object -w "$(git rev-parse --show-toplevel)/.github/workflows/media-inbox.yml")
t_wf=$(printf "100644 blob %s\tmedia-inbox.yml\n" "$wf" | git mktree)
t_gh=$(printf "040000 tree %s\tworkflows\n" "$t_wf" | git mktree)
t_root=$(printf "040000 tree %s\t.github\n040000 tree %s\tinbox\n" "$t_gh" "$t_tag" | git mktree)
c=$(git -c user.name=Claude -c user.email=noreply@anthropic.com commit-tree "$t_root" -m "media inbox $TAG")
git push -q origin "$c:refs/heads/media-inbox/$STAMP" 2>&1 | grep -v -i "warning\|lfs\|gh.io" || true
echo "pushed media-inbox/$STAMP; the media-inbox workflow will upload to release $TAG"
for f in "$@"; do echo "https://github.com/moneyincloud/reels/releases/download/$TAG/$(basename "$f")"; done
