"""Etapa D: monta final/_plano.json a partir das telas atuais (_telas), do banco agrupado (clusters_banco.json)
e das regras do checar2. Mantém o que já está ok; troca só o excesso, por tipo livre da mesma página."""
import glob, os, re, json, collections, itertools
import numpy as np
from PIL import Image
import checar2 as C
F='/home/claude/refazer/final'; P='/tmp/banco_prev'
gs=json.load(open('clusters_banco.json'))
cl_of={}; 
for i,g in enumerate(gs):
    for n in g: cl_of[n]=i
cand=[]
for n in cl_of:
    p=f'{P}/{n}.png'; im=Image.open(p); vi,vt=C.assinaturas(im); cand.append(dict(n=n,vi=vi,vt=vt,p=p,ruim=bool(C.defeitos(im))))
def sim(a,b):
    si=float(a['vi']@b['vi']); st=float(a['vt']@b['vt']) if a['vt'] is not None and b['vt'] is not None else si
    return si,st
def pagina(n):
    n=n.replace('rol:','')
    reg=[('historico',r'06|hist|r4-hist|bk-hist|j-exportar|j-importar'),('manut',r'^03|manut|32-|27-|28-|21-|29|34|item|e4[01]|aberto|tempo|bk-marco|bk-emblema|bk-pino|lubrificar|ajustar|limpar|trocar|e35|dv-tempo|d1-tempo|e42'),
         ('registro',r'reg|jafiz|30-item|22-|23-|e3[678]|q-reg'),('saude',r'02|saude|sistema|31-|k-completar|d1-saude'),('uso',r'04-|uso|k-uso'),
         ('docs',r'07|doc|venc|14-|carteir|crlv'),('comb',r'05|comb|abast|24-|posto|26-|33-|^c-'),('lista',r'10-|lista|revis'),
         ('conheca',r'13|conheca|08-|ficha|especif'),('cuidados',r'11|cuidad'),('sinais',r'12|sinais'),('garagem',r'01|garag|adicionar|versao|t3-adicionar'),
         ('fontes',r'25|fontes'),('resumo',r'09|resumo'),('perfil',r'15|16|perfil|notif')]
    for k,rx in reg:
        if re.search(rx,n): return k
    return 'outro'
AFIM={'historico':['registro','resumo'],'manut':['lista','saude','registro'],'registro':['historico','manut'],'saude':['manut','uso'],
      'uso':['resumo','saude'],'comb':['resumo'],'docs':['garagem','perfil'],'lista':['manut','conheca'],'conheca':['cuidados','fontes','sinais'],
      'cuidados':['conheca','sinais'],'sinais':['cuidados','conheca'],'garagem':['perfil','docs'],'fontes':['conheca','lista'],'resumo':['uso','comb'],'perfil':['garagem','docs'],'outro':[]}
# cards atuais
cards=[]
for p in sorted(glob.glob(F+'/_telas/*.png')):
    m=re.match(r'([A-Z]{1,2}\d\d)-(\d\d)(?:-(\d+))?\.png$',os.path.basename(p)); ID,card,k=m.group(1),int(m.group(2)),int(m.group(3) or 0)
    im=Image.open(p); vi,vt=C.assinaturas(im); x=dict(id=ID,card=card,k=k,p=p,vi=vi,vt=vt)
    best=max(cand,key=lambda c:max(sim(x,c))); s=max(sim(x,best))
    x['cl']=cl_of[best['n']] if s>=0.90 else f"custom:{ID}-{card}-{k}"
    x['pag']=pagina(best['n']) if s>=0.80 else 'outro'; x['ref']=best['n']; x['s']=round(s,3)
    cards.append(x)
fam=lambda i:'DV' if i.startswith('DV') else i[0]; num=lambda i:int(re.sub(r'\D','',i))
def unidade(ID): return 'MARCAS' if ID.startswith('M') else ID
# prioridade de quem fica: M (série) > S > G > J > E > DV, e dentro, ordem do ID
pri={'M':0,'S':1,'G':2,'J':3,'E':4,'D':5}
uso=collections.defaultdict(list)
for x in cards:
    if x['id'].startswith('M') and x['id']!='M01': continue
    uso[x['cl']].append(x)
