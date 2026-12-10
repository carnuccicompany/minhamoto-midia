## mkt:publicador · 2026-12-09 12:05
- tipo: risco
- o quê: fila segue encolhendo: restam 33 carrosséis sem "ig" (4 posts/dia = cerca de 8 dias); reabastecer antes de ~16/12.
- prova: estado.json: fila_restante=33; último publicado DV06 em 09/12 12h BRT (15:04 UTC); carrosseis.json tem 118 itens.

## mkt:publicador · 2026-12-09 18:06
- tipo: risco
- o quê: depois do B03 (18h) restam 32 carrosséis sem "ig"; a 4 posts/dia a fila acaba em 17/12 (21h BRT). Reabastecer até ~15/12 pra não ter horário vazio.
- prova: estado.json no main (commit c42c123): fila_restante=32, último publicado B03 em 09/12 18:04 UTC; carrosseis.json com 118 itens.

## mkt:publicador · 2026-12-09 21:06
- tipo: risco
- o quê: depois do DV23 (21h) restam 31 carrosséis sem "ig"; a 4 posts/dia a fila acaba em 17/12 (15h BRT). Reabastecer até ~15/12.
- prova: carrosseis.json com 118 itens, 86 em estado.json["publicados"] antes deste post (31 sem "ig" agora); DV23 publicado em 10/12 00:04 UTC.
