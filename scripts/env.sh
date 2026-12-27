# Source this to keep every tool's cache and state inside the repo. Nothing here touches your shell profile.
ORKESTR_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
export ORKESTR_ROOT
export npm_config_cache="$ORKESTR_ROOT/.local/npm-cache"
export PLAYWRIGHT_BROWSERS_PATH="$ORKESTR_ROOT/.local/ms-playwright"
export COREPACK_HOME="$ORKESTR_ROOT/.local/corepack"
export NEXT_TELEMETRY_DISABLED=1
export PATH="$ORKESTR_ROOT/tools/agent/node_modules/.bin:$ORKESTR_ROOT/node_modules/.bin:$PATH"
