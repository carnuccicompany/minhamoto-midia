#!/usr/bin/env python3
"""Episódios novos do Quiz (estilo_5) e do Desafio do ronco (estilo_9): falas, textos de tela e fontes. Um lugar só.

QUIZ[ep] / RONCO[ep] = dict(falas=[...], EP/NIVEIS/LEG...). As falas têm as marcas de emoção do Eleven v4 entre colchetes; limpa() tira.
TTS = trocas só para a voz ler certo (número por extenso, sigla); na tela vale o texto normal.
"""
import re
CTA = "[excited] E baixa agora o MinhaMoto, na App Store ou na Play Store!"
NIV = ("[playful] Agora conta pra gente: qual é o seu nível? Até uma: garupa profissional. Duas: piloto de domingo. Três: motoqueiro raiz. "
       "Quatro: mecânico de calçada. [excited] Acertou as cinco? Nasceu de capacete!")
CINCO = "Cinco perguntas, da mais fácil até a mais cabulosa. Conta quantas você acerta."
PLACAR = [("0 ou 1", "Garupa profissional", "Até", "garupa", "ombros"), ("2", "Piloto de domingo", "Duas", "piloto", "maisoumenos"),
          ("3", "Motoqueiro raiz", "Três", "motoqueiro", "joinha"), ("4", "Mecânico de calçada", "Quatro", "mecânico", "chave"),
          ("5", "Nasceu de capacete", "Acertou", "Nasceu", "comemora")]
