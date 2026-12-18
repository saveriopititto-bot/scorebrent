import numpy as np
import pandas as pd
import pytest

from brent.zscore import ZScore


def serie(valori):
    return pd.Series(valori, index=pd.bdate_range("2024-01-01", periods=len(valori)), dtype=float)


def test_z_e_scarto_dalla_media_in_deviazioni_standard():
    p = serie([1, 2, 3, 4, 10])
    t = ZScore(finestra=3).calcola(p)
    assert t.z.iloc[:2].isna().all()
    ultimi = np.array([3, 4, 10.0])
    assert t.media.iloc[-1] == pytest.approx(ultimi.mean())
    assert t.dev.iloc[-1] == pytest.approx(ultimi.std(ddof=1))
    assert t.z.iloc[-1] == pytest.approx((10 - ultimi.mean()) / ultimi.std(ddof=1))
    assert t.z.iloc[2] == pytest.approx(1.0)  # 1, 2, 3: media 2, deviazione 1


def test_prezzo_fermo_non_da_z():
    assert ZScore(finestra=3).calcola(serie([5, 5, 5, 5])).z.isna().all()


def test_z_invariante_per_scala_e_traslazione():
    p = serie(np.random.default_rng(0).normal(60, 3, 100))
    z1, z2 = ZScore(20).calcola(p).z, ZScore(20).calcola(2 * p + 7).z
    np.testing.assert_allclose(z1.dropna(), z2.dropna())


def test_percentile():
    assert ZScore.percentile(pd.Series([0.0, 1.0, 2.0, 3.0])) == pytest.approx(1.0)
    assert ZScore.percentile(pd.Series([3.0, 1.0, 2.0, 0.0])) == pytest.approx(0.25)
    assert np.isnan(ZScore.percentile(pd.Series([np.nan])))


def test_verifica_fasce_coprono_tutti_i_giorni():
    p = serie(60 * np.exp(np.cumsum(np.random.default_rng(1).normal(0, 0.02, 600))))
    zs = ZScore(20, orizzonte=5)
    v = zs.verifica(zs.calcola(p)).set_index("Fascia")
    assert list(v.index) == [f[2] for f in ZScore.FASCE] + ["Tutti"]
    assert v.Giorni.drop("Tutti").sum() == v.Giorni["Tutti"] == 600 - 19 - 5
    assert v.Quota.drop("Tutti").sum() == pytest.approx(1.0)
    assert ((v["Giorni in salita"].dropna() >= 0) & (v["Giorni in salita"].dropna() <= 1)).all()
