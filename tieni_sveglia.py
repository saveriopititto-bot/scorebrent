"""Antifreeze: apre l'app su Streamlit Cloud in un browser vero, così non va in ibernazione per inattività.

Streamlit Cloud mette a dormire le app che nessuno apre per un po'. Una semplice richiesta HTTP non basta a
tenerle sveglie, perché conta solo una sessione vera (quella che parte nel browser): per questo lo script usa
Chromium con Playwright. Se l'app dorme già, preme il bottone per risvegliarla. Poi aspetta che l'app sia
caricata davvero; se non ci riesce esce con codice 1, così il workflow fallisce e GitHub lo segnala.

Lo lancia ogni poche ore il workflow «Antifreeze» (.github/workflows/antifreeze.yml).

Esempi:
    python tieni_sveglia.py                                   # https://scorebrent.streamlit.app/
    python tieni_sveglia.py --url http://localhost:8501/      # prova su un'app avviata in locale
"""
from __future__ import annotations

import argparse
import sys
import time

URL = "https://scorebrent.streamlit.app/"
# Testo del bottone della pagina «This app has gone to sleep» di Streamlit Cloud.
BOTTONE_SVEGLIA = "Yes, get this app back up!"
# Contenitore dell'app: su Streamlit Cloud sta in un iframe, in locale direttamente nella pagina.
APP_CARICATA = '[data-testid="stAppViewContainer"]'


def _app_caricata(pagina) -> bool:
    """Vero se una delle cornici della pagina (anche l'iframe di Streamlit Cloud) mostra l'app."""
    for cornice in pagina.frames:
        try:
            if cornice.query_selector(APP_CARICATA):
                return True
        except Exception:  # cornice che si sta ricaricando
            continue
    return False


def sveglia(url: str = URL, attesa_s: float = 180.0, chromium: str | None = None) -> bool:
    """Apre `url`, risveglia l'app se dorme e aspetta che sia caricata. Restituisce True se l'app risponde.
    `chromium` è l'eseguibile del browser, se non si usa quello installato da `playwright install`."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chromium)
        try:
            pagina = browser.new_page()
            pagina.goto(url, wait_until="domcontentloaded", timeout=60_000)
            limite = time.monotonic() + attesa_s
            premuto = False
            while time.monotonic() < limite:
                if _app_caricata(pagina):
                    print(f"App sveglia: {url}" + (" (era in ibernazione, risvegliata)" if premuto else ""))
                    # resta un po' sulla pagina, così la sessione conta come una visita
                    pagina.wait_for_timeout(10_000)
                    return True
                bottone = pagina.get_by_role("button", name=BOTTONE_SVEGLIA)
                if not premuto and bottone.count() > 0:
                    print("L'app era in ibernazione: la risveglio.")
                    bottone.first.click()
                    premuto = True
                pagina.wait_for_timeout(2_000)
            print(f"L'app non si è caricata entro {attesa_s:.0f} secondi: {url}", file=sys.stderr)
            return False
        finally:
            browser.close()


def main(argv: list[str] | None = None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--url", default=URL, help=f"indirizzo dell'app (default {URL})")
    a.add_argument("--attesa", type=float, default=180.0, help="secondi massimi di attesa (default 180)")
    a.add_argument("--chromium", help="eseguibile di Chromium (default quello di `playwright install`)")
    args = a.parse_args(argv)
    return 0 if sveglia(args.url, args.attesa, args.chromium) else 1


if __name__ == "__main__":
    sys.exit(main())
