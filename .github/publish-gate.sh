#!/usr/bin/env bash
# Decide whether a push to main publishes the agent-plugin.yaml version.
#
# Usage: publish-gate.sh [REPO_ROOT]   (default: current directory)
# Needs: full tag history in the checkout; `gh` authenticated; GITHUB_REPOSITORY (owner/name).
#
# Output: `publish=true` or `publish=false`, appended to $GITHUB_OUTPUT when set, else stdout.
# A one-line reason goes to stderr.
#   v<version> has no tag                          -> publish=true
#   v<version> names this commit                   -> publish=true (retries a partial publication)
#   v<version> names an earlier commit, the
#     package files are unchanged since it, and
#     its release exists                           -> publish=false
# Exit 0 for the cases above.
# Exit 1 when the package files changed without a version bump, or when the earlier tag has no
# release to stand on (GitHub answers 404). Exit 2 when agent-plugin.yaml carries no version,
# GITHUB_REPOSITORY is unset, or the release lookup fails for any other reason.
# Package files: agent-plugin.yaml, rules/, skills/, LICENSE.
set -euo pipefail

cd "${1:-.}"

emit() {
  if [ -n "${GITHUB_OUTPUT:-}" ]; then
    echo "publish=$1" >> "$GITHUB_OUTPUT"
  else
    echo "publish=$1"
  fi
}

version="$(sed -n 's/^version: //p' agent-plugin.yaml)"
if [ -z "$version" ]; then
  echo "publish-gate: agent-plugin.yaml has no version" >&2
  exit 2
fi
tag="v${version}"

if ! tagged="$(git rev-parse -q --verify "refs/tags/${tag}^{commit}")"; then
  echo "publish-gate: ${tag} is new; publishing" >&2
  emit true
  exit 0
fi

if [ "$tagged" = "$(git rev-parse HEAD)" ]; then
  echo "publish-gate: ${tag} names this commit; retrying its publication" >&2
  emit true
  exit 0
fi

if ! git diff --quiet "$tagged" HEAD -- agent-plugin.yaml rules skills LICENSE; then
  echo "publish-gate: package files changed since ${tag} without a version bump; raise version in agent-plugin.yaml" >&2
  exit 1
fi

if [ -z "${GITHUB_REPOSITORY:-}" ]; then
  echo "publish-gate: GITHUB_REPOSITORY is unset; cannot look up the ${tag} release" >&2
  exit 2
fi
if ! lookup="$(gh api "repos/${GITHUB_REPOSITORY}/releases/tags/${tag}" --jq .id 2>&1)"; then
  if [[ "$lookup" == *"HTTP 404"* ]]; then
    echo "publish-gate: ${tag} names ${tagged} but has no release; reconcile that publication or raise the version" >&2
    exit 1
  fi
  echo "publish-gate: release lookup for ${tag} failed: ${lookup}" >&2
  exit 2
fi

echo "publish-gate: package unchanged since ${tag} (${tagged}); nothing to publish" >&2
emit false
