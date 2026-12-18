"""Z-score del prezzo: di quante deviazioni standard il prezzo è lontano dalla sua media mobile."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class ZScore:
    """Z-score classico su finestra mobile di `finestra` giorni di borsa:

        z_t = (P_t - media(P)) / dev_std(P)

    con media e deviazione standard (campionaria, ddof=1) degli ultimi `finestra` prezzi, oggi compreso.
    Le fasce dividono i giorni per |z|: entro 1 (normale), fra 1 e 2 (lontano), oltre 2 (estremo)."""

    finestra: int = 20
    orizzonte: int = 5

    FASCE = ((-np.inf, -2.0, "Sotto −2"), (-2.0, -1.0, "Da −2 a −1"), (-1.0, 1.0, "Da −1 a +1"),
             (1.0, 2.0, "Da +1 a +2"), (2.0, np.inf, "Sopra +2"))

    def calcola(self, prezzo: pd.Series) -> pd.DataFrame:
        """Colonne prezzo, media, dev, z; nei primi `finestra - 1` giorni z è NaN. Con deviazione nulla (prezzo fermo)
        z è NaN."""
        finestra = prezzo.rolling(self.finestra, min_periods=self.finestra)
        media, dev = finestra.mean(), finestra.std()
        z = (prezzo - media) / dev.where(dev > 0)
        return pd.DataFrame({"prezzo": prezzo, "media": media, "dev": dev, "z": z})

    @staticmethod
    def percentile(z: pd.Series) -> float:
        """Quota (0-1) dei giorni dello storico con z minore o uguale a quello dell'ultimo giorno."""
        z = z.dropna()
        if not len(z):
            return float("nan")
        return float((z <= z.iloc[-1]).mean())

    def verifica(self, tabella: pd.DataFrame) -> pd.DataFrame:
        """Per ogni fascia di z: giorni, quota dei giorni, variazione media (%) del prezzo nei `orizzonte` giorni di
        borsa dopo e quota di volte in cui è salito. Se il prezzo torna verso la media, dopo z alti scende più spesso
        e dopo z bassi sale più spesso."""
        fwd = np.log(tabella["prezzo"].shift(-self.orizzonte) / tabella["prezzo"])
        d = tabella.assign(fwd=fwd).dropna(subset=["z", "fwd"])
        righe = []
        gruppi = [(nome, (d.z > lo) & (d.z <= hi)) for lo, hi, nome in self.FASCE] + [("Tutti", d.z.notna())]
        for nome, sel in gruppi:
            x = d.fwd[sel]
            righe.append({"Fascia": nome, "Giorni": int(sel.sum()), "Quota": float(sel.mean()) if len(d) else np.nan,
                          "Variazione media": float(100 * x.mean()) if len(x) else np.nan,
                          "Giorni in salita": float((x > 0).mean()) if len(x) else np.nan})
        return pd.DataFrame(righe)
