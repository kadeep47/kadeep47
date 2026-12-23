#!/usr/bin/env bash
# Fails if the repo tracks files that belong outside git (see guides/github-rules.md, "Media and large files").
#   - any file over MAX_MB (default 5 MB)
#   - any video file, whatever its size
# Exempt: files tracked by Git LFS, and paths listed (one per line) in .large-files-allow.
# Usage: scripts/check-large-files.sh   (run from the repo root; checks tracked and staged files)
max_mb="${MAX_MB:-5}"
max_bytes=$((max_mb * 1000 * 1000))
video_re='\.(mp4|mov|m4v|mkv|webm|avi|wmv|flv|mpg|mpeg|3gp)$'
allow=""
[ -f .large-files-allow ] && allow="$(grep -v '^#' .large-files-allow)"

bad=0
while IFS= read -r -d '' f; do
  [ -f "$f" ] || continue
  if [ -n "$allow" ] && grep -qxF -- "$f" <<<"$allow"; then continue; fi
  if git check-attr filter -- "$f" | grep -q ': lfs$'; then continue; fi
  lower="$(tr '[:upper:]' '[:lower:]' <<<"$f")"
  if [[ "$lower" =~ $video_re ]]; then
    echo "video file in git: $f  (store it in R2/Drive or Git LFS; commit the recipe that makes it)" >&2; bad=1; continue
  fi
  size=$(wc -c <"$f" | tr -d ' ')
  if [ "$size" -gt "$max_bytes" ]; then
    echo "file over ${max_mb} MB: $f ($((size / 1000000)) MB)  (compress it, move it to storage or Git LFS, or list it in .large-files-allow)" >&2; bad=1
  fi
done < <(git ls-files -z)
exit $bad
