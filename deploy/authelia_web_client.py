#!/usr/bin/env python3
"""Trägt für den Browser-Client der Notizen-App zwei Dinge in Authelia ein.

1. Rückkehr-Adresse  <ORIGIN>/auth/callback  beim Client <CLIENT_ID>.
2. CORS: Token-Aufruf und Userinfo aus <ORIGIN> erlauben (identity_providers.oidc.cors).

Aufruf auf dem Server (als root):
  python3 authelia_web_client.py pruefen  <Konfig> <CLIENT_ID> <ORIGIN>
  python3 authelia_web_client.py anwenden <Konfig> <CLIENT_ID> <ORIGIN>

pruefen   schreibt nichts. Rechnet auf einer Kopie im Speicher und meldet nur Ja/Nein.
anwenden  sichert die Konfig (<Konfig>.bak-notizen-web-<Zeit>) und schreibt sie.
Neustart von Authelia macht dieses Skript NIE. Er beendet alle Sitzungen.

Regeln:
- Gibt nie Inhalt der Konfiguration aus. Nur Zeilennummern, Zähler und Ja/Nein.
- Ändert nur zwei Stellen. Alles andere bleibt Zeichen für Zeichen gleich.
- Prüft danach per YAML, dass sich NUR diese zwei Stellen geändert haben.
"""
import copy
import shutil
import sys
import time

import yaml


def finde_oidc_kinder(zeilen):
    """Zeile und Einrückung von `clients:` unter identity_providers.oidc."""
    treffer = [
        (i, len(z) - len(z.lstrip()))
        for i, z in enumerate(zeilen)
        if z.strip() == "clients:"
    ]
    if len(treffer) != 1:
        raise SystemExit(f"FEHLER: {len(treffer)} Zeilen 'clients:', erwartet 1")
    return treffer[0]


def aendern(zeilen, client_id, origin):
    neu = list(zeilen)

    # 1. Rückkehr-Adresse
    suche = f"client_id: '{client_id}'"
    start = [i for i, z in enumerate(neu) if z.strip().lstrip("- ").strip() == suche]
    if len(start) != 1:
        raise SystemExit(f"FEHLER: {len(start)} Treffer für den Client, erwartet 1")
    s = start[0]
    ende = next(
        (i for i in range(s + 1, len(neu)) if neu[i].lstrip().startswith("- client_id:")),
        len(neu),
    )
    ru = [i for i in range(s + 1, ende) if neu[i].strip() == "redirect_uris:"]
    if len(ru) != 1:
        raise SystemExit(f"FEHLER: {len(ru)} 'redirect_uris:' im Client, erwartet 1")
    r = ru[0]
    r_ein = len(neu[r]) - len(neu[r].lstrip())
    letzte = r
    j = r + 1
    while j < ende and neu[j].lstrip().startswith("- ") and (
        len(neu[j]) - len(neu[j].lstrip()) >= r_ein
    ):
        letzte = j
        j += 1
    if letzte == r:
        raise SystemExit("FEHLER: redirect_uris ohne Eintrag")
    ein = " " * (len(neu[letzte]) - len(neu[letzte].lstrip()))
    uri = f"{origin}/auth/callback"
    if any(uri in z for z in neu[r : letzte + 1]):
        print("Rückkehr-Adresse: schon vorhanden")
    else:
        neu.insert(letzte + 1, f"{ein}- '{uri}'")
        print(f"Rückkehr-Adresse: nach Zeile {letzte + 1} eingefügt")

    # 2. CORS
    c_zeile, c_ein = finde_oidc_kinder(neu)
    vorhanden = [
        i for i, z in enumerate(neu)
        if z.strip() == "cors:" and len(z) - len(z.lstrip()) == c_ein
    ]
    if vorhanden:
        raise SystemExit(
            "FEHLER: cors-Block existiert schon. Von Hand prüfen, nichts geändert."
        )
    pad = " " * c_ein
    block = [
        f"{pad}cors:",
        f"{pad}  endpoints:",
        f"{pad}    - 'token'",
        f"{pad}    - 'userinfo'",
        f"{pad}  allowed_origins:",
        f"{pad}    - '{origin}'",
    ]
    # Vor `clients:`; eine Kommentarzeile direkt davor gehört zu clients und bleibt dran.
    pos = c_zeile
    while pos > 0 and neu[pos - 1].lstrip().startswith("#"):
        pos -= 1
    neu[pos:pos] = block
    print(f"CORS: Block vor Zeile {pos + 1} eingefügt")
    return neu


def pruefe_unterschied(alt_text, neu_text, client_id, origin):
    alt = yaml.safe_load(alt_text)
    neu = yaml.safe_load(neu_text)
    erwartet = copy.deepcopy(alt)
    oidc = erwartet["identity_providers"]["oidc"]
    for c in oidc["clients"]:
        if c["client_id"] == client_id:
            if f"{origin}/auth/callback" not in c["redirect_uris"]:
                c["redirect_uris"].append(f"{origin}/auth/callback")
    oidc["cors"] = {
        "endpoints": ["token", "userinfo"],
        "allowed_origins": [origin],
    }
    gleich = erwartet == neu
    print(f"YAML lesbar: ja")
    print(f"Nur diese zwei Stellen geändert: {'ja' if gleich else 'NEIN'}")
    return gleich


def main():
    if len(sys.argv) != 5 or sys.argv[1] not in ("pruefen", "anwenden"):
        print(__doc__)
        return 2
    modus, pfad, client_id, origin = sys.argv[1:5]
    alt_text = open(pfad, encoding="utf-8").read()
    ende_nl = alt_text.endswith("\n")
    zeilen = alt_text.split("\n")
    neu_zeilen = aendern(zeilen, client_id, origin)
    neu_text = "\n".join(neu_zeilen)
    if ende_nl and not neu_text.endswith("\n"):
        neu_text += "\n"
    if not pruefe_unterschied(alt_text, neu_text, client_id, origin):
        return 1
    if modus == "pruefen":
        print("Nichts geschrieben (Prüfmodus).")
        return 0
    sicherung = f"{pfad}.bak-notizen-web-{time.strftime('%Y%m%d-%H%M%S')}"
    shutil.copy2(pfad, sicherung)
    open(pfad, "w", encoding="utf-8").write(neu_text)
    print(f"Geschrieben. Sicherung: {sicherung}")
    print("Authelia ist NICHT neu gestartet. Neustart nur nach Go von Marcell.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
