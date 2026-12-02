# web-notizen — Build, Konfiguration, Auslieferung

## Überblick
- Browser-Version der Notizen. Flutter Web.
- Aller Code liegt in `../kern-notizen`. Hier liegen Start, Web-Ordner, Build und Auslieferung.

## Voraussetzungen
- Flutter (siehe `pubspec.yaml`).
- Pfad `../kern-notizen` neben diesem Ordner.

## Konfiguration
| Variable | Pflicht | Bedeutung |
|---|---|---|
| `SERVER_URL` | ja | Adresse der API, z. B. `https://<DOMAIN>` |
| `LOGOUT_URL` | nein | Adresse zum Abmelden bei Authelia. Leer = kein Abmelden-Knopf |
| `SSH_ZIEL` | nur Auslieferung | `benutzer@<SERVER>` |

- Werte nie ins Repo. Nur Umgebung oder `--dart-define`.
- Anmeldung: Authelia vor Caddy setzt ein Cookie. Der Browser hält kein Token.

## Bauen
```
SERVER_URL=https://<DOMAIN> [LOGOUT_URL=https://<AUTH-DOMAIN>/logout] tool/build_web.sh
```
- Ergebnis: `build/web/`.
- CanvasKit liegt im Build. Roboto liegt in `fonts/`. Kein Abruf bei Dritten.

## Testen
- Alle Tests liegen in `../kern-notizen`: `flutter test`.
- Bilder der Oberfläche: `NOTIZEN_BILDER=<Ordner> flutter test test/web_oberflaeche_test.dart`.

## Ausliefern
```
SSH_ZIEL=benutzer@<SERVER> deploy/deploy-web.sh
```
- Nur aus `main`.
- Vorher Sicherung auf dem Server anlegen.
- Das Skript kopiert `build/web/` per rsync nach `/opt/notizen/web` (mit `--delete`).
- Caddy-Block und Authelia-Regeln liegen in `backend-notizen/deploy/`.

## Symbole
- Quelle: `../kern-notizen/assets/logo*.svg` (offenes Buch mit Stift).
- Favicon und Web-Symbole in `web/` stammen daraus.

## Pflege
- Jede Änderung an Build, Konfiguration oder Auslieferung ändert diese Datei im selben Commit.
