"""Variações da família F4 ("Leve isso pra oficina"), pedido do Léo de 01/01/2027: gancho cinético (A1, A2 | B1, B2, B3),
legenda em blocos, destaques e nota do CTA. O roteiro falado fica em voz.ROTEIROS["F4-n"]. Render: python estilo_7.py F4-2
Legenda: None = "No app MinhaMoto," (texto cinético); "#..." = dito pelo selo "Na hora certa"; "*..." = termina em pronome."""
_C3 = [None, "você cadastra a sua moto:", "o seu modelo,", "o seu ano."]
_C4 = ["Ele mostra a saúde", "da sua moto", "e, pela quilometragem", "dela, quais", "componentes precisam", "de troca, lubrificação", "ou revisão,", "*e quando fazer cada um."]
_C5 = ["Tem as peças certas", "da sua moto:", "qual óleo,", "qual vela,", "qual fluido."]
_D = {1: "óleo|três|itens", 2: "precisava|trás", 3: "moto|modelo|ano", 4: "saúde|quilometragem|troca|lubrificação|revisão|quando",
      5: "óleo|vela|fluido", 6: "histórico", 7: "sabendo|exatamente|trocar|toa|prejuízo"}
VARIACOES = {
    "F4-2": dict(nome="Gastou sem precisar",
                 gancho=["Quanto você", "já gastou na oficina", "sem ter certeza", "do que precisava?", ""], gancho_dest="oficina",
                 cta_ancora="nunca", cta_nota="Nunca mais troque peça no chute", cta_nota_dest="chute",
                 cortes={1: ["Você foi só trocar o óleo…", "e voltou com mais três itens", "na nota, sem saber", "se precisava."],
                         2: ["E o que precisava", "mesmo, às vezes,", "ficou pra trás."],
                         3: _C3,
                         4: ["Ele mostra a saúde", "dela e, pela quilometragem,", "quais componentes", "pedem troca, lubrificação", "ou revisão,", "*e quando fazer cada um."],
                         5: _C5,
                         6: ["E guarda o histórico", "de tudo que você já fez."],
                         7: ["Aí você chega", "na oficina sabendo", "exatamente o que trocar:", "não gasta à toa", "e evita prejuízo,", "#trocando sempre na hora certa."]},
                 dest=_D),
    "F4-3": dict(nome="O que tá vencido",
                 gancho=["Óleo, vela,", "fluido, corrente:", "você sabe", "o que tá vencido", "na sua moto?"], gancho_dest="",
                 cta_ancora="descubra", cta_nota="Descubra o que tá vencido na sua moto", cta_nota_dest="vencido",
                 cortes={1: ["Era pra trocar só o óleo…", "e você saiu com mais", "três itens na nota,", "sem saber se precisava."],
                         2: ["E o que precisava", "mesmo, muitas vezes,", "fica pra trás."],
                         3: _C3, 4: _C4, 5: _C5,
                         6: ["E guarda o histórico", "de tudo que foi feito."],
                         7: ["Resultado: você chega", "na revisão sabendo", "exatamente o que trocar.", "Não gasta à toa,", "evita prejuízo,", "#trocando cada coisa na hora certa."]},
                 dest=_D),
}
