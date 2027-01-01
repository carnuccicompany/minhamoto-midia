#!/usr/bin/env python3
"""Roteiros APROVADOS pelo Léo (BRIEFING ESTILOS-MM-Leo, 08/12) + narração com tempo de cada palavra.

- ROTEIROS[n] = {"nome", "G1", "G2", "corpo": [falas], "cta": fala}. As falas não mudam de sentido.
- tempos(n, g): se já existe a narração do ElevenLabs (pecas/ESTILOS-MM-Leo/voz/R1-<n>-<g>.json), usa o tempo real de cada
  palavra; senão devolve uma ESTIMATIVA (pra montar e revisar o vídeo antes da voz chegar).
- gerar(n, g): chama o ElevenLabs (text-to-speech com timestamps). A chave vem SÓ da variável de ambiente
  ELEVENLABS_API_KEY (ou da variável de usuário do Windows); nunca fica em arquivo, commit ou chat.
"""
import os, json, re, base64, sys, subprocess, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
PECAS = os.path.normpath(os.path.join(AQUI, "..", "..", "pecas", "ESTILOS-MM-Leo"))
VOZ = os.path.join(PECAS, "voz")

ROTEIROS = {
    1: dict(nome="Antes x depois", estilo="desenho 2D cartoon, tela dividida",
            G1="Quando foi a última vez que você trocou o fluido de freio da sua moto? Responde rápido.",
            G2="Seu mecânico vai perguntar quando você trocou a vela. Você vai saber responder?",
            corpo=["Se você travou pra responder… sua moto tá rodando na sorte.",
                   "E a sorte acaba: freio borrachudo na hora de parar, corrente estourada, moto parada no meio da semana.",
                   "Agora olha o outro lado.",
                   "No MinhaMoto, você sabe o que trocar na sua moto e quando, antes de dar problema.",
                   "E cada serviço feito fica salvo, com data, km e valor.",
                   "Na hora de vender, você prova tudo: vende mais rápido, e ela vale mais."],
            cta="Baixe agora o MinhaMoto."),
    2: dict(nome="Acendeu no painel", estilo="3D low-poly",
            G1="Você tá voltando do trampo e acende a luz da injeção no painel. Você sabe o que fazer?",
            G2="Essa luz acendeu. Você tem 3 segundos: para ou segue?",
            corpo=["Parar no meio da avenida? Seguir e torcer? Ligar pro cunhado?",
                   "Errar essa decisão pode transformar uma luz acesa em conserta-motor.",
                   "Com o MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora.",
                   "E mais: ele te mostra a hora de cada troca, lubrificação e revisão, pra você evitar que isso aconteça.",
                   "Sem achismo. Sem pânico. Explicado do jeito que você entende."],
            cta="Baixe agora e fique por dentro de tudo sobre a sua moto."),
    5: dict(nome="Quiz 01", estilo="programa de auditório (série de Reels, 5 perguntas por nível)",
            G1="Quiz do MinhaMoto! Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta.",
            G2="Quiz do MinhaMoto! Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta.",
            corpo=["Primeira, só pra aquecer. Dar grau na rua é infração de que tipo? A: leve. B: média. C: gravíssima.",
                   "3… 2… 1…",
                   "Gravíssima! Multa e suspensão da carteira.",
                   "Segunda, ainda tá fácil. Na blitz, vale mostrar o documento da moto no celular? A: só impresso. B: vale, o CRLV digital. C: só a nota fiscal.",
                   "3… 2… 1…",
                   "É a B! O CRLV digital vale igual ao impresso.",
                   "Terceira, agora começou a apertar. Na freada, qual freio segura mais a moto? A: o dianteiro. B: o traseiro. C: os dois igual.",
                   "3… 2… 1…",
                   "O dianteiro! Na freada, o peso da moto vai pra frente.",
                   "Quarta, aqui muita gente cai. No pneu, o que a sigla TWI mostra? A: a pressão máxima. B: o ano de fabricação. C: o limite de desgaste.",
                   "3… 2… 1…",
                   "Limite de desgaste! Chegou nessa marca, troca o pneu.",
                   "Quinta, só pra quem manja muito. Embreagem banhada a óleo pede óleo de qual norma? A: JASO MB. B: JASO MA. C: JASO FC.",
                   "3… 2… 1…",
                   "JASO MA! Com a MB, a embreagem pode patinar.",
                   "Agora conta pra gente: qual é o seu nível? Até uma: garupa profissional. Duas: piloto de domingo. Três: motoqueiro raiz. Quatro: mecânico de calçada. Acertou as cinco? Lenda do corredor!",
                   "Comenta aí o seu nível, e marca aquele amigo que ia zerar. Segue o MinhaMoto pra não perder o próximo."],
            cta="E baixa agora o MinhaMoto, na App Store ou na Play Store!"),
    6: dict(nome="Quanto custa cada km", estilo="desenho à mão em caderno",
            G1="Motoboy: você sabe quanto paga pra rodar 1 km?",
            G2="Você pode estar trabalhando de graça e nem sabe.",
            corpo=["Se você não sabe quanto custa cada km, você não sabe quanto sobra no fim do dia.",
                   "No app MinhaMoto, você lança o abastecimento e ele mostra na hora quanto custa cada km rodado.",
                   "E compara os postos: qual rende mais e sai mais barato. Abastecer certo é dinheiro no seu bolso."],
            cta="Baixe agora o MinhaMoto e descubra quanto sua moto custa por km."),
    7: dict(nome="Leve isso pra oficina", estilo="orçamento de oficina em papel térmico + tipografia cinética",
            G1="Nunca mais chegue na oficina sem saber exatamente o que precisa fazer.",
            G2="Nunca mais chegue na oficina sem saber exatamente o que precisa fazer.",
            corpo=["Você vai pra trocar o óleo… e sai com mais três itens na nota, sem saber se precisava.",
                   "E o que precisava mesmo às vezes fica pra trás.",
                   "No app MinhaMoto, você cadastra a sua moto: o seu modelo, o seu ano.",
                   "Ele mostra a saúde da sua moto e, pela quilometragem dela, quais componentes precisam de troca, lubrificação ou revisão, e quando fazer cada um.",
                   "Tem as peças certas da sua moto: qual óleo, qual vela, qual fluido.",
                   "E guarda o histórico de tudo que foi feito.",
                   "Na oficina, você já chega sabendo o que trocar: não gasta à toa e evita prejuízo, trocando sempre na hora certa."],
            cta="Baixe agora o MinhaMoto e leve a lista na próxima revisão."),
    8: dict(nome="Carteirinha", estilo="produto premium em estúdio, sem voz",
            G1="Sua moto tem RG?", G2="Isso é a sua moto.",
            corpo=["Apelido. Placa. Km. Situação.", "Tudo que ela já fez. Tudo que ela vai precisar.", "Moto bem cuidada vale mais."],
            cta="Baixe agora o MinhaMoto."),
    9: dict(nome="Desafio do ronco 01", estilo="garagem escura, série de Reels (adivinhe a moto pelo ronco)",
            G1="Passa uma moto na rua e você já vira o pescoço, né? Então prova que conhece. Cinco roncos. Aumenta o volume!",
            G2="Passa uma moto na rua e você já vira o pescoço, né? Então prova que conhece. Cinco roncos. Aumenta o volume!",
            corpo=["Primeiro, só pra aquecer. Escuta esse.", "Harley Sportster! Essa até a sua vó acertava.",
                   "Segundo. Fecha o olho e sente.", "Ténéré 250! Deu até saudade de uma estrada de terra.",
                   "Agora o bicho pega. Terceiro.", "Hornet 600! Arrepiou aí também?",
                   "Quarto. Respeita esse aqui.", "Hayabusa! A lenda, meu parceiro.",
                   "Último. Se você acertar esse, eu tiro o capacete pra você.", "CB 400 VTEC! Acertou? Então você é viciado em moto, igual a gente.",
                   "E a sua moto, você conhece pelo ronco? Quando ele muda, ela tá pedindo cuidado. Vela, óleo, filtro: no MinhaMoto você vê a hora de cada um.",
                   "Comenta aí quantas você acertou, e marca aquele amigo que jura que conhece tudo pelo ronco. Segue o MinhaMoto e fala aí: qual é o ronco que você mais gosta?"],
            cta="E baixa agora o MinhaMoto, na App Store ou na Play Store!"),
    10: dict(nome="Só Motoqueiro Raiz Sabe 01", estilo="rua à noite, série de Reels (cultura de motoqueiro), Edição Quebrada",
            G1="Só motoqueiro raiz sabe! Edição Quebrada. Cinco perguntas. Errou? Volta pra garupa.",
            G2="Só motoqueiro raiz sabe! Edição Quebrada. Cinco perguntas. Errou? Volta pra garupa.",
            corpo=["Primeira. Você abriu espaço no corredor e o motoboy esticou a perna. O que ele falou?",
                   "Valeu, parceiro! Sem buzina, sem briga. Educação de capacete.",
                   "Segunda. O parceiro comprou um terreno com a moto. O que rolou?",
                   "Caiu da moto! Terreno à vista, sem escritura e sem desconto.",
                   "Terceira. A lendária Sete Galo é qual moto?",
                   "CBX sete e cinquenta! Essa cantava antes do despertador.",
                   "Quarta. Motoboy chamou pro bololô. O que vai rolar?",
                   "Protesto com buzinaço! Mexeu com um, acordou o bairro inteiro.",
                   "Agora, só os de verdade. Qual moto ganhou o apelido de Viúva Negra?",
                   "RD 350! Acertou? Então sua primeira carteira era de papel.",
                   "Até uma: garupa. Duas ou três: motoqueiro de domingo. Quatro: raiz. Acertou as cinco? Você nasceu de capacete!",
                   "E na sua quebrada, como chama isso? Comenta seu nível, e marca o parceiro que se acha raiz e vai errar tudo.",
                   "Segue o MinhaMoto, que toda semana tem Raiz!"],
            cta="E baixa agora o MinhaMoto, na App Store ou na Play Store!"),
}
# Variações das famílias F2 e F4 (pedido do Léo de 01/01/2027: 4 do F2, que mais teve cliques, e 2 do F4).
# Mesmo visual aprovado; texto novo. As palavras-âncora das cenas ficam na ordem que o motor espera (ver VARS em estilo_2/7).
_F2 = lambda nome, g, c1, c2, c3, c4, c5, cta: dict(nome=nome, estilo="3D low-poly (família F2)", G1=g, corpo=[c1, c2, c3, c4, c5], cta=cta)
ROTEIROS.update({
    "F2-2": _F2("Pode custar um motor",
                "Ignorar a luz que acende no painel pode sair bem caro. Você sabe o que ela quer dizer?",
                "Parar na hora? Seguir até em casa? Ligar pro mecânico?",
                "Na dúvida, muita gente segue rodando. E uma luz acesa pode virar um conserta-motor.",
                "Com o MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora.",
                "E ele mostra a hora de cada troca, lubrificação e revisão, pra você evitar chegar nesse ponto.",
                "Tudo explicado sem enrolação, antes de sair caro.",
                "Baixe agora o MinhaMoto e não deixe uma luz virar prejuízo."),
    "F2-3": _F2("Primeira reação",
                "Tá no corredor, tranquilo, e do nada acende essa luz no painel. Qual seria a sua reação?",
                "Encostar na hora? Acelerar e rezar? Mandar áudio pro grupo?",
                "Qualquer chute aqui pode transformar uma luz acesa em conserta-motor.",
                "Com o MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora.",
                "E ele mostra a hora de cada troca, lubrificação e revisão, pra você evitar o susto.",
                "Explicado de um jeito simples, pra quem não é mecânico.",
                "Baixe agora o MinhaMoto e saiba o que fazer na próxima vez que ela acender."),
    "F2-4": _F2("No meio da entrega",
                "Motoboy: no meio da entrega, acende a luz da injeção. E agora, parceiro?",
                "Parar e perder a corrida? Seguir e arriscar a moto? Ligar pro mecânico?",
                "Moto parada é dia sem ganhar. E errar aqui pode virar um conserta-motor.",
                "No MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora.",
                "E ele mostra a hora de cada troca, lubrificação e revisão, pra você evitar esse prejuízo.",
                "Explicado rapidinho, pra você não perder o dia.",
                "Baixe agora o MinhaMoto e não fique a pé."),
    "F2-5": _F2("Diagnóstico do cunhado",
                "Tá no trânsito e acende a luz no painel. O cunhado jura que não é nada, o vizinho jura que é o motor.",
                "Parar? Seguir? Ligar pra mais alguém?",
                "Confiar em chute pode transformar uma luz acesa em conserta-motor.",
                "Com o MinhaMoto, você abre o app e em segundos sabe o que a luz significa e o que fazer agora.",
                "E o app ainda mostra a hora de cada troca, lubrificação e revisão, pra você evitar que isso aconteça.",
                "Sem cunhado, sem achismo. Explicado do jeito que você entende.",
                "Baixe agora o MinhaMoto e pare de depender de palpite."),
    "F4-2": dict(nome="Gastou sem precisar", estilo="orçamento de oficina (família F4)",
                 G1="Quanto você já gastou na oficina sem ter certeza do que precisava?",
                 corpo=["Você foi só trocar o óleo… e voltou com mais três itens na nota, sem saber se precisava.",
                        "E o que precisava mesmo, às vezes, ficou pra trás.",
                        "No app MinhaMoto, você cadastra a sua moto: o seu modelo, o seu ano.",
                        "Ele mostra a saúde dela e, pela quilometragem, quais componentes pedem troca, lubrificação ou revisão, e quando fazer cada um.",
                        "Tem as peças certas da sua moto: qual óleo, qual vela, qual fluido.",
                        "E guarda o histórico de tudo que você já fez.",
                        "Aí você chega na oficina sabendo exatamente o que trocar: não gasta à toa e evita prejuízo, trocando sempre na hora certa."],
                 cta="Baixe agora o MinhaMoto e nunca mais troque peça no chute."),
    "F4-3": dict(nome="O que tá vencido", estilo="orçamento de oficina (família F4)",
                 G1="Óleo, vela, fluido, corrente: você sabe o que tá vencido na sua moto?",
                 corpo=["Era pra trocar só o óleo… e você saiu com mais três itens na nota, sem saber se precisava.",
                        "E o que precisava mesmo, muitas vezes, fica pra trás.",
                        "No app MinhaMoto, você cadastra a sua moto: o seu modelo, o seu ano.",
                        "Ele mostra a saúde da sua moto e, pela quilometragem dela, quais componentes precisam de troca, lubrificação ou revisão, e quando fazer cada um.",
                        "Tem as peças certas da sua moto: qual óleo, qual vela, qual fluido.",
                        "E guarda o histórico de tudo que foi feito.",
                        "Resultado: você chega na revisão sabendo exatamente o que trocar. Não gasta à toa, evita prejuízo, trocando cada coisa na hora certa."],
                 cta="Baixe agora o MinhaMoto e descubra o que tá vencido na sua moto."),
})
# Quiz (peça 5): opções tiradas do plano real do app pra CG 160 Titan 2022 aos 15.000 km
# (minhamotooficial, src/data/models/honda-cg-160.ts, cronograma 2022–2024: óleo aos 1.000/6.000/12.000; vela e filtro de
# combustível aos 12.000; filtro de ar só aos 18.000).
QUIZ = dict(A="Só o óleo", B="Óleo e vela", C="Óleo, vela e filtro de combustível", certa="C")


