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

QUIZ.update({
 7: _quiz(7, "Choveu. Quem sabe chega, quem não sabe cai. ", [
    _q(1, "Primeira, só pra aquecer.", "Logo depois da chuva, o freio responde como?", [("Logo depois da chuva,", "Logo"), ("o freio responde como?", "o")],
       ["mais forte", "mais fraco", "igual"], [["Mais forte"], ["Mais fraco"], ["Igual"]], "B", "[excited] Mais fraco! Disco molhado demora: freia antes, com calma.", ["Disco molhado demora:", "freie antes, com calma"], "Disco", "calma", "joinha"),
    _q(1, "Segunda, essa salva tombo.", "Na chuva, o que escorrega mais?", [("Na chuva, o que", "Na"), ("escorrega mais?", "escorrega")],
       ["asfalto liso", "faixa pintada e tampa de bueiro", "paralelepípedo seco"], [["Asfalto liso"], ["Faixa e tampa de bueiro"], ["Paralelepípedo seco"]], "B", "[excited] Faixa e tampa de bueiro! Molhou, a tinta e o metal viram sabão.", ["Molhou, a tinta e o metal", "viram sabão"], "Molhou", "sabão", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "A chuva começou. Quando a pista fica mais lisa?", [("A chuva começou.", ("A", 1)), ("Quando a pista fica mais lisa?", "Quando")],
       ["nos primeiros minutos", "no meio do temporal", "depois que para"], [["Nos primeiros minutos"], ["No meio do temporal"], ["Depois que para"]], "A", "[excited] Nos primeiros minutos! A água mistura com o óleo do asfalto e vira graxa.", ["A água mistura com o óleo", "do asfalto e vira graxa"], "A", "graxa", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "A água fez o pneu perder o chão. Como chama isso?", [("A água fez o pneu perder o chão.", "A"), ("Como chama isso?", "Como")],
       ["derrapagem seca", "empeno", "aquaplanagem"], [["Derrapagem seca"], ["Empeno"], ["Aquaplanagem"]], "C", "[excited] Aquaplanagem! Por isso o sulco do pneu é tão importante.", ["Por isso o sulco do pneu", "é tão importante"], "Por", "sulco", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem roda na chuva todo dia.", "A viseira embaçou na chuva. O que resolve?", [("A viseira embaçou na chuva.", "A"), ("O que resolve?", "O")],
       ["limpar com a luva", "abrir uma frestinha da viseira", "pilotar sem viseira"], [["Limpar com a luva"], ["Abrir uma fresta"], ["Pilotar sem viseira"]], "B", "[excited] Abrir uma frestinha! O ar circula, e o embaçado some.", ["O ar circula,", "e o embaçado some"], "O", "some", "comemora")],
    "e marca quem sai sem capa de chuva.", ["Marque quem sai", "sem capa de chuva"], "marca", "chuva"),
 8: _quiz(8, "Seu equipamento te protege mesmo? Bora ver. ", [
    _q(1, "Primeira, só pra aquecer.", "Qual capacete protege o queixo?", [("Qual capacete", "Qual"), ("protege o queixo?", "protege")],
       ["o aberto", "o fechado", "os dois igual"], [["Aberto"], ["Fechado"], ["Os dois iguais"]], "B", "[excited] O fechado! Numa queda de frente, o queixo é o primeiro a bater.", ["Numa queda de frente,", "o queixo é o primeiro a bater"], "Numa", "queixo", "joinha"),
    _q(1, "Segunda, essa é óbvia. Ou não.", "Pilotar de chinelo é seguro?", [("Pilotar de chinelo", "Pilotar"), ("é seguro?", ("é", 1))],
       ["não, o pé fica sem proteção", "pode, se for perto", "só de dia"], [["Não, o pé fica exposto"], ["Pode, se for perto"], ["Só de dia"]], "A", "[laughs] Claro que não! Chinelo não segura nem a sua dignidade.", ["Chinelo não segura", "nem a sua dignidade"], "Chinelo", "dignidade", "soco_ar"),
    _q(2, "[playful] Terceira, essa pouca gente sabe.", "Seu capacete caiu feio no chão. E agora?", [("Seu capacete caiu", "Seu"), ("feio no chão. E agora?", "feio")],
       ["se não trincou, tá ok", "é só lixar", "o ideal é trocar"], [["Se não trincou, tá ok"], ["É só lixar"], ["O ideal é trocar"]], "C", "[excited] O ideal é trocar! O isopor de dentro amassa e não volta.", ["O isopor de dentro", "amassa e não volta"], ("O", 1), "volta", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Numa queda, a luva protege principalmente o quê?", [("Numa queda, a luva protege", "Numa"), ("principalmente o quê?", "principalmente")],
       ["a mão do frio", "a palma da mão", "o celular"], [["A mão do frio"], ["A palma da mão"], ["O celular"]], "B", "[excited] A palma! O instinto é pôr a mão no chão.", ["O instinto é pôr", "a mão no chão"], "O", "chão", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem leva segurança a sério.", "O selo do Inmetro no capacete serve pra quê?", [("O selo do Inmetro", "O"), ("no capacete serve pra quê?", "no")],
       ["mostrar que ele é certificado", "é só enfeite", "mostrar a cor original"], [["Certifica o capacete"], ["Só enfeite"], ["Mostra a cor original"]], "A", "[excited] Mostra que ele é certificado! Sem selo é multa, e é risco.", ["Sem selo é multa,", "e é risco"], "Sem", "risco", "comemora")],
    "e marca quem pilota de chinelo.", ["Marque quem", "pilota de chinelo"], "marca", "chinelo"),
 9: _quiz(9, "Freio não é lugar pra chute. Bora! ", [
    _q(1, "Primeira, só pra aquecer.", "Como testar o freio rapidinho antes de sair?", [("Como testar o freio", "Como"), ("rapidinho antes de sair?", "rapidinho")],
       ["apertando os dois com a moto parada", "freando forte na primeira esquina", "olhando a cor do disco"], [["Com a moto parada"], ["Frear forte na esquina"], ["Olhar a cor do disco"]], "A", "[excited] Apertando os dois, com a moto parada! Aperta e sente a firmeza.", ["Aperte e sinta", "a firmeza"], "Aperta", "firmeza", "joinha"),
    _q(1, "Segunda, essa você já ouviu.", "Barulho de metal raspando quando você freia. E agora?", [("Barulho de metal raspando", "Barulho"), ("quando você freia. E agora?", "quando")],
       ["roda mais uns dias", "passa óleo no disco", "para e vê as pastilhas"], [["Roda mais uns dias"], ["Passa óleo no disco"], ["Vê as pastilhas"]], "C", "[excited] Para e vê as pastilhas! Pastilha no fim come o disco.", ["Pastilha no fim", "come o disco"], "Pastilha", "disco", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "O manete do freio ficou mole. O que pode ser?", [("O manete do freio ficou mole.", "O"), ("O que pode ser?", ("O", 1))],
       ["pneu murcho", "ar ou fluido velho no sistema", "corrente frouxa"], [["Pneu murcho"], ["Ar ou fluido velho"], ["Corrente frouxa"]], "B", "[excited] Ar ou fluido velho! Ou pastilha no fim. Freio mole não é confiável.", ["Freio mole", "não é confiável"], "Freio", "confiável", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "O guidão treme na freada. O que costuma ser?", [("O guidão treme na freada.", "O"), ("O que costuma ser?", ("O", 1))],
       ["pneu careca", "óleo velho", "disco empenado"], [["Pneu careca"], ["Óleo velho"], ["Disco empenado"]], "C", "[excited] Disco empenado! Ou rolamento com folga. Leva pra medir.", ["Ou rolamento com folga.", "Leve pra medir"], "Ou", "medir", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem manja muito.", "O tambor não tem pastilha. Quem faz o atrito?", [("O tambor não tem pastilha.", "O"), ("Quem faz o atrito?", ("Quem", 1))],
       ["a sapata", "o rotor", "a pinça"], [["Sapata"], ["Rotor"], ["Pinça"]], "A", "[excited] A sapata! Ela trabalha por dentro do cubo da roda.", ["Ela trabalha por dentro", "do cubo da roda"], "Ela", "dentro", "comemora")],
    "e marca quem só para no pé.", ["Marque quem", "só para no pé"], "marca", "pé"),
 10: _quiz(10, "Cilindrada, torque, cavalo... bora ver se você manja de motor. ", [
    _q(1, "Primeira, só pra aquecer.", "O cc da moto quer dizer o quê?", [("O cc da moto", "O"), ("quer dizer o quê?", "quer")],
       ["centímetros cúbicos", "cavalos de corrida", "consumo na cidade"], [["Centímetros cúbicos"], ["Cavalos de corrida"], ["Consumo na cidade"]], "A", "[excited] Centímetros cúbicos! É o volume que o motor respira.", ["É o volume", "que o motor respira"], "É", "respira", "joinha"),
    _q(1, "Segunda, ainda tá fácil.", "O ponteiro que mostra o giro do motor se chama?", [("O ponteiro que mostra", "O"), ("o giro do motor se chama?", ("o", 1))],
       ["velocímetro", "conta-giros", "hodômetro"], [["Velocímetro"], ["Conta-giros"], ["Hodômetro"]], "B", "[excited] Conta-giros! Mede as rotações por minuto: o famoso RPM.", ["Mede as rotações", "por minuto: o famoso RPM"], "Mede", "RPM", "soco_ar"),
    _q(2, "[playful] Terceira, essa todo mundo olha e não sabe o nome.", "Qual mostra quantos quilômetros a moto já rodou?", [("Qual mostra quantos", "Qual"), ("quilômetros a moto já rodou?", "quilômetros")],
       ["conta-giros", "velocímetro", "hodômetro"], [["Conta-giros"], ["Velocímetro"], ["Hodômetro"]], "C", "[excited] Hodômetro! É ele que avisa a hora da troca de óleo.", ["É ele que avisa", "a hora da troca de óleo"], "É", "óleo", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Potência é cavalo. E a força que arranca no farol?", [("Potência é cavalo.", "Potência"), ("E a força que arranca no farol?", "E")],
       ["torque", "cilindrada", "compressão"], [["Torque"], ["Cilindrada"], ["Compressão"]], "A", "[excited] Torque! Cavalo é velocidade, torque é tranco.", ["Cavalo é velocidade,", "torque é tranco"], "Cavalo", "tranco", "ih"),
    _q(4, "[whispers] Quinta, [playful] essa é das antigas.", "Por que moto dois tempos solta fumaça?", [("Por que moto dois tempos", "Por"), ("solta fumaça?", "solta")],
       ["é sempre defeito", "queima óleo junto com a gasolina", "gasolina ruim"], [["É sempre defeito"], ["Queima óleo junto"], ["Gasolina ruim"]], "B", "[excited] Queima óleo junto com a gasolina! Por isso o cheiro de mistura.", ["Por isso o cheiro", "de mistura"], "Por", "mistura", "comemora")],
    "e conta quantas cilindradas tem a sua.", ["Conte quantas", "cilindradas tem a sua"], "conta", "cilindradas"),
 11: _quiz(11, "Pneu é a única coisa que encosta no chão. E você cuida? ", [
    _q(1, "Primeira, só pra aquecer.", "De quanto em quanto tempo você confere a calibragem?", [("De quanto em quanto tempo", "De"), ("você confere a calibragem?", "você")],
       ["uma vez por ano", "de sete a quinze dias", "só quando fura"], [["Uma vez por ano"], ["A cada 7 a 15 dias"], ["Só quando fura"]], "B", "[excited] De sete a quinze dias! Pneu murcho gasta mais e deixa a moto pesada.", ["Pneu murcho gasta mais", "e deixa a moto pesada"], "Pneu", "pesada", "joinha"),
    _q(1, "Segunda, essa muita gente faz errado.", "Calibrar com o pneu frio ou quente?", [("Calibrar com o pneu", "Calibrar"), ("frio ou quente?", "frio")],
       ["frio", "quente", "tanto faz"], [["Frio"], ["Quente"], ["Tanto faz"]], "A", "[excited] Frio! Quente, o ar dilata e a leitura engana.", ["Quente, o ar dilata", "e a leitura engana"], "Quente", "engana", "soco_ar"),
    _q(2, "[playful] Terceira, essa quase ninguém sabe.", "O pneu tem data de fabricação. Onde ela fica?", [("O pneu tem data de fabricação.", "O"), ("Onde ela fica?", "Onde")],
       ["só na nota fiscal", "não tem data", "na lateral do pneu"], [["Só na nota fiscal"], ["Não tem data"], ["Na lateral do pneu"]], "C", "[excited] Na lateral do pneu! São quatro números: a semana e o ano.", ["São quatro números:", "a semana e o ano"], "São", "ano", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Pneu sem câmara também é chamado de quê?", [("Pneu sem câmara", "Pneu"), ("também é chamado de quê?", "também")],
       ["radial", "tubeless", "slick"], [["Radial"], ["Tubeless"], ["Slick"]], "B", "[excited] Tubeless! Se furar, ele segura o ar por mais tempo.", ["Se furar, ele segura", "o ar por mais tempo"], "Se", "tempo", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem manja muito.", "A moto vai ficar parada um tempão. E o pneu?", [("A moto vai ficar", "A"), ("parada um tempão. E o pneu?", "parada")],
       ["calibrar um pouco acima", "esvaziar um pouco", "não precisa de nada"], [["Calibrar acima"], ["Esvaziar um pouco"], ["Nada, deixa quieto"]], "A", "[excited] Calibrar um pouco acima! E muda a moto de lugar, pro pneu não deformar.", ["E mude a moto de lugar,", "pro pneu não deformar"], "E", "deformar", "comemora")],
    "e marca quem roda de pneu careca.", ["Marque quem roda", "de pneu careca"], "marca", "careca"),
 12: _quiz(12, "Edição corrida! Quem assiste moto na TV vai gabaritar. Será? ", [
    _q(1, "Primeira, só pra aquecer.", "Bandeira quadriculada quer dizer o quê?", [("Bandeira quadriculada", "Bandeira"), ("quer dizer o quê?", "quer")],
       ["largada", "fim da corrida", "pista molhada"], [["Largada"], ["Fim da corrida"], ["Pista molhada"]], "B", "[excited] Fim da corrida! Viu ela passando, acabou a festa.", ["Viu ela passando,", "acabou a festa"], "Viu", "festa", "joinha"),
    _q(1, "Segunda, ainda tá fácil.", "A bandeira vermelha quer dizer o quê?", [("A bandeira vermelha", "A"), ("quer dizer o quê?", "quer")],
       ["corrida interrompida", "volta mais rápida", "último colocado"], [["Corrida interrompida"], ["Volta mais rápida"], ["Último colocado"]], "A", "[excited] Corrida interrompida! Parou tudo, todo mundo pro box.", ["Parou tudo,", "todo mundo pro box"], "Parou", "box", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "Bandeira amarela no trecho. O que o piloto não pode fazer?", [("Bandeira amarela no trecho.", "Bandeira"), ("O que o piloto não pode fazer?", "O")],
       ["frear", "trocar de marcha", "ultrapassar"], [["Frear"], ["Trocar de marcha"], ["Ultrapassar"]], "C", "[excited] Ultrapassar! Amarela é perigo lá na frente.", ["Amarela é perigo", "lá na frente"], "Amarela", "perigo", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Que peça do joelho raspa no chão na curva?", [("Que peça do joelho", "Que"), ("raspa no chão na curva?", "raspa")],
       ["slider", "spoiler", "patim"], [["Slider"], ["Spoiler"], ["Patim"]], "A", "[excited] Slider! Joelho no chão, e o slider paga a conta.", ["Joelho no chão,", "e o slider paga a conta"], "Joelho", "conta", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem vive de pista.", "O quick shifter faz o quê?", [("O quick shifter", "O"), ("faz o quê?", "faz")],
       ["liga a moto sem chave", "troca marcha sem embreagem", "desliga o ABS"], [["Liga sem chave"], ["Sem embreagem"], ["Desliga o ABS"]], "B", "[excited] Troca marcha sem embreagem! Em milésimos de segundo.", ["Em milésimos", "de segundo"], "Em", "milésimos", "comemora")],
    "e conta pra qual piloto você torce.", ["Conte pra qual", "piloto você torce"], "conta", "piloto"),
 13: _quiz(13, "A corrente da sua moto tá pedindo socorro, e você nem sabe. ", [
    _q(1, "Primeira, só pra aquecer.", "O que a corrente faz na moto?", [("O que a corrente", "O"), ("faz na moto?", "faz")],
       ["segura o motor", "leva a força pra roda de trás", "liga o freio"], [["Segura o motor"], ["Leva força pra roda"], ["Liga o freio"]], "B", "[excited] Leva a força pra roda de trás! Corrente, coroa e pinhão: a relação.", ["Corrente, coroa e pinhão:", "a relação"], "Corrente", "relação", "joinha"),
    _q(1, "Segunda, essa é depois da chuva.", "Choveu muito. O que acontece com a corrente?", [("Choveu muito.", "Choveu"), ("O que acontece com a corrente?", "O")],
       ["fica mais lubrificada", "nada", "a chuva lava o lubrificante"], [["Fica mais lubrificada"], ["Nada"], ["Perde o lubrificante"]], "C", "[excited] A chuva lava o lubrificante! Depois da chuva, limpa e lubrifica.", ["Depois da chuva,", "limpe e lubrifique"], "Depois", "lubrifique", "soco_ar"),
    _q(2, "[playful] Terceira, agora começou a apertar.", "De quanto em quanto limpar e lubrificar a corrente?", [("De quanto em quanto limpar", "De"), ("e lubrificar a corrente?", "e")],
       ["de quinhentos a mil quilômetros", "só na revisão de dez mil", "uma vez por ano"], [["De 500 a 1.000 km"], ["Só na revisão de 10 mil"], ["Uma vez por ano"]], "A", "[excited] De quinhentos a mil quilômetros! Com produto próprio, nada de óleo queimado.", ["Com produto próprio,", "nada de óleo queimado"], "Com", "queimado", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Corrente apertada demais. O que pode acontecer?", [("Corrente apertada demais.", "Corrente"), ("O que pode acontecer?", "O")],
       ["a moto fica mais rápida", "gasta menos pneu", "ela pode quebrar"], [["Fica mais rápida"], ["Gasta menos pneu"], ["Pode quebrar"]], "C", "[excited] Pode quebrar! Apertada quebra, folgada pula. Vale a do manual.", ["Apertada quebra, folgada pula.", "Vale a do manual"], "Apertada", "manual", "ih"),
    _q(4, "[whispers] Quinta, [playful] só quem já trocou kit sabe.", "Coroa ou pinhão: quem gasta mais rápido?", [("Coroa ou pinhão:", "Coroa"), ("quem gasta mais rápido?", ("quem", 1))],
       ["a coroa, que é maior", "o pinhão, que é menor", "os dois igual"], [["A coroa, é maior"], ["O pinhão, é menor"], ["Os dois iguais"]], "B", "[excited] O pinhão! Ele é menor e gira mais, então gasta antes.", ["Ele é menor e gira mais,", "então gasta antes"], "Ele", "antes", "comemora")],
    "e marca quem anda com a corrente enferrujada.", ["Marque quem anda", "com a corrente enferrujada"], "marca", "enferrujada"),
 14: _quiz(14, "Coisa de moto que nem motoqueiro velho sabe. ", [
    _q(1, "Primeira, só pra aquecer.", "O mata-cachorro da moto é o quê?", [("O mata-cachorro", "O"), ("da moto é o quê?", "da")],
       ["o protetor do motor", "uma buzina alta", "um escapamento esportivo"], [["Protetor do motor"], ["Buzina alta"], ["Escapamento esportivo"]], "A", "[laughs] O protetor do motor! Nome feio, função boa: segura o tombo.", ["Nome feio, função boa:", "segura o tombo"], "Nome", "tombo", "joinha"),
    _q(1, "Segunda, ainda tá fácil.", "Na moto, a pedaleira é o quê?", [("Na moto,", "Na"), ("a pedaleira é o quê?", "a")],
       ["o pedal do freio", "onde você apoia o pé", "o descanso lateral"], [["O pedal do freio"], ["Onde apoia o pé"], ["O descanso lateral"]], "B", "[excited] Onde você apoia o pé! E a garupa também tem a dela.", ["E a garupa também", "tem a dela"], "E", "garupa", "soco_ar"),
    _q(2, "[playful] Terceira, essa é de história.", "A primeira moto a gasolina surgiu em que século?", [("A primeira moto a gasolina", "A"), ("surgiu em que século?", "surgiu")],
       ["no século dezenove", "no século vinte", "no século vinte e um"], [["Século 19"], ["Século 20"], ["Século 21"]], "A", "[excited] Século dezenove! Foi em 1885: mais velha que o seu bisavô.", ["Foi em 1885: mais velha", "que o seu bisavô"], "Foi", "bisavô", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Que tipo de moto mais vende no Brasil, há décadas?", [("Que tipo de moto mais vende", "Que"), ("no Brasil, há décadas?", "no")],
       ["esportiva", "street pequena, de 125 a 160", "custom"], [["Esportiva"], ["Street de 125 a 160"], ["Custom"]], "B", "[excited] Street pequena! É a moto do trabalho e do dia a dia.", ["É a moto do trabalho", "e do dia a dia"], "É", "trabalho", "ih"),
    _q(4, "[whispers] Quinta, [playful] só pra quem manja muito.", "Por que tem moto com dois discos de freio na frente?", [("Por que tem moto", "Por"), ("com dois discos na frente?", "com")],
       ["é só enfeite", "um é reserva", "mais freio pra moto pesada ou rápida"], [["Só enfeite"], ["Um é reserva"], ["Mais força de freio"]], "C", "[excited] Mais freio! Moto pesada ou rápida precisa de mais disco.", ["Moto pesada ou rápida", "precisa de mais disco"], "Moto", "disco", "comemora")],
    "e conta uma curiosidade que a gente não falou.", ["Conte uma curiosidade", "que a gente não falou"], "conta", "curiosidade"),
 15: _quiz(15, "Edição verdade ou mito! Seu tio te falou, mas é verdade? ", [
    _q(1, "Primeira, só pra aquecer.", "Moto andando bem não precisa de revisão. Verdade ou mito?", [("Moto andando bem", "Moto"), ("não precisa de revisão.", "não")],
       ["verdade", "mito", "só se for nova"], [["Verdade"], ["Mito"], ["Só se for nova"]], "B", "[excited] Mito! O desgaste não avisa: a revisão pega antes.", ["O desgaste não avisa:", "a revisão pega antes"], "O", "antes", "joinha"),
    _q(1, "Segunda, essa todo mundo já ouviu.", "Moto zero precisa de amaciamento. Verdade ou mito?", [("Moto zero precisa", "Moto"), ("de amaciamento.", "de")],
       ["verdade", "mito", "só moto importada"], [["Verdade"], ["Mito"], ["Só moto importada"]], "A", "[excited] Verdade! Pega leve no começo, e o motor agradece.", ["Pegue leve no começo,", "e o motor agradece"], "Pega", "agradece", "soco_ar"),
    _q(2, "[playful] Terceira, essa dá briga.", "Deixar a moto ligada parada é o melhor jeito de esquentar. Verdade ou mito?", [("Deixar a moto ligada parada", "Deixar"), ("é o melhor jeito de esquentar.", "é")],
       ["verdade", "mito", "só no inverno"], [["Verdade"], ["Mito"], ["Só no inverno"]], "B", "[excited] Mito! Liga e sai rodando leve, sem giro alto.", ["Ligue e saia rodando leve,", "sem giro alto"], "Liga", "alto", "danca"),
    _q(3, "[playful] Quarta, aqui muita gente cai.", "Toda moto precisa de água no radiador. Verdade ou mito?", [("Toda moto precisa", "Toda"), ("de água no radiador.", "de")],
       ["verdade", "só as importadas", "mito"], [["Verdade"], ["Só as importadas"], ["Mito"]], "C", "[excited] Mito! Muita moto é refrigerada a ar e nem tem radiador.", ["Muita moto é refrigerada a ar", "e nem tem radiador"], "Muita", "radiador", "ih"),
    _q(4, "[whispers] Quinta, [playful] essa derruba até mecânico.", "Óleo mais grosso protege mais o motor. Verdade ou mito?", [("Óleo mais grosso", "Óleo"), ("protege mais o motor.", "protege")],
       ["mito", "verdade", "só no verão"], [["Mito"], ["Verdade"], ["Só no verão"]], "A", "[excited] Mito! O certo é o óleo que o manual manda.", ["O certo é o óleo", "que o manual manda"], "O", "manual", "comemora")],
    "e conta o mito que seu tio jura que é verdade.", ["Conte o mito", "que seu tio jura"], "conta", "tio"),
 16: _quiz(16, "Edição Mestre! Hoje separa o raiz do curioso. ", [
    _q(1, "Primeira, só pra aquecer.", "O disco tem espessura mínima. Onde ela fica?", [("O disco tem espessura mínima.", "O"), ("Onde ela fica?", "Onde")],
       ["só no manual", "gravada no próprio disco", "não existe"], [["Só no manual"], ["Gravada no disco"], ["Não existe"]], "B", "[excited] Gravada no próprio disco! Passou do mínimo, é troca.", ["Passou do mínimo,", "é troca"], "Passou", "troca", "joinha"),
    _q(1, "Segunda, piorou.", "Luz da bateria acesa. O que a oficina vai testar?", [("Luz da bateria acesa.", "Luz"), ("O que a oficina vai testar?", "O")],
       ["regulador e alternador", "as pastilhas", "a corrente"], [["Sistema de carga"], ["Pastilhas"], ["Corrente"]], "A", "[excited] Regulador e alternador! É o sistema que carrega a bateria.", ["É o sistema", "que carrega a bateria"], "É", "carrega", "soco_ar"),
    _q(2, "[playful] Terceira, essa é de oficina.", "Pra que serve a embreagem deslizante?", [("Pra que serve", "Pra"), ("a embreagem deslizante?", "a")],
       ["trocar marcha sem o pé", "economizar gasolina", "não travar a roda de trás na reduzida"], [["Trocar marcha sem o pé"], ["Economizar gasolina"], ["Não travar a roda"]], "C", "[excited] Não travar a roda de trás! Reduziu forte, ela patina, e a roda não pula.", ["Reduziu forte, ela patina,", "e a roda não pula"], "Reduziu", "pula", "danca"),
    _q(3, "[playful] Quarta, aqui quase todo mundo cai.", "A vela saiu com a ponta preta. O que isso indica?", [("A vela saiu com a ponta preta.", "A"), ("O que isso indica?", "O")],
       ["motor perfeito", "mistura rica, sobra combustível", "falta de óleo"], [["Motor perfeito"], ["Mistura rica"], ["Falta de óleo"]], "B", "[excited] Mistura rica! Tá sobrando combustível na queima.", ["Tá sobrando combustível", "na queima"], "Tá", "combustível", "ih"),
    _q(4, "[whispers] Quinta, [playful] a última. Só pra mestre.", "O fluido de freio absorve o quê com o tempo?", [("O fluido de freio", "O"), ("absorve o quê com o tempo?", "absorve")],
       ["poeira", "gasolina", "umidade do ar"], [["Poeira"], ["Gasolina"], ["Umidade do ar"]], "C", "[excited] Umidade do ar! Por isso a troca a cada dois anos.", ["Por isso a troca", "a cada dois anos"], "Por", "anos", "comemora")],
    "e marca quem se acha mecânico.", ["Marque quem", "se acha mecânico"], "marca", "mecânico"),
})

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
# ==== lote 2 (25/12): Desafio do ronco 07 a 16. Sons conferidos na página de cada um (licença e modelo dito pelo autor). ====
_R = ["Quarto. Respeite|essa aqui."]
RONCO.update({
 7: dict(tema="Do dia a dia", falas=_ronco("Moto de trabalho, de faculdade, de todo dia! Quem anda na rua acerta essa.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] YBR 125! Liga todo dia sem reclamar."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Gixxer 150! A Suzuki de entrada, firme e econômica."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] CFMoto 450MT! Chinesa de dois cilindros, pronta pro rolê."),
        ("Quarto. [whispers] Essa passa devagar, presta atenção.", "[excited] MT-03! A antiga, de um cilindro só."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] GS 125! Clássica da Suzuki, pegando na hora.")],
        "E a sua moto, é de todo dia?"),
    NIVEIS=_niv(("rua", "YBR 125", "Um cilindro, 125 cc", ["YBR 125", "Hayabusa", "Harley Fat Boy"], 0), ("naked", "Gixxer 150", "Um cilindro, 150 cc", ["CB 1000R", "Gixxer 150", "Africa Twin"], 1),
        ("versys", "CFMoto 450MT", "Dois em linha, 450 cc", ["Fazer 250", "CFMoto 450MT", "CB 500X"], 1), ("scrambler", "MT-03", "A antiga: um cilindro, 660 cc", ["MT-03", "Ninja 400", "CB 500F"], 0),
        ("rua_azul", "Suzuki GS 125", "Um cilindro, 125 cc", ["CG 125", "YBR 125", "Suzuki GS 125"], 2)),
    SOM=[("499236", 20.0, "16HPanskaFantys_Tomas", "CC0"), ("510227", 48.0, "Singular_Estudio", "CC0"), ("881965", 30.8, "W3J", "CC BY"), ("368211", 3.5, "dycmaster", "CC BY"), ("515601", 16.8, "artesmediales", "CC0")]),
 8: dict(tema="Esportivas", falas=_ronco("Motor gritando, pista e muito giro! Hoje é só esportiva.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] R6! Seiscentas cilindradas gritando no giro."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Fireblade! Passou a mais de duzentos por hora."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] S 1000 R! A irmã pelada da superbike da BMW."),
        ("Quarto. [whispers] Respeita essa aqui.", "[excited] Panigale V4! Quatro cilindros em V, coisa de MotoGP."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] VFR 1200! Um V4 de estrada com escape esportivo.")],
        "E a sua moto, tá com o giro em dia?"),
    NIVEIS=_niv(("super_preta", "R6", "Yamaha, quatro em linha", ["R6", "Biz 125", "Shadow 750"], 0), ("super_azul", "Fireblade", "Honda, quatro em linha", ["R1", "Fireblade", "Ninja 400"], 1),
        ("naked", "S 1000 R", "BMW, quatro em linha", ["Z900", "CB 1000R", "S 1000 R"], 2), ("super_vermelha", "Panigale V4", "Ducati, quatro em V", ["Panigale V4", "S 1000 RR", "RSV4"], 0),
        ("super_laranja", "VFR 1200", "Honda, V4 de 1.200 cc", ["Hayabusa", "VFR 1200", "ZX-14"], 1)),
    SOM=[("855305", 1000.5, "bodhistone", "CC0"), ("22719", 10.0, "Erdie", "CC BY"), ("578059", 2.5, "Joe.L85", "CC0"), ("584115", 9.0, "rsn267", "CC0"), ("245449", 5.0, "VFR1200FD", "CC BY")]),
 9: dict(tema="Lendas antigas", falas=_ronco("Moto com mais idade que o seu pai! Hoje é dia das lendas.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Royal Enfield Bullet! Batida que dá pra contar no dedo."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] CZ antiga! Relíquia tcheca, pegou depois de muito capricho."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] GSX 1100! Pegou a frio, quatro cilindros dos anos oitenta."),
        ("Quarto. [whispers] Essa tem setenta anos.", "[excited] Jawa 250! Tcheca, de 1956, dois tempos."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Ural 650! Russa, boxer, com sidecar.")],
        "E a sua moto, vai virar lenda também?"),
    NIVEIS=_niv(("cb350", "Enfield Bullet", "Um cilindro, de 1970", ["Enfield Bullet", "Hayabusa", "PCX 150"], 0), ("nsu", "CZ", "Tcheca histórica", ["BSA", "CZ", "Zündapp"], 1),
        ("cb750", "GSX 1100E", "Quatro em linha, anos 80", ["Z1000", "CB 750", "GSX 1100E"], 2), ("mz", "Jawa 250", "Dois tempos, de 1956", ["Jawa 250", "MZ 250", "Vespa 150"], 0),
        ("boxer", "Ural 650", "Boxer russa, com sidecar", ["BMW R 75", "Ural 650", "Harley WLA"], 1)),
    SOM=[("159326", 0.5, "ashimda", "CC0"), ("418182", 52.3, "istudeny", "CC0"), ("54588", 7.6, "delphidebrain", "CC BY"), ("255255", 20.0, "YleArkisto", "CC BY"), ("255124", 18.0, "YleArkisto", "CC BY")]),
 10: dict(tema="Partida a frio", falas=_ronco("Manhã gelada, motor frio! Hoje é só partida. Bora ver quem reconhece.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] R 1150 GS! O boxer acordando no frio."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] XL 250! Honda de 1981, no pedal."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] CRM 250! Dois tempos acordando no pedal."),
        ("Quarto. [whispers] Essa confunde até mecânico.", "[excited] F 650 GS! A BMW feita pra terra e asfalto."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] DR-Z 400! Trilheira pegando no meio do mato.")],
        "E a sua moto, tá pegando fácil?"),
    NIVEIS=_niv(("boxer", "R 1150 GS", "Boxer, partida a frio", ["Biz 125", "R 1150 GS", "Vespa"], 1), ("scrambler", "XL 250S", "Um cilindro, de 1981", ["XL 250S", "Hayabusa", "Harley"], 0),
        ("mz", "CRM 250", "Dois tempos, 250 cc", ["XR 250", "DT 200", "CRM 250"], 2), ("f800", "F 650 GS", "BMW de terra e asfalto", ["F 650 GS", "Ténéré 660", "XRE 300"], 0),
        ("trail", "DR-Z 400", "Um cilindro, 400 cc", ["XR 400", "DR-Z 400", "KLX 450"], 1)),
    SOM=[("499235", 8.0, "16HPanskaFantys_Tomas", "CC0"), ("202809", 0.0, "bone666138", "CC0"), ("148855", 1.0, "martian", "CC BY"), ("499238", 8.6, "16HPanskaFantys_Tomas", "CC0"), ("671044", 7.6, "Flares.fr", "CC0")]),
 11: dict(tema="Scooters e cinquentinhas", falas=_ronco("Pequenas, barulhentas e cheias de personalidade! Hoje é dia de scooter e cinquentinha.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Aprilia SR 50! Italiana, pequena e invocada."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Kinetic Honda! Scooter indiana, sem marcha nenhuma."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Gilera Runner! Cinquentinha estourando no escape."),
        ("Quarto. [whispers] Essa é bem antiga, presta atenção.", "[excited] Velosolex! Bicicleta com motor, de 1969."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Derbi GPR 50! Cinquentinha com kit de corrida.")],
        "E a sua moto, ronca fino ou grosso?"),
    NIVEIS=_niv(("vespa_vermelha", "Aprilia SR 50", "Scooter italiana, 50 cc", ["Aprilia SR 50", "Gold Wing", "Fat Boy"], 0), ("vespa_azul", "Kinetic Honda", "Scooter indiana, sem câmbio", ["Lead 110", "Kinetic Honda", "Burgman"], 1),
        ("vespa_creme", "Gilera Runner", "50 cc, dois tempos", ["Biz 100", "PCX 150", "Gilera Runner"], 2), ("nsu", "Velosolex", "Ciclomotor francês, de 1969", ["Velosolex", "Mobilete", "Vespa"], 0),
        ("super_laranja", "Derbi GPR 50", "50 cc, esportiva", ["Gilera Runner", "Derbi GPR 50", "Vespa"], 1)),
    SOM=[("591372", 0.3, "dif1891", "CC0"), ("277266", 1.0, "rsn267", "CC0"), ("140384", 22.0, "lovretta", "CC0"), ("192354", 8.0, "driet", "CC BY"), ("127592", 13.0, "ahnoj", "CC0")]),
 12: dict(tema="Pegou ou não pegou?", falas=_ronco("Hoje o desafio é outro: escuta a partida e me diz se pegou ou não pegou!", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Pegou! No pedal, sem frescura."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Não pegou! Gira, gira, e nada."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Pegou! Só na sexta tentativa."),
        ("Quarto. [whispers] Essa é velhinha, hein.", "[excited] Não pegou! Moto antiga, tentou e desistiu."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Pegou e morreu! Tossiu e apagou na hora.")],
        "E a sua moto, pega de primeira?"),
    NIVEIS=_niv(("rua_preta", "Pegou", "No pedal, de primeira", ["Pegou", "Não pegou", "Pegou e morreu"], 0), ("rua_branca", "Não pegou", "Girando sem pegar", ["Pegou", "Não pegou", "Pegou e morreu"], 1),
        ("rua", "Pegou", "Na sexta tentativa", ["Pegou", "Não pegou", "Pegou e morreu"], 0), ("custom", "Não pegou", "Moto antiga, desistiu", ["Pegou", "Não pegou", "Pegou e morreu"], 1),
        ("trail", "Pegou e morreu", "Trilha, apagou na hora", ["Pegou", "Não pegou", "Pegou e morreu"], 2)),
    SOM=[("499232", 5.5, "16HPanskaFantys_Tomas", "CC0"), ("499229", 1.8, "16HPanskaFantys_Tomas", "CC0"), ("574322", 8.0, "3bagbrew", "CC0"), ("675217", 0.5, "craigsmith", "CC0"), ("450034", 122.0, "kyles", "CC0")]),
 13: dict(tema="Que corrida é essa?", falas=_ronco("Pista, terra ou arrancada? Hoje você adivinha a corrida pelo som!", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] MotoGP! Gravado na beira da pista, em Assen."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Motocross! YZ 450 voando no salto."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Arrancada! Duas Suzuki lado a lado, uma delas turbinada."),
        ("Quarto. [whispers] Essa passa voando, presta atenção.", "[excited] Corrida de pista! Motos modernas voando em Mettet, na Bélgica."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Corrida clássica! Norton de corrida, gravada em 1976.")],
        "E a sua moto, já foi pra pista?"),
    NIVEIS=_niv(("super_azul", "MotoGP", "Corrida em Assen, na Holanda", ["MotoGP", "Motocross", "Trilha"], 0), ("trail", "Motocross", "YZ 450F, na pista de terra", ["Arrancada", "Motocross", "MotoGP"], 1),
        ("super_preta", "Arrancada", "Duas Suzuki lado a lado", ["Motocross", "Rally", "Arrancada"], 2), ("super_vermelha", "Corrida de pista", "Pista de Mettet, Bélgica", ["Corrida de pista", "Arrancada", "Motocross"], 0),
        ("interceptor", "Corrida clássica", "Norton de corrida, 1976", ["MotoGP", "Corrida clássica", "Superbike"], 1)),
    SOM=[("277708", 36.0, "Nielsvdb", "CC0"), ("192399", 0.0, "madmini", "CC BY"), ("825290", 0.5, "inspire153", "CC0"), ("648839", 8.0, "voyouz", "CC0"), ("254648", 4.0, "YleArkisto", "CC BY")]),
 14: dict(tema="Europeias", falas=_ronco("Itália, Áustria, Suécia, Alemanha! Hoje o ronco tem sotaque europeu.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Husqvarna 125! Sueca de enduro, rasgando a areia."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Super Duke! A austríaca brava da KTM."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Benelli 502C! Marca italiana, de dois cilindros."),
        ("Quarto. [whispers] Respeita essa aqui.", "[excited] Moto Guzzi! V2 atravessado, com sidecar."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Schwalbe! A andorinha alemã, de cinquenta cilindradas.")],
        "E a sua moto, tem sotaque de onde?"),
    NIVEIS=_niv(("trail", "Husqvarna 125", "Sueca, enduro de 1991", ["Husqvarna 125", "Biz 125", "Fat Boy"], 0), ("naked", "Super Duke", "KTM, dois em V", ["CB 650R", "Super Duke", "Z900"], 1),
        ("custom", "Benelli 502C", "Dois em linha, 500 cc", ["Rebel 500", "Vulcan S", "Benelli 502C"], 2), ("speed", "Moto Guzzi", "V2 transversal, 950 cc", ["Moto Guzzi", "BMW R 75", "Ural 650"], 0),
        ("vespa_creme", "Schwalbe", "Alemã oriental, 50 cc", ["Lambretta", "Schwalbe", "Puch Maxi"], 1)),
    SOM=[("254647", 14.0, "YleArkisto", "CC BY"), ("660686", 10.0, "RandomRecord19", "CC BY"), ("737778", 4.0, "Vrymaa", "CC0"), ("254224", 0.5, "YleArkisto", "CC BY"), ("488695", 5.0, "BockelSound", "CC BY")]),
 15: dict(tema="Americanas", falas=_ronco("Batidão grosso, cromo e estrada! Hoje é dia de moto americana.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] Heritage Softail! Harley clássica, batida lenta."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] Sportster! Gravada em cima da moto, na estrada."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] Victory Vision! Americana rara, de 2014."),
        ("Quarto. [whispers] Respeita essa aqui.", "[excited] Shovelhead! O motor Harley dos anos setenta."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Harley de arrancada a nitro! Isso nem é ronco, é trovão.")],
        "E a sua moto, tem alma de estrada?"),
    NIVEIS=_niv(("touring", "Heritage Softail", "Harley FLSTC, V2", ["Heritage Softail", "Biz 125", "Vespa"], 0), ("speed", "Sportster", "Harley, V2 a 45 graus", ["Shadow 750", "Sportster", "Boulevard"], 1),
        ("rocket", "Victory Vision", "V2 de 1.700 cc, de 2014", ["Gold Wing", "Road Glide", "Victory Vision"], 2), ("chopper", "Shovelhead", "Harley, motor Shovelhead", ["Shovelhead", "Panhead", "Evolution"], 0),
        ("custom", "Harley a nitro", "V2 de arrancada, a nitro", ["Hayabusa turbo", "Harley a nitro", "Top Fuel V8"], 1)),
    SOM=[("178111", 0.3, "garysanford", "CC BY"), ("743981", 46.0, "BranCorvus", "CC0"), ("632631", 2.5, "reg7783", "CC0"), ("185077", 95.0, "klankbeeld", "CC BY"), ("166101", 10.0, "Ears68", "CC0")]),
 16: dict(tema="Quantas cilindradas?", falas=_ronco("Hoje é cilindrada! Pelo som, adivinha o tamanho do motor.", [
        ("Primeiro, só pra aquecer. Escuta esse.", "[excited] 125 cilindradas! Yamaha de 1975, pequenininha."),
        ("[playful] Segundo. Fecha o olho e sente.", "[excited] 250 cilindradas! Honda CRF, gravada de cima da moto."),
        ("[playful] Agora o bicho pega. Terceiro!", "[excited] 600 cilindradas! Honda CBF, trocando marcha na estrada."),
        ("Quarto. [whispers] Essa confunde até mecânico.", "[excited] 650 cilindradas! Royal Enfield, dois cilindros com cara de café racer."),
        ("[playful] Último. Se você acertar esse, eu tiro o capacete pra você.", "[excited] Mil cilindradas! Suzuki esportiva passando no limitador.")],
        "E a sua moto, tem quantas cilindradas?"),
    NIVEIS=_niv(("rua_azul", "125 cc", "Yamaha, gravada em 1975", ["125 cc", "600 cc", "1.300 cc"], 0), ("trail", "250 cc", "Honda CRF 250", ["50 cc", "1.000 cc", "250 cc"], 2),
        ("naked", "600 cc", "Honda CBF 600", ["150 cc", "600 cc", "1.800 cc"], 1), ("interceptor", "650 cc", "Royal Enfield Continental", ["650 cc", "300 cc", "1.200 cc"], 0),
        ("super_azul", "1.000 cc", "Suzuki esportiva de pista", ["600 cc", "1.000 cc", "400 cc"], 1)),
    SOM=[("256051", 24.0, "YleArkisto", "CC BY"), ("361407", 8.0, "richwise", "CC0"), ("449441", 2.5, "What4candles", "CC0"), ("825378", 9.5, "sementesonora", "CC0"), ("361403", 2.0, "richwise", "CC0")]),
})
LEGENDA.update({
 7: [["Moto de trabalho,|de faculdade,", "de todo dia!", "Quem anda na rua|acerta essa."] + _A, _E, ["2:", "Liga todo dia|sem reclamar."], _S, ["2:", "A Suzuki de entrada,|firme e econômica."], _T, ["2:", "Chinesa de dois cilindros,|pronta pro rolê."],
     ["Quarto. Essa passa|devagar, preste atenção."], ["1:", "A antiga,|de um cilindro só."], _U, ["2:", "Clássica da Suzuki,|pegando na hora."] + _V, ["4:", "é de todo dia?"] + _F],
 8: [["Motor gritando, pista|e muito giro!", "Hoje é só esportiva."] + _A, _E, ["1:", "Seiscentas cilindradas|gritando no giro."], _S, ["1:", "Passou a mais|de duzentos por hora."], _T, ["3:", "A irmã pelada|da superbike da BMW."],
     _R, ["2:", "Quatro cilindros em V,|coisa de MotoGP."], _U, ["2:", "Um V4 de estrada|com escape esportivo."] + _V, ["4:", "tá com o giro em dia?"] + _F],
 9: [["Moto com mais idade|que o seu pai!", "Hoje é dia das lendas."] + _A, _E, ["3:", "Batida que dá|pra contar no dedo."], _S, ["2:", "Relíquia tcheca, pegou|depois de muito capricho."], _T, ["2:", "Pegou a frio,", "quatro cilindros|dos anos oitenta."],
     ["Quarto. Essa tem|setenta anos."], ["2:", "Tcheca, de 1956,|dois tempos."], _U, ["2:", "Russa, boxer,|com sidecar."] + _V, ["4:", "vai virar lenda também?"] + _F],
 10: [["Manhã gelada,|motor frio!", "Hoje é só partida.", "Bora ver|quem reconhece."] + _A, _E, ["3:", "O boxer|acordando no frio."], _S, ["2:", "Honda de 1981,|no pedal."], _T, ["2:", "Dois tempos|acordando no pedal."],
     ["Quarto. Essa confunde|até mecânico."], ["3:", "A BMW feita|pra terra e asfalto."], _U, ["2:", "Trilheira pegando|no meio do mato."] + _V, ["4:", "tá pegando fácil?"] + _F],
 11: [["Pequenas, barulhentas", "e cheias|de personalidade!", "Hoje é dia de scooter|e cinquentinha."] + _A, _E, ["3:", "Italiana, pequena|e invocada."], _S, ["2:", "Scooter indiana,|sem marcha nenhuma."], _T, ["2:", "Cinquentinha estourando|no escape."],
     ["Quarto. Essa é bem|antiga, preste atenção."], ["1:", "Bicicleta com motor,|de 1969."], _U, ["3:", "Cinquentinha|com kit de corrida."] + _V, ["4:", "ronca fino ou grosso?"] + _F],
 12: [["Hoje o desafio|é outro:", "escute a partida", "e me diga se pegou|ou não pegou!"] + _A, _E, ["1:", "No pedal,|sem frescura."], _S, ["2:", "Gira, gira, e nada."], _T, ["1:", "Só na sexta tentativa."],
     ["Quarto. Essa|é velhinha, hein."], ["2:", "Moto antiga,|tentou e desistiu."], _U, ["3:", "Tossiu e apagou|na hora."] + _V, ["4:", "pega de primeira?"] + _F],
 13: [["Pista, terra|ou arrancada?", "Hoje você adivinha|a corrida pelo som!"] + _A, _E, ["1:", "Gravado na beira|da pista, em Assen."], _S, ["1:", "YZ 450|voando no salto."], _T, ["1:", "Duas Suzuki lado a lado,|uma delas turbinada."],
     ["Quarto. Essa passa|voando, preste atenção."], ["3:", "Motos modernas voando|em Mettet, na Bélgica."], _U, ["2:", "Norton de corrida,|gravada em 1976."] + _V, ["4:", "já foi pra pista?"] + _F],
 14: [["Itália, Áustria,|Suécia, Alemanha!", "Hoje o ronco tem|sotaque europeu."] + _A, _E, ["2:", "Sueca de enduro,|rasgando a areia."], _S, ["2:", "A austríaca brava|da KTM."], _T, ["2:", "Marca italiana,|de dois cilindros."],
     _R, ["2:", "V2 atravessado,|com sidecar."], _U, ["1:", "A andorinha alemã,|de cinquenta cilindradas."] + _V, ["4:", "tem sotaque de onde?"] + _F],
 15: [["Batidão grosso,|cromo e estrada!", "Hoje é dia|de moto americana."] + _A, _E, ["2:", "Harley clássica,|batida lenta."], _S, ["1:", "Gravada em cima|da moto, na estrada."], _T, ["2:", "Americana rara,|de 2014."],
     _R, ["1:", "O motor Harley|dos anos setenta."], _U, ["5:", "Isso nem é ronco,|é trovão."] + _V, ["4:", "tem alma de estrada?"] + _F],
 16: [["Hoje é cilindrada!", "Pelo som, adivinhe|o tamanho do motor."] + _A, _E, ["2:", "Yamaha de 1975,|pequenininha."], _S, ["2:", "Honda CRF, gravada|de cima da moto."], _T, ["2:", "Honda CBF, trocando|marcha na estrada."],
     ["Quarto. Essa confunde|até mecânico."], ["2:", "Royal Enfield,|dois cilindros", "com cara|de café racer."], _U, ["2:", "Suzuki esportiva|passando no limitador."] + _V, ["4:", "tem quantas cilindradas?"] + _F]})
