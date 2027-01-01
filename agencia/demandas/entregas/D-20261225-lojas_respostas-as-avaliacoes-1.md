# D-20261225-lojas_respostas-as-avaliacoes-1 · Marcação e "dias parada" na coleta de avaliações (Turing, 01/01/2027)

**Proposta em diff, não aplicada.** Nada foi mexido em `scripts/avaliacoes.py`, nada sobe ao ar e a publicação de respostas (`responder()`) fica intocada. O código abaixo só lê a lista que a coleta já gerou (`ultimas.json`) e imprime. Testado fora do repositório, sobre o `ultimas.json` de 31/12 16:16Z.

## 1. Diff proposto (arquivo novo + 2 linhas no `__main__`)
Arquivo novo `scripts/avaliacoes_marcas.py`:
```python
"""Marcação das avaliações (proposta D-20261225-lojas_respostas-as-avaliacoes-1).
Só lê a lista de avaliações já coletada; não publica nada."""
import re, datetime

PALAVRAS = re.compile(r"\b(cobr\w*|assin\w*|teste\w*|dias?|trial)\b", re.I)
JANELA_PLAY_DIAS = 7  # premissa (NUCLEO, Regra 6); conferir na doc oficial da Play

def _t(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))

def marcar(avaliacoes, coletado_em):
    """Devolve as avaliações 1-3★ sem resposta com 'marcas', 'dias_parada' e 'sai_da_janela_play'."""
    c = _t(coletado_em); out = []
    for a in avaliacoes:
        if a.get("respondida") or (a.get("nota") or 5) > 3: continue
        txt = f'{a.get("titulo") or ""} {a.get("texto") or ""}'
        d = _t(a["data"])
        lim = (d + datetime.timedelta(days=JANELA_PLAY_DIAS)) if a["loja"] == "google_play" else None
        out.append({"loja": a["loja"], "nota": a["nota"], "id_fim": a["id"][-8:],
                    "marcas": sorted({m.lower() for m in PALAVRAS.findall(txt)}),
                    "dias_parada": int((c - d).total_seconds() // 86400),
                    "sai_da_janela_play": lim.astimezone(datetime.timezone(datetime.timedelta(hours=-3))).strftime("%d/%m %H:%M (Brasília)") if lim else None})
    return out

def imprimir(linhas):
    for l in linhas:
        print(f'{l["loja"]} · {l["nota"]}★ · …{l["id_fim"]} · parada há {l["dias_parada"]} dias · '
              f'{"sai da janela do Play em " + l["sai_da_janela_play"] if l["sai_da_janela_play"] else "App Store: sem janela"} · marcas: {",".join(l["marcas"]) or "nenhuma"}')
    if not linhas: print("nenhuma avaliação 1-3★ sem resposta")
```
Em `scripts/avaliacoes.py`, dentro do `__main__`, logo depois do `print(json.dumps(res["status"]...))` (leitura apenas; `responder()` não muda):
```diff
+    try:  # marcação é acréscimo: se falhar, a coleta do dia já está gravada
+        import avaliacoes_marcas as am; am.imprimir(am.marcar(res["avaliacoes"], res["coletado_em"]))
+    except Exception as e: print("ERRO marcação (coleta do dia preservada):", e)
```
Regras: só 1–3★ sem resposta; `dias_parada` = coleta − data da avaliação em dias inteiros (mesma conta da entrega D-20261224-lojas-2); `sai_da_janela_play` = data + 7 dias, em Brasília, só pro Play; App Store imprime "sem janela". A janela de 7 dias é **premissa** do NUCLEO (Regra 6), **não conferida na doc oficial da Google** (a doc da Play estava bloqueada pelo proxy nas sessões anteriores e não tentei de novo); conferir antes de confiar na data.

## 2. Coleta de teste (sobre `dados/avaliacoes/ultimas.json`, coletado em 2026-12-31T16:16:47Z; não foi coleta nova nas lojas, sem segredos aqui)
```
google_play · 1★ · …d9b07cd5 · parada há 4 dias · sai da janela do Play em 02/01 17:29 (Brasília) · marcas: nenhuma
app_store · 3★ · …00000000 · parada há 22 dias · App Store: sem janela · marcas: nenhuma
```
Conferi à mão: Play 26/12 20:29Z → 31/12 16:16Z = 4,8 dias (4 inteiros); limite 02/01 20:29Z = 17:29 Brasília. Bate com a linha de 28/12 da entrega D-20261224-lojas-2.
Teste da palavra-chave (texto **inventado só pra provar o filtro**, não é avaliação real): "Me cobraram depois de 3 dias de teste, assinatura cara" → `marcas: assinatura,cobraram,dias,teste`.

## 3. Limites ditos claros
- `ultimas.json` só tem 7 avaliações; a coleta de hoje só existe quando a rotina rodar. Nenhuma das 2 reais tem palavra de cobrança/assinatura/teste, então "nenhuma" é o resultado verdadeiro.
- A palavra "dia(s)" dá falso positivo ("todo dia" marca). Quem responde lê o texto; a marca só prioriza.
- `id_fim` da App Store termina em zeros (id longo); usar os 12 últimos caracteres se o Ted preferir.
- Quem aplica o diff: eu, com OK do Shelby (sem mexer na rotina agendada antes disso).