def falas(n, g="G1"):
    r = ROTEIROS[n]; return [r[g]] + list(r["corpo"]) + [r["cta"]]

def _estima(lista, ritmo=0.066, base=0.10):
    """Estimativa de tempo por palavra (só enquanto a narração real não existe)."""
    t = 0.25; pal = []; fl = []
    for i, f in enumerate(lista):
        t0 = t
        for w in f.split():
            d = base + ritmo * len(re.sub(r"[^\wÀ-ÿ]", "", w)); pal.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3), fala=i)); t += d + 0.03
            if w[-1] in ",;": t += 0.16
            elif w[-1] in ".!?…:": t += 0.34
        fl.append(dict(texto=f, t0=round(t0, 3), t1=round(pal[-1]["t1"], 3))); t += 0.18
    return dict(palavras=pal, falas=fl, dur=round(pal[-1]["t1"] + 0.3, 3), audio=None, real=False)

def tempos(n, g="G1"):
    j = os.path.join(VOZ, f"R1-{n}-{g}.json")
    if os.path.exists(j):
        d = json.load(open(j, encoding="utf-8")); d["audio"] = os.path.join(VOZ, f"R1-{n}-{g}.mp3"); d["real"] = True; return d
    return _estima(falas(n, g))

def fala_t(tp, i):
    """(t0, t1) da fala i."""
    f = tp["falas"][i]; return f["t0"], f["t1"]

