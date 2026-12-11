"""Carrosséis J sem peça especial: só telas reais + acabamento. Rodada 2: telas da Titan, sem repetir tela no carrossel."""
import sys
from jkit import *
def V(rol,y,nome,orig,desc): return (deriv(rol,y,nome),orig,desc)
SPEC={
 'J03':{3:'fixo-r8-docs.png',4:'fixo-h7-1100.png',5:'fixo-r9-lista-motor.png',6:'14-carteirinha.png'},
 'J06':{3:'14-carteirinha.png',4:[('r4-hist-ed3.png',(0,0,540,1350)),('fixo-r8-manut-cat.png',(540,0,1080,1350))],5:'15-notificacoes.png'},
 'J07':{3:'fixo-r8-saude-odo.png',4:'fixo-r9-reg-oleo-ff.png',5:'fixo-r9-lista-iniciar-ff.png',6:'08-moto-especificacoes.png'},
 'J08':{3:'32-chegando-a-hora.png',4:'rol-06-historico-3100.png',5:'01-garagem.png'},
 'J09':{3:'09-resumo-mes.png',4:'HIST_ANTIGO',5:'fixo-r8-cuidados.png',6:'x7e-sistema-motor.png'},
 'J10':{3:'10-lista-revisao.png',4:'fixo-t3-reg-pastilhas-ff.png',5:'fixo-r9-lista-iniciar-ff.png'},
}
PULAR={'J09':[1]}   # feito à mão em jesp.py
def card(C,n,total):
    im=L(C,n); ex=[]; t=SPEC[C].get(n)
    if t=='HIST_ANTIGO':
        d=deriv('06-historico.png',4980,'j09-historico-marco-out25.png'); im,bb=tela(im,d); ex.append(pad(bb)); uso(C,n,'06-historico','rolagem: março 2026 a outubro 2025')
        return acabamento(im,ex,logo=(n==total))
    if t=='MEDIA':
        d='der-j/fixo-j07-uso-media.png'; im,bb=tela(im,d); ex.append(pad(bb)); uso(C,n,'04-uso-km','rolagem: média informada, lembrete e km por mês')
        return acabamento(im,ex,logo=(n==total))
    if t=='SAUDE_INFO':
        d=deriv('02-saude.png',4650,'j06-saude-informacoes.png'); im,bb=tela(im,d); ex.append(pad(bb)); uso(C,n,'02-saude','rolagem y=4650 (Informações da moto: plano, uso, fontes)')
        return acabamento(im,ex,logo=(n==total))
    if t=='ITENS':
        d=deriv('10-lista-revisao.png',3700,'j03-lista-itens-da-revisao.png'); im,bb=tela(im,d); ex.append(pad(bb)); uso(C,n,'10-lista-revisao','rolagem: pneus e Itens da revisão')
        return acabamento(im,ex,logo=(n==total))
    if isinstance(t,str): t=[(t,None)]
    for nome,box in (t or []):
        if nome=='PLANO':
            d=deriv('03-manutencao.png',2400,'j06-manut-inspecionar-por-tempo.png'); im,bb=tela(im,d,box); ex.append(pad(bb)); uso(C,n,'03-manutencao','rolagem: Inspecionar e Por tempo'); continue
        im,bb=tela(im,nome,box); ex.append(pad(bb))
        FX={'der-j/fixo-j08-uso-proj.png':('04-uso-km','rolagem y=530 fixa: ritmo e projeção')}
        if nome in FX: uso(C,n,*FX[nome])
        else: uso(C,n,nome,'inteira')
    return acabamento(im,ex,logo=(n==total))
if __name__=='__main__':
    for C in (sys.argv[1:] or SPEC):
        tot=len([f for f in os.listdir(f'{ORIG}/{C}') if f.endswith('.jpg')])
        for n in range(1,tot+1):
            if n in PULAR.get(C,[]): continue
            salvar(card(C,n,tot),C,n)
