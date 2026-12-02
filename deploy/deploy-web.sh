#!/bin/zsh
# Liefert den Web-Build aus: Dateien nach /opt/notizen/web (rsync, mit --delete).
# Pflicht-Umgebung (nie ins Repo): SSH_ZIEL.
# Vorher bauen: tool/build_web.sh. Caddy-Block liegt im Repo backend-notizen (deploy/).
set -eu
: "${SSH_ZIEL:?SSH_ZIEL fehlt}"
HIER="${0:A:h}"
BUILD="${HIER:h}/build/web"
[[ -f "$BUILD/index.html" ]] || { echo "Kein Build in $BUILD"; exit 1; }
ssh "$SSH_ZIEL" "mkdir -p /opt/notizen/web"
rsync -az --delete "$BUILD/" "$SSH_ZIEL:/opt/notizen/web/"
echo "Dateien ausgeliefert."