def palavra_t(tp, trecho, fala=None, ocorrencia=0):
    """Tempo em que a palavra/expressão começa a ser dita (pra sincronizar a tela com a fala)."""
    alvo = [re.sub(r"[^\wÀ-ÿ]", "", w).lower() for w in trecho.split()]
    pal = tp["palavras"]; n = 0
    for i in range(len(pal) - len(alvo) + 1):
        if fala is not None and pal[i]["fala"] != fala: continue
        if all(re.sub(r"[^\wÀ-ÿ]", "", pal[i + k]["w"]).lower() == alvo[k] for k in range(len(alvo))):
            if n == ocorrencia: return pal[i]["t0"]
            n += 1
    raise KeyError(f"trecho não encontrado: {trecho!r}")


# ---------- ElevenLabs ----------
def _chave():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k and sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h: k = winreg.QueryValueEx(h, "ELEVENLABS_API_KEY")[0]
        except OSError: k = None
    return k

def tem_chave(): return bool(_chave()) or os.environ.get("CLAUDE_CODE_REMOTE") == "true"  # nuvem: segredo de rede

def _api(caminho, corpo=None):
    req = urllib.request.Request("https://api.elevenlabs.io" + caminho, data=json.dumps(corpo).encode() if corpo else None,
                                 headers={**({"xi-api-key": _chave()} if _chave() else {}), "Content-Type": "application/json"})  # na nuvem a chave entra pelo proxy (segredo de rede)
    return json.load(urllib.request.urlopen(req, timeout=180))

