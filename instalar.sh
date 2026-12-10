#!/bin/sh
# Mesmo instalador de install.sh, com o nome usado no kit de edição.
# Same installer as install.sh, under the name used by the video editing kit.
set -eu
exec sh "$(dirname "$0")/install.sh" "$@"