trocar=[]
for cl,l in uso.items():
    l.sort(key=lambda x:(pri[x['id'][0]],num(x['id']),x['card']))
    ficam=[]; vistos=set()
    for x in l:
        u=unidade(x['id'])
        viz=any(fam(y['id'])==fam(x['id']) and abs(num(y['id'])-num(x['id']))==1 and not y['id'].startswith('M') for y in ficam)
        if (u in vistos) or len({unidade(y['id']) for y in ficam})>=2 or viz:
            trocar.append(x)
        else: ficam.append(x); vistos.add(u)
    uso[cl]=ficam
# séries de marcas usam o cluster como 1: se M01 ficou num cluster, ele conta
ocupado=collections.defaultdict(list)
for cl,l in uso.items():
    for x in l: ocupado[cl].append(x['id'])
def livre(cl,ID,card):
    ids=ocupado.get(cl,[])
    if len({unidade(i) for i in ids})>=2: return False
    if unidade(ID) in {unidade(i) for i in ids}: return False
    if any(fam(i)==fam(ID) and abs(num(i)-num(ID))==1 for i in ids if not i.startswith('M')): return False
    return True
sem_cel=collections.Counter()
plano=collections.defaultdict(dict)
for x in cards:
    if x['id'].startswith('M') and x['id']!='M01': continue
    plano[x['id']][str(x['card'])+(f"-{x['k']}" if x['k'] else '')]=dict(acao='manter',tipo=x['ref'],pagina=x['pag'],previa=[x['p']])
pend=[]
for x in sorted(trocar,key=lambda x:(pri[x['id'][0]]*-1,num(x['id']))):
    key=str(x['card'])+(f"-{x['k']}" if x['k'] else '')
    escolha=None
    for pg in [x['pag']]+AFIM.get(x['pag'],[]):
        ruins={x['n'] for x in cand if x['ruim']}
        ops=[i for i,g in enumerate(gs) if livre(i,x['id'],x['card']) and pagina(g[0])==pg and g[0] not in ruins]
        # prefere tela inteira (não janela de rolagem) e tipos nunca usados
        ops.sort(key=lambda i:(len(ocupado.get(i,[])), gs[i][0].startswith('rol:')))
        if ops: escolha=ops[0]; break
    if escolha is None:
        if sem_cel[x['id']]==0:
            sem_cel[x['id']]+=1; plano[x['id']][key]=dict(acao='sem_celular',antes=x['ref'],pagina=x['pag'],previa=[]); continue
        pend.append((x['id'],key)); plano[x['id']][key]=dict(acao='manual',antes=x['ref'],pagina=x['pag'],previa=[x['p']]); continue
    ocupado[escolha].append(x['id'])
    alts=[n for n in gs[escolha]]
    plano[x['id']][key]=dict(acao='trocar',antes=x['ref'],tipo=alts[0],mesmo_tipo=alts[1:4],pagina=pagina(alts[0]),previa=[f'{P}/{alts[0]}.png'])
json.dump(plano,open(F+'/_plano.json','w'),ensure_ascii=False,indent=1)
c=collections.Counter(v['acao'] for d in plano.values() for v in d.values())
print('cards no plano',sum(c.values()),dict(c)); print('manual:',pend)

# ---- passo 2: conferência direta por imagem até o plano ficar limpo ----
def item(ID,key,src):
    im=Image.open(src); vi,vt=C.assinaturas(im); cn,_,kk=key.partition('-')
    return dict(id=ID,card=int(cn),k=int(kk or 0),arq=src,vi=vi,vt=vt,im=im,key=key)
def todos():
    its=[]
    for ID,d in plano.items():
        for key,c in d.items():
            for s in c['previa']: its.append(item(ID,key,s))
    for p in sorted(glob.glob(F+'/_telas/M*.png')):
        m=re.match(r'(M\d\d)-(\d\d)',os.path.basename(p))
        if m.group(1)!='M01': its.append(item(m.group(1),str(int(m.group(2))),p))
    return its
def parecido(a,b):
    si,st=sim(a,b); return si>=C.LIM_INT or st>=C.LIM_TOPO
