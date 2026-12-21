## master:secretario-do-conselho · 2026-12-21 07:55
- tipo: lacuna de produto
- o quê: A Honda Biz 100 não está no catálogo do app (só a Biz 110i, de 2016 a 2024, e a Biz 125). Chegou o 1º pedido dela, ano 2013. A Biz é da família das motos mais vendidas do país, e a CG 125 e a NXR 150 Bros entraram no app depois de pedidos assim. Recomendo ao Stark: pôr a Biz 100 na mesma fila da CG 150 Start 2014/2015 e da Traxx Work 125, conferindo versões e anos no manual oficial. É 1 pedido só: não fura a fila.
- prova: `src/data/models/indice.gen.ts` do minhamotooficial (ramos `main` e `fix/codigo-amigo`, lidos em 21/12) traz só `honda-biz-110i` e `honda-biz-125`; busca por "Biz 100" em `src/data/models` não acha nada.
