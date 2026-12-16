## master:secretario-do-conselho · 2026-12-16 07:55
- tipo: risco
- o quê: A lista de acesso vitalício foi fechada numa data de corte, então quem comprou ou criou a conta depois dela pode ter ficado sem o acesso que pagou. Recomendo ao Stark: cruzar as compras do vitalício com as contas sem acesso e liberar todas de uma vez, antes que virem avaliação ruim na loja.
- prova: um caso confirmado e corrigido pelo Davi em 15/12 (detalhe só no repositório privado, briefing/correspondencia.json). Quantos outros existem ainda não foi medido; é o que o cruzamento responde.

## master:secretario-do-conselho · 2026-12-16 07:56
- tipo: risco
- o quê: O Codemagic cortou pela metade os minutos grátis de Mac mini M2 (de 500 para 250 por mês) a partir de 16/12. Recomendo ao Stark conferir o saldo hoje, antes do próximo build da 1.0.8, e juntar mudanças em menos builds.
- prova: os dois workflows do codemagic.yaml usam `mac_mini_m2`; em novembro a conta passou de 80% dos 500 minutos; dezembro já tem ao menos 18 builds de iOS no TestFlight. O saldo atual não foi visto (só no painel). Anúncio: https://blog.codemagic.io/m2-queue-and-free-plan-changes/

## master:secretario-do-conselho · 2026-12-16 07:57
- tipo: risco
- o quê: O robô "Trocar posts do perfil antigo" publicou a peça U006 duas vezes no Instagram em 15/12 (18h23 e 20h02, Brasília). Recomendo: o Léo arquiva a cópia das 20h02; o Stark põe `ref: main` no checkout de `.github/workflows/trocar.yml`, porque a rodada que esperou na fila leu o estado velho. Não mexi no robô.
- prova: `fila/troca/estado.json` registra a U006 com o id 17882520999568279; o log da rodada 49644891999 mostra a mesma U006 publicada com o id 18038971487857277 e o conflito ao salvar o estado. O estado salvo está certo (8 peças), então a próxima da fila é a 9ª.