def ok_cand(cv,ID,key,its):
    unid=set()
    for y in its:
        if y['id']==ID and y['key']==key: continue
        if y['id']==ID:
            si,st=sim(cv,y)
            if si>=C.LIM_CAR or st>=C.LIM_TOPO: return False
            continue
        if parecido(cv,y):
            if fam(y['id'])==fam(ID) and abs(num(y['id'])-num(ID))==1 and not y['id'].startswith('M'): return False
            unid.add(unidade(y['id']))
    return len(unid)<=1
for it_ in range(25):
    its=todos(); rel=C.analisar(its,com_defeitos=False)
    alvo=set()
    for g in rel['grupos_3mais']:
        mem=[]
        for r in g:
            m=re.match(r'([A-Z]{1,2}\d\d) c(\d+)(?:-(\d+))?',r); mem.append((m.group(1),m.group(2)+(f"-{m.group(3)}" if m.group(3) else '')))
        mem.sort(key=lambda t:(pri[t[0][0]],num(t[0])))
        un=[]; 
        for ID,key in mem:
            if unidade(ID) not in un and len(un)<2: un.append(unidade(ID)); continue
            if not ID.startswith('M'): alvo.add((ID,key))
    for v in rel['vizinhos']+rel['dentro']:
        m=re.match(r'([A-Z]{1,2}\d\d) c(\d+)(?:-(\d+))?',v[1]); alvo.add((m.group(1),m.group(2)+(f"-{m.group(3)}" if m.group(3) else '')))
    if not alvo: break
    for ID,key in sorted(alvo):
        c=plano[ID][key]; pg=c.get('pagina','outro'); its=todos(); feito=False
        for pgn in [pg]+AFIM.get(pg,[]):
            for g in sorted(gs,key=lambda g:g[0].startswith('rol:')):
                if pagina(g[0])!=pgn: continue
                for n in g:
                    cv=dict(cand[[x['n'] for x in cand].index(n)])
                    if not cv['ruim'] and ok_cand(cv,ID,key,its):
                        plano[ID][key]=dict(acao='trocar',antes=c.get('antes',c.get('tipo')),tipo=n,pagina=pgn,previa=[cv['p']]); feito=True; break
                if feito: break
            if feito: break
        if not feito:
            ja=sum(1 for v in plano[ID].values() if v['acao']=='sem_celular')
            plano[ID][key]=dict(acao='sem_celular' if ja==0 else 'manual',antes=c.get('antes',c.get('tipo')),pagina=pg,previa=[] if ja==0 else c['previa'])
    print('iteração',it_,'ajustados',len(alvo))
# alternativas pré-checadas (cada uma vale sozinha contra o plano atual) pra quem aplica escolher a que casa com o texto
its=todos()
for ID,d in plano.items():
    for key,c in d.items():
        if c['acao'] not in ('trocar','sem_celular'): continue
        pg=c.get('pagina','outro'); alts=[]
        for pgn in [pg]+AFIM.get(pg,[])+['manut','historico','lista','conheca','cuidados','sinais','docs','comb','uso','resumo','saude','garagem','perfil','registro','fontes']:
            for g in gs:
                if pagina(g[0])!=pgn: continue
                n=g[0]
                if n==c.get('tipo') or n in alts: continue
                cv=cand[[x['n'] for x in cand].index(n)]
                if not cv['ruim'] and ok_cand(cv,ID,key,its): alts.append(n)
                if len(alts)>=8: break
            if len(alts)>=8: break
        c['alternativas']=alts
# defeitos de mockup nos que ficam
for x in todos():
    if x['id'].startswith('M') and x['id']!='M01': continue
    c=plano[x['id']][x['key']]
    if c['acao']=='manter':
        d=C.defeitos(x['im'])
        if d: c['corrigir']=d
json.dump(plano,open(F+'/_plano.json','w'),ensure_ascii=False,indent=1)
c=collections.Counter(v['acao'] for d in plano.values() for v in d.values())
print('FINAL',dict(c),'| corrigir mockup',sum(1 for d in plano.values() for v in d.values() if v.get('corrigir')))