CONTA = "3… 2… 1…"
def limpa(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()

def _q(nivel, entrada, perg, tela, ops, ops_tela, certa, resp, exp, gat, dest, reacao):
    """pergunta: entrada + pergunta falada; tela = [(linha, gatilho)]; ops = fala das 3; resp = revelação falada; exp = linhas do telão."""
    return dict(fala=f"{entrada} {perg} A: {ops[0]}. B: {ops[1]}. C: {ops[2]}.", rev=resp, d=dict(tema="", nivel=nivel, rotulo=("Fácil", "Média", "Difícil", "Muito difícil")[nivel - 1], reacao=reacao,
                pergunta=tela, opcoes=dict(zip("ABC", ops_tela)), certa=certa, explicacao=dict(linhas=exp, gatilho=gat, destaque=dest)))

def _quiz(num, gancho, qs, isca, marca, gat_marca, dest_marca):
    f = [f"[excited] Quiz do MinhaMoto! [playful] {gancho}{CINCO}"]
    for q in qs: f += [q["fala"], CONTA, q["rev"]]
    f += [NIV, f"[playful] Comenta aí o seu nível, {isca} Segue o MinhaMoto pra não perder o próximo.", CTA]
    return dict(falas=f, EP=dict(numero=num, gancho=dict(voa="Cinco", rampa=("fácil", "cabulosa"), conte=("Conta", "Conte quantas você acerta", "acerta")), perguntas=[q["d"] for q in qs], app=None, placar=PLACAR,
                interacao=dict(comenta=(["Comente", "o seu nível"], "Comenta", "nível"), marca=(marca, gat_marca, dest_marca), segue="Segue", toque="perder")))

QUIZ = {
 2: _quiz(2, "Hoje é peça da moto. ", [
    _q(1, "Primeira, só pra aquecer.", "Qual peça solta a faísca que faz o motor funcionar?", [("Qual peça solta a faísca", "Qual"), ("que faz o motor funcionar?", "que")],
       ["a vela", "a bateria", "o retentor"], [["A vela"], ["A bateria"], ["O retentor"]], "A", "[excited] A vela! Quando ela tá gasta, a moto pega mal e bebe mais.", ["Vela gasta: a moto", "pega mal e bebe mais"], "Quando", "vela", "joinha"),
    _q(1, "Segunda, essa todo mundo já viu acender.", "Acendeu a luz do ABS. O freio parou de funcionar?", [("Acendeu a luz do ABS.", "Acendeu"), ("O freio parou de funcionar?", "O")],
       ["parou tudo", "não, só perdeu o antitravamento", "só o de trás parou"], [["Parou tudo"], ["Só o antitravamento"], ["Só o de trás parou"]], "B", "[excited] É a B! [playful] O freio continua funcionando, só sem essa ajuda. Vai na calma.", ["O freio continua", "funcionando, só sem a ajuda"], "O freio", "continua", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "Corrente, coroa e pinhão gastos. Qual é o jeito certo de trocar?", [("Corrente, coroa e pinhão", "Corrente"), ("gastos. Como trocar certo?", "gastos")],
       ["só a corrente", "só a coroa", "os três juntos"], [["Só a corrente"], ["Só a coroa"], ["Os três juntos"]], "C", "[excited] Os três juntos! Peça gasta acaba com a peça nova rapidinho.", ["Peça gasta acaba", "com a peça nova"], "Peça", "nova", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Tem óleo escorrendo na suspensão da frente. Qual peça deu problema?", [("Óleo na suspensão da frente.", "óleo"), ("Qual peça deu problema?", "Qual")],
       ["o retentor", "a pastilha", "o cárter"], [["O retentor"], ["A pastilha"], ["O cárter"]], "A", "[excited] O retentor! Óleo na bengala é retentor pedindo troca.", ["Óleo na bengala é", "retentor pedindo troca"], "Óleo", "retentor", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem já sujou a mão.", "Os dentes da coroa ficaram em formato de gancho. O que isso quer dizer?", [("Dentes da coroa em gancho.", "dentes"), ("O que isso quer dizer?", "O")],
       ["coroa nova amaciando", "a coroa chegou no fim", "corrente frouxa demais"], [["Coroa nova amaciando"], ["A coroa chegou no fim"], ["Corrente frouxa demais"]], "B", "[excited] É a B! Dente em gancho é fim da linha: troca o kit.", ["Dente em gancho?", "Hora de trocar o kit"], "Dente", "kit", "comemora")],
    "e marca aquele amigo que não sabe nem onde fica a vela.", ["Marque quem não sabe", "onde fica a vela"], "marca", "vela"),
 3: _quiz(3, "Pilotar, todo mundo pilota. Saber pilotar é outra coisa. ", [
    _q(1, "Primeira, só pra aquecer.", "Na curva, pra onde você tem que olhar?", [("Na curva, pra onde", "Na"), ("você tem que olhar?", "você")],
       ["pro chão", "pra saída da curva", "pro painel"], [["Pro chão"], ["Pra saída da curva"], ["Pro painel"]], "B", "[excited] Pra saída da curva! A moto vai pra onde o olho vai.", ["A moto vai pra onde", "o olho vai"], "A moto", "olho", "joinha"),
    _q(1, "Segunda, essa é de estrada.", "Pra ultrapassar um caminhão, qual é o lado certo?", [("Pra ultrapassar um caminhão,", "Pra"), ("qual é o lado certo?", "qual")],
       ["pela esquerda", "pela direita", "tanto faz"], [["Pela esquerda"], ["Pela direita"], ["Tanto faz"]], "A", "[excited] Pela esquerda! Na direita, você some do retrovisor dele.", ["Na direita, você some", "do retrovisor dele"], "Na direita", "some", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "No seco, qual distância você deixa do carro da frente?", [("No seco, qual distância você", "No"), ("deixa do carro da frente?", "deixa")],
       ["um metro", "uma moto", "pelo menos dois segundos"], [["Um metro"], ["Uma moto"], ["Pelo menos 2 segundos"]], "C", "[excited] Dois segundos! Ele passou num poste, você conta: mil e um, mil e dois.", ["Ele passou no poste, conte:", "mil e um, mil e dois"], "Ele", "conte:", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Reduzir a marcha pra moto perder velocidade tem nome. Qual é?", [("Reduzir a marcha pra perder", "Reduzir"), ("velocidade tem qual nome?", "velocidade")],
       ["contragiro", "freio motor", "embreagem seca"], [["Contragiro"], ["Freio motor"], ["Embreagem seca"]], "B", "[excited] Freio motor! Ajuda muito, mas não substitui o freio.", ["Ajuda muito, mas", "não substitui o freio"], "Ajuda", "não", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem pilota de verdade.", "Em velocidade, pra moto deitar pra direita, você empurra qual lado do guidão?", [("Pra deitar pra direita, você", "pra"), ("empurra qual lado do guidão?", "empurra")],
       ["o direito", "o esquerdo", "nenhum, só o corpo"], [["O direito"], ["O esquerdo"], ["Nenhum, só o corpo"]], "A", "[excited] O direito! [playful] Parece errado, mas é o contraesterço que deita a moto.", ["É o contraesterço", "que deita a moto"], "Parece", "contraesterço", "comemora")],
    "e marca aquele amigo que se acha piloto de MotoGP.", ["Marque quem se acha", "piloto de MotoGP"], "marca", "MotoGP"),
 4: _quiz(4, "Acendeu uma luz no painel. Você sabe o que ela quer? ", [
    _q(1, "Primeira, só pra aquecer.", "Acendeu a letra N no painel. O que é?", [("Acendeu a letra N no painel.", "Acendeu"), ("O que é?", "O")],
       ["nível de óleo baixo", "modo noturno", "ponto morto"], [["Nível de óleo baixo"], ["Modo noturno"], ["Ponto morto"]], "C", "[excited] Ponto morto! N é de neutro, o jeito seguro de dar a partida.", ["N é de neutro, o jeito", "seguro de dar a partida"], "N é", "neutro,", "joinha"),
    _q(1, "Segunda, essa você já viu acender.", "Luz da reserva acesa. O que fazer?", [("Luz da reserva acesa.", "Luz"), ("O que fazer?", "O")],
       ["rodar até ela apagar", "abastecer assim que der", "desligar a moto na hora"], [["Rodar até ela apagar"], ["Abastecer assim que der"], ["Desligar a moto na hora"]], "B", "[excited] Abastecer assim que der! Quem vive na reserva faz circular a sujeira do tanque.", ["Viver na reserva faz circular", "a sujeira do tanque"], "Quem", "sujeira", "soco_ar"),
    _q(2, "[playful] Terceira, agora o bicho pega.", "Acendeu a luz da pressão do óleo, com a moto andando. Primeira atitude?", [("Luz da pressão do óleo,", "luz"), ("moto andando. Primeira atitude?", "moto")],
       ["parar em lugar seguro e desligar", "acelerar até em casa", "ignorar"], [["Parar e desligar"], ["Acelerar até em casa"], ["Ignorar"]], "A", "[excited] Para e desliga! Com pressão de óleo não se discute.", ["Com pressão de óleo", "não se discute"], "Com", "não", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Luz da injeção acesa, mas a moto anda normal. E aí?", [("Luz da injeção acesa, mas", "Luz"), ("a moto anda normal. E aí?", "a")],
       ["deixa até apagar", "chama o guincho", "vai com cuidado e passa o scanner"], [["Deixa até apagar"], ["Chama o guincho"], ["Vai e passa o scanner"]], "C", "[excited] É a C! A central achou uma falha, e o scanner diz qual.", ["A central achou uma falha,", "e o scanner diz qual"], "A central", "scanner", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem manja muito.", "A luz da reserva acende com o tanque cheio. Quem é o culpado?", [("Luz da reserva acesa com", "luz"), ("tanque cheio. Quem é o culpado?", "tanque")],
       ["a gasolina ruim", "o sensor de nível", "a bateria fraca"], [["A gasolina ruim"], ["O sensor de nível"], ["A bateria fraca"]], "B", "[excited] O sensor de nível! Tanque cheio com luz acesa é sensor mentindo.", ["Tanque cheio e luz acesa:", "é o sensor mentindo"], "Tanque", "mentindo", "comemora")],
    "e marca aquele amigo que roda com luz acesa no painel.", ["Marque quem roda com", "luz acesa no painel"], "marca", "acesa"),
 5: _quiz(5, "Edição lei de trânsito: essas aqui livram você de multa. Ou não. ", [
    _q(1, "Primeira, só pra aquecer.", "De moto, o farol tem que ficar aceso de dia?", [("De moto, o farol tem que", "De"), ("ficar aceso de dia?", "ficar")],
       ["sim, dia e noite", "só à noite", "só na estrada"], [["Sim, dia e noite"], ["Só à noite"], ["Só na estrada"]], "A", "[excited] Dia e noite! Farol baixo aceso o tempo todo.", ["Farol baixo aceso", "o tempo todo"], "Farol", "todo", "joinha"),
    _q(1, "Segunda, essa é obrigação.", "Capacete é obrigatório pra quem?", [("Capacete é obrigatório", "Capacete"), ("pra quem?", "pra")],
       ["só pro piloto", "só pra quem pega estrada", "piloto e garupa"], [["Só pro piloto"], ["Só pra quem pega estrada"], ["Piloto e garupa"]], "C", "[excited] Piloto e garupa! [laughs] Cabeça de garupa também não tem estepe.", ["Cabeça de garupa também", "não tem estepe"], "Cabeça", "estepe", "soco_ar"),
    _q(2, "[playful] Terceira, essa dá briga no grupo.", "O Código de Trânsito proíbe andar no corredor?", [("O Código de Trânsito", "O"), ("proíbe andar no corredor?", "proíbe")],
       ["proíbe sempre", "não tem proibição específica", "só libera pra motoboy"], [["Proíbe sempre"], ["Não tem proibição"], ["Só libera pra motoboy"]], "B", "[excited] É a B! O artigo que proibia foi vetado. [playful] Mas corredor pede juízo.", ["O artigo que proibia", "foi vetado. Mas juízo, hein?"], "O artigo", "vetado.", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Criança na garupa: a partir de quantos anos pode?", [("Criança na garupa: a partir", "Criança"), ("de quantos anos pode?", "de")],
       ["cinco", "sete", "dez"], [["5 anos"], ["7 anos"], ["10 anos"]], "C", "[excited] Dez anos! Com menos que isso, é infração gravíssima.", ["Com menos de 10 anos,", "é infração gravíssima"], "Com", "gravíssima", "ih"),
    _q(4, "[whispers] Quinta, [playful] essa quase ninguém sabe.", "Viseira fumê, à noite, pode?", [("Viseira fumê,", "Viseira"), ("à noite, pode?", "à")],
       ["não pode", "pode, se for original", "só na cidade"], [["Não pode"], ["Pode, se for original"], ["Só na cidade"]], "A", "[excited] Não pode! Fumê é só de dia. À noite, viseira transparente.", ["Fumê é só de dia. À noite,", "viseira transparente"], "Fumê", "transparente", "comemora")],
    "e marca aquele amigo que vive tomando multa.", ["Marque quem vive", "tomando multa"], "marca", "multa"),
 6: _quiz(6, "Naked, trail, custom... você sabe a diferença, ou só finge? ", [
    _q(1, "Primeira, só pra aquecer.", "Moto naked é aquela que vem sem o quê?", [("Moto naked é aquela", "Moto"), ("que vem sem o quê?", "que")],
       ["sem placa", "sem carenagem", "sem banco"], [["Sem placa"], ["Sem carenagem"], ["Sem banco"]], "B", "[excited] Sem carenagem! [laughs] É pelada mesmo: motor à mostra.", ["É pelada mesmo:", "motor à mostra"], "É pelada", "mostra", "joinha"),
    _q(1, "Segunda, ainda tá fácil.", "Como é que a scooter troca de marcha?", [("Como é que a scooter", "Como"), ("troca de marcha?", "troca")],
       ["no pedal", "num botão", "sozinha, é automática"], [["No pedal"], ["Num botão"], ["Sozinha, é automática"]], "C", "[excited] Sozinha! Acelera e vai: o câmbio é por correia.", ["Acelera e vai: o câmbio", "é por correia"], "Acelera", "correia", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "Moto trail foi feita pra quê?", [("Moto trail foi", "Moto"), ("feita pra quê?", "feita")],
       ["pra asfalto e terra", "só pra pista de corrida", "só pra entrega"], [["Pra asfalto e terra"], ["Só pra pista de corrida"], ["Só pra entrega"]], "A", "[excited] Asfalto e terra! Encara buraco, lama e estrada.", ["Encara buraco,", "lama e estrada"], "Encara", "estrada", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "O que faz uma moto ser big trail?", [("O que faz uma moto", "O"), ("ser big trail?", "ser")],
       ["andar só na terra", "motor grande, pra viajar longe", "ter três rodas"], [["Andar só na terra"], ["Motor grande pra viajar"], ["Ter três rodas"]], "B", "[excited] É a B! Viaja longe, no asfalto ou na terra.", ["Viaja longe, no asfalto", "ou na terra"], "Viaja", "longe,", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem vive de moto.", "Qual é a marca registrada de uma custom?", [("Qual é a marca registrada", "Qual"), ("de uma custom?", ("de", 1))],
       ["banco baixo e pés à frente", "pilotagem deitada no tanque", "pneu de trilha"], [["Banco baixo, pés à frente"], ["Deitado no tanque"], ["Pneu de trilha"]], "A", "[excited] Banco baixo e pés à frente! [playful] Sem pressa, com estilo.", ["Sem pressa,", "com estilo"], "Sem", "estilo", "comemora")],
    "e conta qual é o tipo da sua moto.", ["Conte qual é", "o tipo da sua moto"], "conta", "tipo"),
}

# ====================================================================================================================
FIM9 = "[playful] Comenta aí quantas você acertou, e marca aquele amigo que jura que conhece tudo pelo ronco. Segue o MinhaMoto e fala aí: qual é o ronco que você mais gosta?"
VIC = "[laughs] Acertou? Então você é viciado em moto, igual a gente."
def _ronco(gancho, pares, sua):
    f = [f"[playful] {gancho} [excited] Cinco roncos. Aumenta o volume!"]
    for a, b in pares: f += [a, b]
    f[-1] += " " + VIC
    return f + [f"[playful] {sua} Quando o ronco muda, ela tá pedindo cuidado. Vela, óleo, filtro: no MinhaMoto você vê a hora de cada um.", FIM9, CTA]
N5 = ["Moleza", "Esquentou", "Ouvido de oficina", "Casca grossa", "Quase impossível"]
def _niv(*q): return [dict(nivel=N5[i], moto=m, nome=n, linha=l, ops=o, certa=c) for i, (m, n, l, o, c) in enumerate(q)]
# som: (id do Freesound, segundo inicial, autor, licença, o que a gravação é segundo o autor)
RONCO = {
 2: dict(tema="Quantos cilindros?", falas=_ronco("Hoje não é qual é a moto. É quantos cilindros ela tem, só pelo som!", [
        ("Primeiro, só pra aquecer. Conta aí.", "[excited] Um cilindro! Factor 150. Um só, batendo firme."),
        ("[playful] Segundo. Esse aqui já canta.", "[excited] Quatro cilindros! Ninja ZX-6R. Quatro gritando juntos."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Dois em V! Harley Sportster. É o batidão da estrada."),
        ("Quarto. [whispers] Esse confunde até mecânico.", "[excited] Três cilindros! Triumph Rocket 3. Três é o número mágico."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Dois cilindros boxer! Na R 1200 GS, um deitado pra cada lado.")],
        "E a sua moto, tem quantos cilindros?"),
    NIVEIS=_niv(("rua", "1 cilindro", "Yamaha Factor 150", ["1 cilindro", "2 em V", "4 cilindros"], 0), ("super", "4 cilindros", "Kawasaki Ninja ZX-6R", ["1 cilindro", "2 em linha", "4 cilindros"], 2),
        ("custom", "2 em V", "Harley Sportster", ["1 cilindro", "2 em V", "4 cilindros"], 1), ("rocket", "3 cilindros", "Triumph Rocket 3", ["2 em V", "4 cilindros", "3 cilindros"], 2),
        ("boxer", "2 boxer", "BMW R 1200 GS, cilindros deitados", ["2 boxer", "2 em V", "3 cilindros"], 0)),
    SOM=[("827420", 30.0, "PedroArsky19", "CC0"), ("211668", 6.4, "Sclolex", "CC0"), ("502690", 38.0, "demodave", "CC0"), ("584586", 5.6, "rsn267", "CC0"), ("463842", 14.0, "thisisjoewells", "CC0")],
    ),
 3: dict(tema="2 tempos ou 4 tempos?", falas=_ronco("Dois tempos ou quatro tempos? Quem viveu a fumaça azul acerta de olho fechado.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Quatro tempos! Honda 125, o som da rua."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Dois tempos! Vespa PX 200. Subiu até o cheiro de mistura!"),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Dois tempos! MZ 250, lá da Alemanha. Pipoca gostoso, né?"),
        ("Quarto. [whispers] Essa tem mais de setenta anos.", "[excited] Quatro tempos! NSU Max, de 1954. A vovó tá inteira!"),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Quatro tempos! Triumph de 1971, no pedal.")],
        "E a sua, é dois ou quatro tempos?"),
    NIVEIS=_niv(("rua", "4 tempos", "Honda 125, um cilindro", ["2 tempos", "4 tempos", "Elétrica"], 1), ("vespa", "2 tempos", "Vespa PX 200", ["2 tempos", "4 tempos", "Elétrica"], 0), ("mz", "2 tempos", "MZ ETZ 250, alemã", ["2 tempos", "4 tempos", "Elétrica"], 0),
        ("nsu", "4 tempos", "NSU Max 250, de 1954", ["2 tempos", "4 tempos", "Elétrica"], 1), ("chopper", "4 tempos", "Triumph chopper, de 1971", ["2 tempos", "4 tempos", "Elétrica"], 1)),
    SOM=[("574325", 3.6, "3bagbrew", "CC0"), ("158891", 49.5, "druki", "CC0"), ("414263", 4.4, "Silbad", "CC BY"), ("218352", 69.5, "photomonster", "CC BY"), ("107228", 0.45, "lonemonk", "CC BY")]),
 4: dict(tema="Só naked", falas=_ronco("Sem carenagem, só motor e atitude! Hoje é dia de naked. Duvido você acertar as cinco.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Bandit 1250! Essa até o porteiro acertava."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Monster 821! Italiana brava, meu parceiro."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] XSR 700! Cara de antiga, coração de moderna."),
        ("Quarto. [whispers] Essa passa voando, presta atenção.", "[excited] MT-09! Três cilindros rasgando a pista!"),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Ducati Scrambler! Prima da Monster.")],
        "E a sua moto, tá roncando bonito?"),
    NIVEIS=_niv(("naked", "Bandit 1250", "Quatro cilindros em linha", ["Biz 125", "Bandit 1250", "Vespa 200"], 1), ("monster", "Monster 821", "Dois cilindros em V, a 90 graus", ["MT-03", "CB 500F", "Monster 821"], 2), ("xsr", "XSR 700", "Dois em linha, o motor da MT-07", ["XSR 700", "Z900", "Fazer 250"], 0),
        ("mt09", "MT-09", "Três cilindros em linha", ["Z900", "MT-09", "CB 650R"], 1), ("scrambler", "Ducati Scrambler", "Dois em V, refrigerado a ar", ["Ducati Scrambler", "Street Triple", "Z650"], 0)),
    SOM=[("211667", 1.0, "Sclolex", "CC0"), ("501550", 12.9, "rsn267", "CC0"), ("432304", 0.3, "richwise", "CC0"), ("429491", 6.6, "richwise", "CC0"), ("501549", 3.0, "rsn267", "CC0")]),
 5: dict(tema="Custom e clássicas", falas=_ronco("Ronco grosso, sem pressa! Hoje é dia de custom e de moto clássica.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Harley Road King! Essa tremeu até o celular."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] CB 750! Puro anos oitenta, meu parceiro."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Interceptor 650! Retrô com moral."),
        ("Quarto. [whispers] Respeita essa aqui.", "[excited] Speedmaster! Inglesa com pose de americana."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] CB 350, de 1971! Ouvido de colecionador.")],
        "E a sua moto, tá com o ronco em dia?"),
    NIVEIS=_niv(("touring", "Harley Road King", "V2 americano, batida lenta", ["Biz 125", "CB 500F", "Harley Road King"], 2), ("cb750", "CB 750", "Quatro em linha, de 1983", ["CB 750", "Shadow 750", "Classic 350"], 0), ("interceptor", "Interceptor 650", "Dois cilindros em linha", ["Classic 350", "Interceptor 650", "Boulevard 800"], 1),
        ("speed", "Speedmaster", "Triumph: dois em linha, inglesa", ["Harley Fat Boy", "Shadow 750", "Speedmaster"], 2), ("cb350", "CB 350", "Dois em linha, de 1971", ["CB 350", "CG 125", "Meteor 350"], 0)),
    SOM=[("869327", 17.4, "valeriocn", "CC0"), ("841113", 5.2, "CrossFX", "CC0"), ("544617", 105.5, "Singular_Estudio", "CC0"), ("622420", 224.0, "fluctuating_frequency", "CC0"), ("643605", 0.0, "yvesabox", "CC BY")]),
 6: dict(tema="Trail e big trail", falas=_ronco("Moto de asfalto, de terra e de estrada sem fim! Bora ver quem conhece.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Ténéré 250! Essa conhece estrada de chão."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Africa Twin! Ouviu e já quis viajar, né?"),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Versys 650! Essa topa qualquer rolê."),
        ("Quarto. [whispers] Respeita essa aqui.", "[excited] F 800 GS! Alemã que não tem medo de barro."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] R 1200 GS! A rainha da estrada.")],
        "E a sua moto, tá pronta pra estrada?"),
    NIVEIS=_niv(("trail", "Ténéré 250", "Um cilindro só, batida seca", ["Ténéré 250", "Hayabusa", "Vespa 200"], 0), ("africa", "Africa Twin", "Dois em linha, 1.000 cc", ["XRE 300", "Bros 160", "Africa Twin"], 2), ("versys", "Versys 650", "Dois cilindros em linha", ["V-Strom 650", "Versys 650", "XRE 300"], 1),
        ("f800", "F 800 GS", "Dois em linha, 800 cc", ["Tiger 900", "V-Strom 650", "F 800 GS"], 2), ("boxer", "R 1200 GS", "Boxer: cilindros deitados", ["Tiger 900", "R 1200 GS", "Africa Twin"], 1)),
    SOM=[("510230", 4.0, "Singular_Estudio", "CC0"), ("515105", 1.45, "alopezdesign", "CC0"), ("815139", 12.95, "lapuafox", "CC0"), ("641223", 37.0, "AlexanderChe", "CC0"), ("463842", 14.0, "thisisjoewells", "CC0")]),
}

