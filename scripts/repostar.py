"""Reposta no perfil novo (@minhamoto_app) os posts do perfil antigo (@minhamoto.app), do mais antigo pro mais novo.

Pedido do Léo em 08/12/2026: hoje 9 posts (um a cada 45 min a partir das 17h45), e a partir de 09/12
4 por dia (12h, 15h, 18h e 21h de Brasília) até acabar. Posts marcados com "pular": true na lista não sobem.

Uso:
  python scripts/repostar.py listar     -> lê o perfil antigo e grava fila/repost/lista.json (mantém marcações e o que já subiu)
  python scripts/repostar.py publicar   -> publica o próximo se for horário (FORCAR=1 publica já; SIMULAR=1 só mostra)
  python scripts/repostar.py conferir   -> mostra se o token enxerga o perfil novo

Segredos (os mesmos do publicar.py): META_TOKEN (token de usuário do sistema ou de página com
instagram_basic + instagram_content_publish). O id do perfil novo é achado sozinho pelas Páginas do token
(conta do Instagram ligada a uma Página com o @ do perfil novo); NEW_IG_USER_ID força um id, se precisar.
Nada de token é gravado ou impresso.
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.environ.get("GRAPH_VERSION", "v27.0")
API = f"https://graph.facebook.com/{V}/"
TOKEN = os.environ.get("META_TOKEN", "")
ANTIGO = os.environ.get("OLD_IG_USER_ID") or "17841478100957290"  # @minhamoto.app
NOVO_USER = os.environ.get("NEW_IG_USERNAME") or "minhamoto_app"
NOVO = os.environ.get("NEW_IG_USER_ID", "")
SIMULAR = os.environ.get("SIMULAR") == "1"
FORCAR = os.environ.get("FORCAR") == "1"
PASTA = os.path.join(RAIZ, "fila", "repost")
LISTA = os.path.join(PASTA, "lista.json")
ESTADO = os.path.join(PASTA, "estado.json")
BRT = timezone(timedelta(hours=-3))

# Agenda: 08/12 um a cada 45 min das 17h45 até 23h45 (9 posts); depois 12h, 15h, 18h, 21h.
DIA1 = datetime(2026, 12, 8, tzinfo=BRT).date()
SLOTS_DIA1 = [(17, 45), (18, 30), (19, 15), (20, 0), (20, 45), (21, 30), (22, 15), (23, 0), (23, 45)]
SLOTS = [(12, 0), (15, 0), (18, 0), (21, 0)]
JANELA_MIN = 40  # o GitHub atrasa; ainda publica até 40 min depois do horário


def chamar(metodo, caminho, dados=None, url=None):
    dados = dict(dados or {})
    dados["access_token"] = TOKEN
    corpo = urllib.parse.urlencode(dados).encode()
    alvo = url or (API + caminho)
    req = urllib.request.Request(alvo + ("&" if "?" in alvo else "?") + corpo.decode()) if metodo == "GET" \
        else urllib.request.Request(alvo, data=corpo, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        erro = e.read().decode(errors="replace")
        if TOKEN:
            erro = erro.replace(TOKEN, "***")
        raise RuntimeError(f"{metodo} {caminho} -> {e.code}: {erro[:500]}") from None


def ler(caminho, padrao):
    try:
        return json.load(open(caminho, encoding="utf-8"))
    except FileNotFoundError:
        return padrao


def gravar(caminho, dados):
    os.makedirs(PASTA, exist_ok=True)
    json.dump(dados, open(caminho, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def achar_perfil_novo():
    global NOVO
    if NOVO:
        return NOVO
    paginas = chamar("GET", "me/accounts", {"fields": "id,name,instagram_business_account{id,username}", "limit": 100})
    for p in paginas.get("data", []):
        ig = p.get("instagram_business_account") or {}
        if ig.get("username", "").lower() == NOVO_USER.lower():
            NOVO = ig["id"]
            return NOVO
    return ""


def listar():
    antigos = ler(LISTA, [])
    marc = {p["id"]: p for p in antigos}
    itens, url = [], None
    campos = "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count"
    r = chamar("GET", f"{ANTIGO}/media", {"fields": campos, "limit": 50})
    while True:
        itens += r.get("data", [])
        nxt = (r.get("paging") or {}).get("next")
        if not nxt:
            break
        u = urllib.parse.urlsplit(nxt)
        q = [(k, v) for k, v in urllib.parse.parse_qsl(u.query) if k != "access_token"]
        r = chamar("GET", "", url=urllib.parse.urlunsplit((u.scheme, u.netloc, u.path, urllib.parse.urlencode(q), "")))
    itens.sort(key=lambda m: m["timestamp"])
    for m in itens:  # métricas de cada post (alcance, salvamentos, compartilhamentos) pra escolher o que vira Reels
        try:
            ins = chamar("GET", f"{m['id']}/insights", {"metric": "reach,saved,shares,total_interactions"})
            for d in ins.get("data", []):
                m["_" + d["name"]] = (d.get("values") or [{}])[0].get("value", d.get("total_value", {}).get("value"))
        except Exception as e:
            m["_erro_metricas"] = str(e)[:120]
    lista = []
    for n, m in enumerate(itens, 1):
        velho = marc.get(m["id"], {})
        lista.append({
            "ordem": n, "id": m["id"], "data": m["timestamp"][:10], "tipo": m.get("media_product_type") or m["media_type"],
            "formato": m["media_type"], "link": m.get("permalink"), "curtidas": m.get("like_count"),
            "comentarios": m.get("comments_count"), "alcance": m.get("_reach"), "salvamentos": m.get("_saved"),
            "compartilhamentos": m.get("_shares"), "interacoes": m.get("_total_interactions"), "legenda": m.get("caption", ""),
            "pular": velho.get("pular", False), "obs": velho.get("obs", ""),
        })
    gravar(LISTA, lista)
    print(f"Lista do perfil antigo: {len(lista)} posts (mais antigo {lista[0]['data'] if lista else '-'}).")


def slot_atual(agora):
    hoje = agora.date()
    grade = SLOTS_DIA1 if hoje == DIA1 else (SLOTS if hoje > DIA1 else [])
    for h, mi in grade:
        ini = agora.replace(hour=h, minute=mi, second=0, microsecond=0)
        if ini <= agora < ini + timedelta(minutes=JANELA_MIN):
            return ini.strftime("%Y-%m-%d %H:%M")
    return None


def esperar(container):
    for _ in range(40):
        st = chamar("GET", container, {"fields": "status_code"}).get("status_code")
        if st == "FINISHED":
            return
        if st == "ERROR":
            raise RuntimeError("Instagram recusou a mídia (status ERROR)")
        time.sleep(10)
    raise RuntimeError("mídia não ficou pronta a tempo")


def item_container(ig, m, carrossel):
    dados = {"is_carousel_item": "true"} if carrossel else {}
    if m["media_type"] == "VIDEO":
        dados.update({"media_type": "VIDEO" if carrossel else "REELS", "video_url": m["media_url"]})
    else:
        dados["image_url"] = m["media_url"]
    return chamar("POST", f"{ig}/media", dados)["id"]


def republicar(ig, post):
    m = chamar("GET", post["id"], {"fields": "media_type,media_url,caption,children{media_type,media_url}"})
    legenda = m.get("caption", post.get("legenda", ""))
    if m["media_type"] == "CAROUSEL_ALBUM":
        filhos = [item_container(ig, c, True) for c in m["children"]["data"]]
        for f in filhos:
            esperar(f)
        cont = chamar("POST", f"{ig}/media", {"media_type": "CAROUSEL", "children": ",".join(filhos), "caption": legenda})["id"]
    elif m["media_type"] == "VIDEO":
        cont = chamar("POST", f"{ig}/media", {"media_type": "REELS", "video_url": m["media_url"], "caption": legenda,
                                               "share_to_feed": "true"})["id"]
    else:
        cont = chamar("POST", f"{ig}/media", {"image_url": m["media_url"], "caption": legenda})["id"]
    esperar(cont)
    return chamar("POST", f"{ig}/media_publish", {"creation_id": cont})["id"]


def publicar():
    if not os.path.exists(LISTA):
        listar()
    lista = ler(LISTA, [])
    estado = ler(ESTADO, {"publicados": {}, "horarios_feitos": [], "pausado": False})
    agora = datetime.now(BRT)
    slot = slot_atual(agora)
    if not FORCAR:
        if not slot:
            print("Fora de um horário de repostagem.")
            return
        if slot in estado["horarios_feitos"]:
            print(f"Horário {slot} já feito.")
            return
    if estado.get("pausado"):
        print("Repostagem pausada em fila/repost/estado.json.")
        return
    prox = next((p for p in lista if not p.get("pular") and p["id"] not in estado["publicados"]), None)
    if not prox:
        print("Acabou: todos os posts do perfil antigo já foram repostados.")
        return
    print(f"Próximo: #{prox['ordem']} de {len(lista)} · {prox['data']} · {prox['formato']} · {prox['link']}")
    if SIMULAR:
        print("SIMULAR=1: nada publicado.")
        return
    ig = achar_perfil_novo()
    if not ig:
        print(f"ERRO: o token não enxerga o @{NOVO_USER}. Ele precisa ser conta profissional ligada a uma Página "
              "da BM do token (ou defina NEW_IG_USER_ID).", file=sys.stderr)
        sys.exit(1)
    novo_id = republicar(ig, prox)
    estado["publicados"][prox["id"]] = {"novo_id": novo_id, "ordem": prox["ordem"],
                                        "em": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if slot:
        estado["horarios_feitos"] = (estado["horarios_feitos"] + [slot])[-80:]
    gravar(ESTADO, estado)
    print(f"OK: #{prox['ordem']} repostado no @{NOVO_USER} ({novo_id}).")


def conferir():
    ig = achar_perfil_novo()
    print(f"@{NOVO_USER}: {'encontrado (id ' + ig + ')' if ig else 'NÃO encontrado pelo token'}")
    r = chamar("GET", ANTIGO, {"fields": "username,media_count"})
    print(f"Perfil antigo: @{r.get('username')} · {r.get('media_count')} posts")


def baixar():
    """Baixa mídia e legenda de cada post (pro Claude publicar pelo Chrome do Léo). ATE=N limita aos N primeiros."""
    lista = ler(LISTA, [])
    ate = int(os.environ.get("ATE") or 0) or len(lista)
    base = os.path.join(PASTA, "midia")
    feitos = 0
    for post in lista[:ate]:
        if post.get("pular"):
            continue
        pasta = os.path.join(base, f"{post['ordem']:03d}")
        if os.path.exists(os.path.join(pasta, "ok")):
            continue
        os.makedirs(pasta, exist_ok=True)
        m = chamar("GET", post["id"], {"fields": "media_type,media_url,thumbnail_url,caption,children{media_type,media_url}"})
        itens = m["children"]["data"] if m.get("media_type") == "CAROUSEL_ALBUM" else [m]
        for i, it in enumerate(itens, 1):
            ext = "mp4" if it.get("media_type") == "VIDEO" else "jpg"
            urllib.request.urlretrieve(it["media_url"], os.path.join(pasta, f"{i:02d}.{ext}"))
        open(os.path.join(pasta, "legenda.txt"), "w", encoding="utf-8").write(m.get("caption") or post.get("legenda") or "")
        open(os.path.join(pasta, "ok"), "w").write(m.get("media_type", ""))
        feitos += 1
    print(f"baixados {feitos} posts")


if __name__ == "__main__":
    {"listar": listar, "publicar": publicar, "conferir": conferir, "baixar": baixar}[sys.argv[1] if len(sys.argv) > 1 else "publicar"]()
