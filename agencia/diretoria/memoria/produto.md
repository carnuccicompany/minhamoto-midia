# Memória do setor: produto

Pesquisas e aprendizados que valem guardar. Uma entrada por achado: data, achado, fonte (link), o que fazer com isso. Não repita pesquisa que já está aqui; atualize a entrada.

## Lista pro Davi (em ordem de impacto) · atualizada 20/11/2026
Obs.: nada aqui mexe em código; é proposta pro Davi decidir. Decisão de 19/11 vale: correção do Android só depois da build de 23/11.
1. **SDK AppsFlyer + eventos do funil na build de 23/11** (cadastro, moto cadastrada, plano visto, paywall visto, compra, cancelamento; sem evento de teste). Problema: sem isso não há assinante pago por origem nem custo por assinante (Conselho 19/11). Medir: % das assinaturas novas com fonte identificada. Pedidos abertos: D-20261120-dados-2, D-20261120-trafego-1.
2. **Pedido de avaliação no momento feliz** (depois de 'Registrar serviço' concluído; nunca após erro de sincronizar; 1 vez por usuário por versão). Problema: a loja tem 1 de 1★ em 9 avaliações, do Android (dados/avaliacoes/ultimas.json, 20/11). Medir: nº e nota média de avaliações novas por semana. A conferir antes: limites do Apple HIG e do Google In-App Review (não abriram em 20/11).
3. **Aha antes do paywall** (cadastrar a moto > ver plano de revisão pronto em menos de 60 s > paywall com teste com cartão, desde 30/11; 3 dias desde 18/12, antes 7). Problema: sem dado de funil ainda; o benchmark de teste→pago da RevenueCat vale só como régua de mercado, não como meta (correção do Shelby, 03/12: o app TEM teste com cartão, Léo 30/11; hoje de 3 dias; ao público só com OK dele). Medir: % instalação > pagante antes/depois. Desenho refeito em D-20261122-produto-1; entra só depois da build e da 1ª leitura do funil.
4. **Falha ao sincronizar no Android (v1.0.1)**: já decidido, o Davi corrige depois de 23/11. Evidência: avaliação 1★ de 19/11 no Google Play. Medir: nova avaliação de sincronização = 0.
5. ~~Teste da duração do teste grátis~~ **Descartado em 22/11/2026**: o app não tem teste grátis (Léo, 20/11) e o paywall não se mexe. O benchmark 17-32 dias x menos de 4 dias da RevenueCat não vale pra nós. Só reabre se o Léo disser que há teste.

## Lista pro Davi · item novo (17/12/2026)
- **NC750X: intervalos do catálogo x manual Honda.** Problema: `src/data/models/honda-nc-750x.ts` planeja óleo a 6.000 km (8 perfis) e o manual Honda Brasil 2015/2020 pede 12.000 km; vela e filtro de ar também não batem em 2015 e 2017–2021; folga de válvulas falta. Evidência: `agencia/demandas/entregas/D-20261211-produto-2.md` (não conferido visualmente nas células de óleo e vela). Proposta: o Davi confirmar a fonte do catálogo por faixa de ano. Medir: 3★ da NC750X (App Store, 08/12) e reclamações de "troca cedo demais". Ligado a D-20261214-ted-1.