# legendas do ronco: "n:" pula n palavras da fala (o nome da moto já está grande na tela); | quebra a linha. A tela fala "você" (a voz: "escuta", a legenda: "escute").
_E = ["Primeiro, só|pra aquecer.", "Escute esse."]; _S = ["Segundo. Feche|o olho e sinta."]; _T = ["Agora o bicho|pega. Terceiro!"]; _U = ["Último. Se você|acertar esse,", "eu tiro o capacete|pra você."]
_V = ["Acertou? Então você|é viciado em moto,", "igual a gente."]; _A = ["Cinco roncos.", "Aumente o volume!"]; _F = ["Quando o ronco muda,", "ela tá pedindo cuidado.", "Vela, óleo, filtro:", "no MinhaMoto você vê", "a hora de cada um."]
LEGENDA = {
 2: [["Hoje não|é qual é a moto.", "É quantos cilindros|ela tem, só pelo som!"] + _A, ["Primeiro, só|pra aquecer.", "Conte aí."], ["4:", "Um só, batendo firme."], ["Segundo. Esse|aqui já canta."], ["4:", "Quatro gritando juntos."], _T, ["5:", "É o batidão da estrada."],
     ["Quarto. Esse confunde|até mecânico."], ["5:", "Três é o número mágico."], _U, ["7:", "Um deitado|pra cada lado."] + _V, ["4:", "tem quantos cilindros?"] + _F],
 3: [["Dois tempos|ou quatro tempos?", "Quem viveu|a fumaça azul", "acerta de olho fechado."] + _A, _E, ["2:", "Honda 125,|o som da rua."], _S, ["5:", "Subiu até o cheiro|de mistura!"], _T, ["7:", "Pipoca gostoso, né?"],
     ["Quarto. Essa tem mais|de setenta anos."], ["6:", "A vovó tá inteira!"], _U, ["2:", "Triumph de 1971,|no pedal."] + _V, ["3:", "é dois ou quatro tempos?"] + _F],
 4: [["Sem carenagem,|só motor e atitude!", "Hoje é dia de naked.", "Duvido você|acertar as cinco."] + _A, _E, ["2:", "Essa até|o porteiro acertava."], _S, ["2:", "Italiana brava,|meu parceiro."], _T, ["2:", "Cara de antiga,|coração de moderna."],
     ["Quarto. Essa passa|voando, preste atenção."], ["1:", "Três cilindros|rasgando a pista!"], _U, ["2:", "Prima da Monster."] + _V, ["4:", "tá roncando bonito?"] + _F],
 5: [["Ronco grosso,|sem pressa!", "Hoje é dia de custom|e de moto clássica."] + _A, _E, ["3:", "Essa tremeu|até o celular."], _S, ["2:", "Puro anos oitenta,|meu parceiro."], _T, ["2:", "Retrô com moral."],
     ["Quarto. Respeite|essa aqui."], ["1:", "Inglesa com pose|de americana."], _U, ["4:", "Ouvido de colecionador."] + _V, ["4:", "tá com o ronco em dia?"] + _F],
 6: [["Moto de asfalto, de terra|e de estrada sem fim!", "Bora ver|quem conhece."] + _A, _E, ["2:", "Essa conhece|estrada de chão."], _S, ["2:", "Ouviu e já quis|viajar, né?"], _T, ["2:", "Essa topa|qualquer rolê."],
     ["Quarto. Respeite|essa aqui."], ["3:", "Alemã que não|tem medo de barro."], _U, ["3:", "A rainha da estrada."] + _V, ["4:", "tá pronta pra estrada?"] + _F]}
