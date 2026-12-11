from jkit import *
C='J01'
DOC=deriv('07-documentos.png',1290,'j01-docs-licenciamento.png')
S={3:('fixo-r9-d1-ajustar.png','inteira, cabeçalho limpo, fim após Pneus'),4:('fixo-23-registrar-ff.png','folha preenchida, fundo sem cor'),5:(DOC,'rolagem a partir do licenciamento/IPVA'),6:('der-j/fixo-j01-garagem.png','rolagem y=530 fixa: motos, Suas motos e ações')}
for n in range(1,7):
    im=L(C,n); ex=[]
    if n in S: im,bb=tela(im,S[n][0]); ex=[pad(bb)]; uso(C,n,S[n][0].split('/')[-1] if not S[n][0].startswith('der') else ('01-garagem' if 'garagem' in S[n][0] else '07-documentos'),S[n][1])
    im=acabamento(im,ex,logo=(n==6)); salvar(im,C,n)
