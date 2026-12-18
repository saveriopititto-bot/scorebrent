from __future__ import annotations

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from brent.zscore import ZScore

from ..grafici import Grafici
from ..stile import Palette
from .base import Scheda


class SchedaZScore(Scheda):
    titolo = "Z-score"

    FINESTRE = {"20 giorni": 20, "60 giorni": 60, "120 giorni": 120, "250 giorni": 250}

    def mostra(self) -> None:
        st.subheader("Il prezzo è lontano dalla sua media?")
        scelta = st.segmented_control("Media e deviazione calcolate sugli ultimi", list(self.FINESTRE),
                                      default="20 giorni", required=True, key="zscore-finestra")
        zs = ZScore(self.FINESTRE.get(scelta, 20))
        tab = zs.calcola(self.ctx.base["eur"])
        validi = tab.dropna(subset=["z"])
        if not len(validi):
            st.warning("Non ci sono abbastanza prezzi per questa finestra.")
            return
        self._oggi(zs, validi)
        self._grafico(validi)
        self._verifica(zs, tab)

    def _oggi(self, zs: ZScore, validi: pd.DataFrame) -> None:
        oggi = validi.iloc[-1]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric(f"Z-score ({validi.index[-1]:%d/%m/%Y})", f"{oggi['z']:+.2f}",
                  help="Di quante deviazioni standard il prezzo di oggi è sopra (+) o sotto (−) la media.")
        c2.metric(f"Media a {zs.finestra} giorni", f"{oggi['media']:.2f} €",
                  f"{oggi['prezzo'] / oggi['media'] - 1:+.1%} il prezzo di oggi", delta_color="off",
                  help=f"Media dei prezzi in euro degli ultimi {zs.finestra} giorni di borsa, oggi compreso.")
        c3.metric("Deviazione std", f"{oggi['dev']:.2f} €",
                  help="Quanto il prezzo si allontana di solito dalla sua media nella finestra scelta.")
        c4.metric("Percentile storico", f"{zs.percentile(validi['z']):.0%}",
                  help=f"Quota dei giorni dal {validi.index[0]:%d/%m/%Y} con uno z-score minore o uguale a quello "
                       "di oggi.")
        z = abs(oggi["z"])
        lato = "sopra" if oggi["z"] > 0 else "sotto"
        if z >= 2:
            st.warning(f"Il prezzo è molto {lato} la media: succede in meno di un giorno su 20 se i prezzi "
                       "oscillano a caso attorno alla media.")
        elif z >= 1:
            st.info(f"Il prezzo è {lato} la media più del solito, ma non in modo eccezionale.")
        else:
            st.success("Il prezzo è vicino alla sua media: normale amministrazione.")
        st.latex(r"z_t=\frac{P_t-\bar P_{%d}}{s_{%d}}" % (zs.finestra, zs.finestra))

    def _grafico(self, validi: pd.DataFrame) -> None:
        inizio = self.ctx.confronto.t - pd.Timedelta(days=self.imp.giorni_grafico)
        d = validi.loc[inizio:, ["z"]].rename_axis("Data").reset_index()
        if not len(d):
            return
        d["Fascia"] = np.select([d.z.abs() >= 2, d.z.abs() >= 1], ["Oltre ±2", "Fra ±1 e ±2"], "Entro ±1")
        asse = Grafici.asse_x()
        linea = alt.Chart(d).mark_line(color=Palette.N400, strokeWidth=1).encode(x=asse, y="z:Q")
        punti = alt.Chart(d).mark_circle(size=24).encode(
            x=asse, y=alt.Y("z:Q", title="Z-score"),
            color=alt.Color("Fascia:N", title=None, legend=alt.Legend(orient="bottom"),
                            scale=alt.Scale(domain=["Entro ±1", "Fra ±1 e ±2", "Oltre ±2"],
                                            range=[Palette.BLUE_GREEN, Palette.ORANGE, Palette.ROSSO])),
            tooltip=[alt.Tooltip("Data:T", title="Data", format="%d/%m/%Y"), alt.Tooltip("z:Q", format="+.2f")])
        righe = pd.DataFrame({"y": [-2, -1, 0, 1, 2], "tipo": ["2", "1", "0", "1", "2"]})
        soglie = alt.Chart(righe).mark_rule(color=Palette.N500).encode(
            y="y:Q", strokeDash=alt.StrokeDash("tipo:N", legend=None,
                                               scale=alt.Scale(domain=["0", "1", "2"], range=[[1, 0], [2, 3], [5, 3]])))
        st.altair_chart(soglie + linea + punti, width="stretch")
        Grafici.nel_tempo(validi.loc[inizio:, ["prezzo", "media"]].rename(
            columns={"prezzo": "Euro al barile", "media": "Media mobile"}), "Prezzo al barile")
        st.caption("Sopra: lo z-score nel periodo scelto, con le linee a 0, ±1 e ±2. Sotto: il prezzo e la sua media "
                   "mobile sulla stessa finestra.")

    def _verifica(self, zs: ZScore, tab: pd.DataFrame) -> None:
        st.markdown(f"**Il prezzo torna verso la media?** Cosa ha fatto il Brent nei {zs.orizzonte} giorni di borsa "
                    "dopo ogni fascia di z-score, su tutto lo storico.")
        ver = zs.verifica(tab).assign(Quota=lambda d: 100 * d["Quota"],
                                      **{"Giorni in salita": lambda d: 100 * d["Giorni in salita"]})
        st.dataframe(
            ver.rename(columns={"Quota": "Quota dei giorni (%)",
                                "Variazione media": f"Brent nei {zs.orizzonte} giorni dopo (%)",
                                "Giorni in salita": "Volte in cui è salito (%)"}),
            hide_index=True,
            column_config={"Quota dei giorni (%)": st.column_config.NumberColumn(format="%.1f"),
                           f"Brent nei {zs.orizzonte} giorni dopo (%)": st.column_config.NumberColumn(format="%+.2f"),
                           "Volte in cui è salito (%)": st.column_config.NumberColumn(format="%.0f")},
        )
        st.caption("Se dopo gli z-score alti il Brent scende più spesso che in «Tutti» e dopo quelli bassi sale più "
                   "spesso, il prezzo tende a tornare verso la media. Se succede il contrario, i movimenti tendono a "
                   "proseguire. Prezzi in euro; analisi sui dati di mercato, non è un consiglio di investimento.")
