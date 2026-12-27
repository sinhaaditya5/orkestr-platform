#!/usr/bin/env bash
# Start/stop the project-local OmniRoute gateway on 127.0.0.1:20128.
# All state (database, secrets, any files OmniRoute writes under $HOME) stays in .local/.
set -euo pipefail
source "$(dirname "$0")/env.sh"
export HOME="$ORKESTR_ROOT/.local/home"
export DATA_DIR="$ORKESTR_ROOT/.local/omniroute"
export PORT="${OMNIROUTE_PORT:-20128}"
export OMNIROUTE_SERVER_HOST=127.0.0.1
mkdir -p "$HOME" "$DATA_DIR"

SECRETS="$DATA_DIR/secrets.env"
if [ ! -f "$SECRETS" ]; then
  umask 077
  {
    echo "JWT_SECRET=$(openssl rand -base64 48 | tr -d '\n')"
    echo "API_KEY_SECRET=$(openssl rand -hex 32)"
    echo "STORAGE_ENCRYPTION_KEY=$(openssl rand -hex 32)"
    echo "INITIAL_PASSWORD=$(openssl rand -hex 16)"
    echo "REQUIRE_API_KEY=true"
  } > "$SECRETS"
fi
set -a; source "$SECRETS"; set +a

cli() { node "$ORKESTR_ROOT/tools/agent/node_modules/omniroute/bin/omniroute.mjs" "$@"; }
case "${1:-status}" in
  start)  cli serve --daemon --no-open --no-tray --port "$PORT" ;;
  stop)   cli stop --port "$PORT" ;;
  status) if curl -fsS -m 3 -o /dev/null "http://127.0.0.1:$PORT/api/monitoring/health" 2>/dev/null; then
            echo "gateway up http://127.0.0.1:$PORT"; else echo "gateway down"; fi ;;
  cli)    shift; cli "$@" ;;
  *)      echo "usage: $0 {start|stop|status|cli <args>}" >&2; exit 2 ;;
esac
