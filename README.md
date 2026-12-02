# web-notizen

Notizen im Browser, gebaut mit Flutter Web.
Anmeldung über das Authelia-Cookie derselben Herkunft.

## Bauen
Voraussetzung: Flutter SDK und `kern-notizen` im Nachbarordner.

```
SERVER_URL=https://<DOMAIN> tool/build_web.sh
```

## Teil des Notizen-Systems
| Repo | Inhalt |
|---|---|
| `app-notizen` | Android-App (Hülle: Start, Build) |
| `web-notizen` | Browser-Version (Hülle: Start, Build) |
| `kern-notizen` | Gemeinsamer Flutter-Code: Seiten, Daten, Sync, Login, Editor |
| `backend-notizen` | Server: Fastify, TypeScript, PostgreSQL |

`app-notizen` und `web-notizen` binden `kern-notizen` per Pfad ein (`path: ../kern-notizen`).
Beide Repos müssen nebeneinander im selben Ordner liegen.
Konfiguration nur über Umgebungsvariablen oder `--dart-define`. Keine Hosts, IPs oder Tokens im Repo.

## Lizenz
Lizenz: [PolyForm Noncommercial 1.0.0](LICENSE).

| Nutzung | Erlaubt? |
|---|---|
| Privat, Hobby, Lernen | ✅ ja |
| Ändern und weitergeben, nicht kommerziell | ✅ ja |
| Verkaufen, kommerziell vertreiben, in kommerzielle Produkte einbauen | 🔴 nein, nur mit eigener Lizenz |

Kommerzielle Lizenz: Anfrage per Issue in diesem Repo.

Hinweis: Die Lizenz ist quelloffen (Source available), aber keine OSI-Open-Source-Lizenz.
Grund: Das Verbot der kommerziellen Nutzung widerspricht der Open-Source-Definition.

Die Schrift Roboto liegt unter Apache License 2.0 (`fonts/Roboto_LICENSE.txt`).