_TROCA = {"conte": "conta", "aumente": "aumenta", "escute": "escuta", "feche": "fecha", "sinta": "sente", "preste": "presta", "respeite": "respeita", "adivinhe": "adivinha", "diga": "diz"}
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
       ("XSR 700", "X S R setecentos"), ("MT-09", "M T zero nove"), ("CB 750", "C B setecentos e cinquenta"), ("Interceptor 650", "Interceptor seiscentos e cinquenta"), ("CB 350", "C B trezentos e cinquenta"), ("Ténéré 250", "Ténéré duzentos e cinquenta"), ("Versys 650", "Versys seiscentos e cinquenta"), ("F 800 GS", "F oitocentos G S"), ("O cc da", "O cê cê da"), ("RPM", "erre pê eme"), ("de 125 a 160", "de cento e vinte e cinco a cento e sessenta"), ("1885", "mil oitocentos e oitenta e cinco"), ("na TV", "na tevê"),
       ("YBR 125", "Y B R cento e vinte e cinco"), ("Gixxer 150", "Gíxer cento e cinquenta"), ("CB 400", "C B quatrocentos"), ("MT-03", "M T zero três"), ("GS 125", "G S cento e vinte e cinco"),
       ("VFR 1200", "V F R mil e duzentos"), ("Panigale V4", "Panigale V quatro"), ("Um V4", "Um V quatro"), ("Harley XLCH", "Harley X L C H"), ("de 1974", "de mil novecentos e setenta e quatro"), ("GSX 1100", "G S X mil e cem"),
       ("Jawa 250", "Iáva duzentos e cinquenta"), ("de 1956", "de mil novecentos e cinquenta e seis"), ("Ural 650", "Ural seiscentos e cinquenta"), ("R 1150 GS", "R mil cento e cinquenta G S"), ("XL 250", "X L duzentos e cinquenta"),
       ("de 1981", "de mil novecentos e oitenta e um"), ("CRM 250", "C R M duzentos e cinquenta"), ("F 650 GS", "F seiscentos e cinquenta G S"), ("DR-Z 400", "D R Z quatrocentos"), ("de 1969", "de mil novecentos e sessenta e nove"),
       ("Derbi GPR 50", "Derbi G P R cinquenta"), ("YZ 450", "Y Z quatrocentos e cinquenta"), ("GSX 1300", "G S X mil e trezentos"), ("Hornet 600", "Hornet seiscentos"), ("em 1976", "em mil novecentos e setenta e seis"),
       ("Monster 696", "Monster seiscentos e noventa e seis"), ("Benelli 502C", "Benelli quinhentos e dois C"), ("V2", "V dois"), ("KTM", "K T M"), ("de 2014", "de dois mil e catorze"), ("125 cilindradas", "cento e vinte e cinco cilindradas"),
       ("250 cilindradas", "duzentas e cinquenta cilindradas"), ("600 cilindradas", "seiscentas cilindradas"), ("650 cilindradas", "seiscentas e cinquenta cilindradas"), ("de 1975", "de mil novecentos e setenta e cinco"), ("YZ de", "Y Z de"),
       ("CFMoto 450MT", "CF Moto quatrocentos e cinquenta M T"), ("R6", "R seis"), ("S 1000 R", "S mil R"), ("da BMW", "da bê eme dáblio"), ("CZ antiga", "Tchê Zê antiga"), ("SR 50", "S R cinquenta"), ("Husqvarna 125", "Husqvarna cento e vinte e cinco"), ("Schwalbe", "Chválbe"), ("Honda CRF", "Honda C R F"), ("Honda CBF", "Honda C B F"),
       ("MinhaMoto", "Minha Moto")]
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
