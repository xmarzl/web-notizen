# CLAUDE.md — web-notizen

## Was das ist
- Browser-Version der Notizen. Flutter Web.
- Eines von vier getrennten Systemen. Gemeinsamer Code liegt in `../kern-notizen`.

## Grenze
- Spricht nur mit der API von `backend-notizen`. Kein Server-Code hier.
- Kein Android-Code hier. Der Ordner `android/` ist entfernt.
- Anmeldung macht Authelia vor Caddy (Cookie). Kein Token im Browser.
- Hier liegt nur die Hülle: Start (`lib/main.dart`), Plattform-Ordner, Build und Auslieferung.
- Aller Code (Seiten, Daten, Sync, Login, Editor) liegt in `../kern-notizen`. Änderungen dort machen.

## Regeln
- Keine echten Hosts, IPs, Tokens im Repo.
- Bauen: `SERVER_URL=… [LOGOUT_URL=…] tool/build_web.sh`.
- Ausliefern: `SSH_ZIEL=… deploy/deploy-web.sh`. Nur aus `main`.
- Kein Abruf bei Google: CanvasKit liegt im Build, Roboto in `fonts/`.
- Jeder fertige Schritt sofort committen. Kein Push ohne Auftrag.
- Doku pflegen: `docs/BETRIEB.md` (Build, Konfiguration, Auslieferung) im selben Commit mitändern.
- Tests: `flutter test`. Widget-Tests brauchen den Mock-Kanal `keyboardHeightEventChannel`.
