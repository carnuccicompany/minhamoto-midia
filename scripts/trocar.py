"""Troca dos posts do perfil antigo @minhamoto.app pelas versões refeitas (Léo, 14/12/2026).

Publica 1 post por execução (só Instagram), seguindo fila/troca/plano.json na ordem,
no máximo POR_DIA por dia, das 8h às 22h de Brasília. Quem arquiva o post antigo é o
Claude, pelo Chrome do Léo (a API não arquiva); ele lê fila/troca/estado.json pra saber
quais antigos já têm substituto publicado e grava em "arquivados".

Segredos: META_TOKEN, IG_USER_ID (os mesmos do publicar.py). SIMULAR=1 só mostra. FORCAR=1 ignora horário.
"""
import json, os, sys, time
from datetime import datetime, timezone, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publicar as P  # reaproveita chamar(), token_da_pagina(), RAW, IG

RAIZ = P.RAIZ
PLANO = os.path.join(RAIZ, "fila/troca/plano.json")
ESTADO = os.path.join(RAIZ, "fila/troca/estado.json")
HORA_INI, HORA_FIM = 8, 22  # Brasília, inclusive


def publicar_ig(post):
    cards = post["cards"]
    if len(cards) == 1:
        cont = P.chamar("POST", f"{P.IG}/media", {"image_url": P.RAW + cards[0], "caption": post["legenda"]})["id"]
    else:
        filhos = [P.chamar("POST", f"{P.IG}/media", {"image_url": P.RAW + c, "is_carousel_item": "true"})["id"]
                  for c in cards]
        cont = P.chamar("POST", f"{P.IG}/media", {"media_type": "CAROUSEL", "children": ",".join(filhos),
                                                  "caption": post["legenda"]})["id"]
    for _ in range(30):
        st = P.chamar("GET", cont, {"fields": "status_code"}).get("status_code")
        if st == "FINISHED":
            break
        if st == "ERROR":
            raise RuntimeError("Instagram recusou a mídia (status ERROR)")
        time.sleep(10)
    for espera in (15, 30, 60, None):
        try:
            return P.chamar("POST", f"{P.IG}/media_publish", {"creation_id": cont})["id"]
        except RuntimeError as e:
            if espera is None or not ("9007" in str(e) or "2207027" in str(e)):
                raise
            time.sleep(espera)


def main():
    lote = int(os.environ.get("LOTE", "1") or 1)
    espaco = int(os.environ.get("ESPACO_MIN", "35") or 35)
    for i in range(lote):
        if i:
            time.sleep(espaco * 60)
        if not uma():
            break


def uma():
    plano = json.load(open(PLANO, encoding="utf-8"))
    estado = json.load(open(ESTADO, encoding="utf-8"))
    pub = estado.setdefault("publicados", {})
    agora = datetime.now(timezone.utc) - timedelta(hours=3)
    hoje = agora.strftime("%Y-%m-%d")
    feitos_hoje = sum(1 for v in pub.values() if v.get("dia") == hoje)
    if estado.get("pausado"):
        print("Troca pausada em fila/troca/estado.json.")
        return False
    if not P.FORCAR:
        if not (HORA_INI <= agora.hour <= HORA_FIM):
            print(f"Fora da janela ({agora:%H:%M} Brasília).")
            return False
        if feitos_hoje >= plano.get("por_dia", 15):
            print(f"Limite do dia atingido ({feitos_hoje}).")
            return False
        ultimo = max((v["em"] for v in pub.values()), default="")
        if ultimo and datetime.now(timezone.utc) - datetime.fromisoformat(ultimo) < timedelta(minutes=30):
            print("Último post há menos de 30 min.")
            return True
    pend = [p for p in plano["posts"] if str(p["seq"]) not in pub]
    if not pend:
        print("Troca concluída: todos publicados.")
        return False
    post = pend[0]
    print(f"Próximo: #{post['seq']} {post['novo']} ({len(post['cards'])} imagens) "
          f"substitui {post['antigo']['link'] if post['antigo'] else 'nada (inédito)'} · hoje: {feitos_hoje}")
    if P.SIMULAR:
        for c in post["cards"]:
            if not os.path.exists(os.path.join(RAIZ, c)):
                sys.exit(f"Arquivo faltando: {c}")
        print("SIMULAR=1: nada publicado.")
        return False
    if not (P.TOKEN and P.IG):
        sys.exit("Segredos META_TOKEN / IG_USER_ID não configurados.")
    P.token_da_pagina()
    novo_id = publicar_ig(post)
    pub[str(post["seq"])] = {"novo": post["novo"], "ig": novo_id, "em": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                             "dia": hoje, "antigo": post["antigo"]["id"] if post["antigo"] else None}
    json.dump(estado, open(ESTADO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"OK: {novo_id}", flush=True)
    salvar_git()
    return True


def salvar_git():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return
    import subprocess as sp
    sp.run("git add fila/troca/estado.json && (git diff --cached --quiet || (git commit -qm 'Troca: publicado 1' && git pull --rebase -q && git push -q))",
           shell=True, cwd=RAIZ)


if __name__ == "__main__":
    main()
