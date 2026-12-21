"""Banco de frases das avaliações: só de acréscimo. Nunca apaga, nunca encurta."""
import json, os, datetime
BANCO = "dados/avaliacoes/banco-frases.json"
REGRA = "só de acréscimo: nunca apagar registro, nunca trocar texto por versão mais curta terminada em reticências"

def alias(loja, i):
    if loja == "google_play": return i[:8]
    p = i.split("-")
    return f"{p[3]}-{p[4][:4]}" if len(p) >= 5 else i

def _utc(d):
    try:
        return datetime.datetime.fromisoformat(d.replace("Z", "+00:00")).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        return None

def _cortado(novo, antigo):
    n = novo.rstrip(".…").rstrip()
    return bool(antigo) and len(novo) < len(antigo) and novo.endswith(("...", "…")) and antigo.startswith(n)

def _novo(loja, i, agora):
    return {"loja": loja, "id": i, "id_antigo": [alias(loja, i)], "primeira_vista_em": agora,
            "notas_anteriores": [], "textos_anteriores": []}

def semear(respostas, agora, banco=None):
    """Semente única: avaliações que já têm resposta em respostas.json e que a coleta não traz.
    texto vem do campo 'avaliacao' (texto_origem marca isso); nota de lá é a da hora da resposta."""
    b = banco if banco is not None else carregar()
    for r in respostas:
        k = f'{r["loja"]}:{r["id"]}'
        if k in b["itens"]: continue
        x = _novo(r["loja"], r["id"], agora)
        txt = (r.get("avaliacao") or "").strip()
        x.update({"texto": txt or None, "texto_origem": "respostas.json:avaliacao",
                  "nota": None, "nota_na_resposta": r.get("nota"), "data": None, "data_utc": None,
                  "semente": True, "ultima_vista_em": None})
        b["itens"][k] = x
    return b

def acumular(coleta, respostas, agora, banco=None):
    b = banco if banco is not None else carregar()
    nota_resp = {r["id"]: r.get("nota") for r in respostas}
    for a in coleta:
        k = f'{a["loja"]}:{a["id"]}'; txt = (a.get("texto") or "").strip(); r = b["itens"].get(k)
        if r is None:
            r = b["itens"][k] = _novo(a["loja"], a["id"], agora)
        corte = _cortado(txt, r.get("texto"))
        if r.get("nota") is not None and a["nota"] != r["nota"]:
            r["notas_anteriores"].append({"nota": r["nota"], "ate": agora})
        if txt and r.get("texto") and txt != r["texto"] and not corte:
            r["textos_anteriores"].append({"texto": r["texto"], "origem": r.get("texto_origem", "api"), "ate": agora})
        if txt and not corte:
            r["texto"] = txt; r["texto_origem"] = "api"
        r.pop("semente", None)
        r.update({"nota": a["nota"], "data": a.get("data"), "data_utc": _utc(a.get("data") or ""),
                  "versao_app": a.get("versao_app") or r.get("versao_app"), "titulo": a.get("titulo") or r.get("titulo"),
                  "pais": a.get("pais") or r.get("pais"), "respondida": a.get("respondida"), "ultima_vista_em": agora})
        if a["id"] in nota_resp and r.get("nota_na_resposta") is None:
            r["nota_na_resposta"] = nota_resp[a["id"]]
    return b

def carregar():
    if os.path.exists(BANCO): return json.load(open(BANCO))
    return {"_regra": REGRA, "itens": {}}

def gravar(b):
    json.dump(b, open(BANCO, "w"), ensure_ascii=False, indent=1)
