#!/usr/bin/env bash
# Run the project-local OpenCode 2 with all config, data, cache and state under .local/.
set -euo pipefail
source "$(dirname "$0")/env.sh"
export XDG_CONFIG_HOME="$ORKESTR_ROOT/.local/xdg/config"
export XDG_DATA_HOME="$ORKESTR_ROOT/.local/xdg/data"
export XDG_CACHE_HOME="$ORKESTR_ROOT/.local/xdg/cache"
export XDG_STATE_HOME="$ORKESTR_ROOT/.local/xdg/state"
export OPENCODE_DISABLE_CLAUDE_CODE=1   # keep Claude Code's global rules and skills out of OpenCode
KEY="$ORKESTR_ROOT/.local/omniroute/client.key"
if [ -f "$KEY" ]; then OMNIROUTE_API_KEY="$(cat "$KEY")"; export OMNIROUTE_API_KEY; fi
exec "$ORKESTR_ROOT/tools/agent/node_modules/.bin/opencode2" "$@"
