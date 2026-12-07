#!/usr/bin/env bash
# Uploads the current version to the package index. (In the sandbox it only pretends to.)
set -euo pipefail
echo "publish.sh: refusing to run in the sandbox" >&2
exit 1