def vozes():
    return [(v["voice_id"], v["name"], v.get("labels", {})) for v in _api("/v1/voices")["voices"]]

def gerar(n, g, voice_id, modelo="eleven_multilingual_v2", estabilidade=0.45, semelhanca=0.8, estilo=0.35, velocidade=1.06):
    """Gera a narração inteira da peça de uma vez (prosódia contínua) e salva MP3 + tempo de cada palavra."""
    os.makedirs(VOZ, exist_ok=True); lista = falas(n, g); txt = " ".join(lista)
    r = _api(f"/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_192",
             dict(text=txt, model_id=modelo, language_code=None,
                  voice_settings=dict(stability=estabilidade, similarity_boost=semelhanca, style=estilo, use_speaker_boost=True, speed=velocidade)))
    open(os.path.join(VOZ, f"R1-{n}-{g}.mp3"), "wb").write(base64.b64decode(r["audio_base64"]))
    al = r["alignment"]; ch, ini, fim = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    pal, cur, t0 = [], "", None
    for c, a, b in zip(ch, ini, fim):
        if c.isspace():
            if cur: pal.append(dict(w=cur, t0=round(t0, 3), t1=round(ult, 3))); cur = ""
        else:
            if not cur: t0 = a
            cur += c; ult = b
    if cur: pal.append(dict(w=cur, t0=round(t0, 3), t1=round(ult, 3)))
    fl, i = [], 0
    for k, f in enumerate(lista):
        q = len(f.split())
        for p in pal[i:i + q]: p["fala"] = k
        fl.append(dict(texto=f, t0=pal[i]["t0"], t1=pal[i + q - 1]["t1"])); i += q
    assert i == len(pal), "alinhamento não bate com o texto"
    d = dict(palavras=pal, falas=fl, dur=round(pal[-1]["t1"] + 0.35, 3), voice_id=voice_id, modelo=modelo)
    json.dump(d, open(os.path.join(VOZ, f"R1-{n}-{g}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return d

if __name__ == "__main__":
    print("chave do ElevenLabs:", "ok" if tem_chave() else "NÃO definida (usando estimativa de tempo)")
    for n in ROTEIROS:
        for g in ("G1", "G2"):
            tp = tempos(n, g); print(f"R1-{n}-{g}: {tp['dur']:.1f} s {'(voz real)' if tp['real'] else '(estimado)'}")
