from sgkit import *
tema('G01',{
 1:dict(zonas=[(50,355,820,480),(55,1205,710,1270)]),
 2:dict(zonas=[(55,333,695,470)]),
 3:dict(tela='fixo-e37-registrar-corrente-lt.png',bbox=(288,510,791,1349),tracos=[((224,186,855,277),{})]),
 4:dict(tela='der-j/fixo-g01-manut-estrada.png',textos=[((50,338,500,420),'18.400 km','29.800 km',{}),
        ((50,725,540,830),'5.600 km','200 km',{}),((50,900,420,960),'dos 24.000 km.','dos 30.000 km.',dict(weight=600))],
        tracos=[((55,735,440,830),dict(n=2))]),
 5:dict(tela=SA('04-uso-km.png'),textos=[((200,60,880,120),'Antes dos 24.000 km...','Antes dos 30.000 km...',dict(weight=400,alinha='centro')),
        ((60,150,1020,235),'O que ficou pendente aos 18.000?','O que ainda está pendente?',dict(alinha='centro',vert='base'))],
        tracos=[((60,150,1020,240),dict(n=1,escuro=True))]),
 6:dict(zonas=[(140,600,940,712)]),
})
