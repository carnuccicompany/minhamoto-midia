"""Prévia curta: as primeiras falas do piloto com a atuação do teste_v1."""
import teste_v1 as t
AUDIO = t.AUDIO; TEMPOS = t.TEMPOS.replace("teste-v1-tempos", "previa-tempos")
LEGENDA = t.LEGENDA[:4]; EP = dict(t.EP, dur=9.0)
