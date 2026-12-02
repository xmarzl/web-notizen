#!/bin/zsh
# Baut die Browser-Version. Ergebnis: app/build/web/
# Pflicht-Umgebung (nie ins Repo): SERVER_URL.
# Optional: LOGOUT_URL (Abmelden bei Authelia). Ohne sie gibt es im Browser keinen Abmelden-Knopf.
# Der Browser braucht keine OIDC-Werte: Anmeldung macht Authelia vor Caddy (Cookie).
# --no-web-resources-cdn: CanvasKit liegt im Build, kein Abruf bei Google.
# Roboto liegt in app/fonts/, kein Abruf bei Google Fonts.
set -eu
APP_DIR="${0:A:h:h}"
: "${SERVER_URL:?SERVER_URL fehlt}"
flutter build web --release --no-web-resources-cdn --no-wasm-dry-run \
  --dart-define=SERVER_URL="$SERVER_URL" \
  --dart-define=LOGOUT_URL="${LOGOUT_URL:-}"
echo "Fertig: $APP_DIR/build/web"