_TROCA = {"conte": "conta", "aumente": "aumenta", "escute": "escuta", "feche": "fecha", "sinta": "sente", "preste": "presta", "respeite": "respeita"}
def legendas(ep):
    """confere palavra por palavra com a fala e devolve [(fala, 1ª palavra, última, linhas)]."""
    n = lambda w: re.sub(r"[^\w]", "", w.lower()); out = []
    for f, bl in enumerate(LEGENDA[ep]):
        ws = limpa(RONCO[ep]["falas"][f]).split(); k = 0
        for b in bl:
            if re.fullmatch(r"\d+:", b): k = int(b[:-1]); continue
            for w in b.replace("|", " ").split(): assert n(ws[k]) == _TROCA.get(n(w), n(w)), (ep, f, b, ws[k], w); k += 1
            out.append((f, k - len(b.replace("|", " ").split()), k - 1, b.split("|")))
        assert k == len(ws), (ep, f, "sobrou fala sem legenda", ws[k:])
    return out

TTS = [("ABS", "A B S"), ("letra N", "letra ene"), ("N é de", "Ene é de"), ("MotoGP", "Moto G P"), ("ZX-6R", "ZX seis R"), ("Factor 150", "Factor cento e cinquenta"), ("Rocket 3", "Rocket três"), ("R 1200 GS", "R mil e duzentos G S"), ("Honda 125", "Honda cento e vinte e cinco"), ("PX 200", "P X duzentos"),
       ("MZ 250", "M Z duzentos e cinquenta"), ("NSU Max, de 1954", "N S U Max, de mil novecentos e cinquenta e quatro"), ("de 1971", "de mil novecentos e setenta e um"), ("Bandit 1250", "Bandit mil duzentos e cinquenta"), ("Monster 821", "Monster oitocentos e vinte e um"),
       ("XSR 700", "X S R setecentos"), ("MT-09", "M T zero nove"), ("CB 750", "C B setecentos e cinquenta"), ("Interceptor 650", "Interceptor seiscentos e cinquenta"), ("CB 350", "C B trezentos e cinquenta"), ("Ténéré 250", "Ténéré duzentos e cinquenta"), ("Versys 650", "Versys seiscentos e cinquenta"), ("F 800 GS", "F oitocentos G S"), ("MinhaMoto", "Minha Moto")]
def tts(ep):
    """texto para colar no Eleven v4: sem a contagem (ela é a mesma gravação aprovada do Quiz 01)."""
    out = []
    for f in ep["falas"]:
        if f == CONTA: continue
        for a, b in TTS: f = f.replace(a, b)
        out.append(f)
    return "\n\n".join(out)
if __name__ == "__main__":
    import sys
    for n, d in (("quiz", QUIZ), ("ronco", RONCO)):
        for k, e in d.items():
            t = tts(e); open(f"C:/Users/repal/estudio-mm/_tmp/ronco_lote/{n}{k}.txt", "w", encoding="utf8").write(t); print(n, k, len(t))
