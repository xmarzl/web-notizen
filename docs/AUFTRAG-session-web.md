# Auftrag Session Web (Browser)

## Rolle
- Du arbeitest nur in `web-notizen`. Kein Android, kein Server-Code.
- Gemeinsamer Code liegt in `../kern-notizen`. Änderung dort: eigener Commit im Kern, dann Tests in App und Web.
- Orchestrator ist Claude. z.ai baut Funktion und Gerüst. Claude prüft und gestaltet.
- z.ai-Ablauf: Skill `zai-schleuse`, dann `zai-auftrag start` mit dem kleinsten Modell für das Gerüst. Anpassungen mit höherem Modell per `nacharbeit`.

## Stand
- Web-Version mit neuem Editor ist live. Gebaut aus dem alten Ordner.
- Dieses Repo baut identisch (geprüft). Nächste Auslieferung kommt aus `main` hier.

## Reihenfolge
1. Im Browser prüfen (nur Firefox): Shift+Enter, Strg+A, Strg+C, Einfügen aus Notion, `/`-Menü, Links, Mail, Telefon.
2. Drucken und PDF im Browser. `printing` lädt dort evtl. pdf.js von einem CDN. Caddy-CSP prüfen. Kein Abruf bei Dritten zulassen: wenn nötig lokal bündeln.
3. Tastenkürzel am PC: Strg+B, Strg+I, Strg+K, Strg+Z. Fehlende ergänzen.
4. Web-Funktionen für große Bildschirme: Ordnerleiste links, breiterer Editor.
5. Auslieferung: `deploy/deploy-web.sh` aus `main`. Vorher alte Version auf dem Server sichern.

## Regeln
- Keine neuen localhost-Server starten. Port 8080 läuft dauerhaft und gehört einem anderen Projekt.
- Jeder fertige Schritt sofort committen. Kein Push.
- Nur aus `main` ausliefern. Vor dem Ende alles nach `main` bringen. Kein Code bleibt in einem versteckten Worktree.
