"""Variações da família F2 ("Acendeu no painel"), pedido do Léo de 01/01/2027: legenda em blocos, palavras em destaque (limão)
e âncoras das cenas. O roteiro falado fica em voz.ROTEIROS["F2-n"]. Render: python estilo_2.py F2-2"""
_L3 = "Com o MinhaMoto,|você abre o app|e em segundos sabe|o que a luz significa|e o que fazer agora."
_M = dict(motor="conserta-motor")
VARIACOES = {
    "F2-2": dict(nome="Pode custar um motor", anc=_M, cta_nota=("Não deixe uma luz virar prejuízo", "prejuízo", "não"),
                 leg={0: "Ignorar a luz|que acende no painel|pode sair bem caro.|Você sabe|o que ela quer dizer?",
                      2: "Na dúvida,|muita gente|segue rodando.|E uma luz acesa|pode virar|um conserta-motor.",
                      3: _L3,
                      4: "E ele mostra|a hora de cada troca,|lubrificação e revisão,|pra você evitar|chegar nesse ponto.",
                      5: "Tudo explicado|sem enrolação,|antes de sair caro."},
                 dest={0: "acende|caro", 2: "conserta-motor", 3: "luz", 4: "troca|lubrificação|revisão", 5: "enrolação|caro"}),
    "F2-3": dict(nome="Primeira reação", anc=_M, cta_nota=("Saiba o que fazer na hora", "fazer", "saiba"),
                 leg={0: "Tá no corredor,|tranquilo, e do nada|acende essa luz|no painel. Qual seria|a sua reação?",
                      2: "Qualquer chute aqui|pode transformar|uma luz acesa|em conserta-motor.",
                      3: _L3,
                      4: "E ele mostra|a hora de cada troca,|lubrificação e revisão,|pra você|evitar o susto.",
                      5: "Explicado de um jeito|simples, pra quem|não é mecânico."},
                 dest={0: "acende|reação", 2: "chute|conserta-motor", 3: "luz", 4: "troca|lubrificação|revisão", 5: "simples|mecânico"}),
    "F2-4": dict(nome="No meio da entrega", anc=_M, cta_nota=("Não fique a pé", "pé", "não"),
                 leg={0: "Motoboy: no meio|da entrega,|acende a luz|da injeção.|E agora, parceiro?",
                      2: "Moto parada|é dia sem ganhar.|E errar aqui|pode virar|um conserta-motor.",
                      3: "No MinhaMoto,|você abre o app|e em segundos sabe|o que a luz significa|e o que fazer agora.",
                      4: "E ele mostra|a hora de cada troca,|lubrificação e revisão,|pra você evitar|esse prejuízo.",
                      5: "Explicado rapidinho,|pra você|não perder o dia."},
                 dest={0: "motoboy|injeção", 2: "ganhar|conserta-motor", 3: "luz", 4: "troca|lubrificação|revisão", 5: "rapidinho|dia"}),
    "F2-5": dict(nome="Diagnóstico do cunhado", anc=dict(_M, c1="O cunhado", olhares=[("cunhado", -22), ("vizinho", 22)]), cta_nota=("Pare de depender de palpite", "palpite", "pare"),
                 leg={0: "Tá no trânsito|e acende a luz|no painel.|O cunhado jura|que não é nada,|o vizinho jura|que é o motor.",
                      2: "Confiar em chute|pode transformar|uma luz acesa|em conserta-motor.",
                      3: _L3,
                      4: "E o app ainda mostra|a hora de cada troca,|lubrificação e revisão,|pra você evitar|que isso aconteça.",
                      5: "Sem cunhado,|sem achismo.|Explicado do jeito|que você entende."},
                 dest={0: "acende|cunhado|vizinho", 2: "chute|conserta-motor", 3: "luz", 4: "troca|lubrificação|revisão", 5: "cunhado|achismo|entende"}),
}
