# MinhaMoto

_Status: pré-preenchido pelo Claude em 23/11/2026; inclui também o produto dos Corretores. Última atualização: 23/11/2026_

## Fatos

### MinhaMoto (app de assinatura)
- App pra motociclista cuidar da moto: **plano de revisão por modelo e km**, histórico de manutenção, saúde da moto (em dia, atenção, vencido, acompanhamento, sem histórico), combustível e consumo, documentos, gastos, várias motos na garagem, notificações de marcos. (ficha do produto, `agencia/estudio/produtos/minhamoto.md`)
- Lojas: App Store (id 6815447825) e Google Play (com.carnuccicompany.minhamoto). (Léo, 16/11)
- Preço de vitrine: "por R$19,90" (preço público da loja); planos à venda no código desde a 1.0.7: só mensal (R$ 19,90) e anual (R$ 119,90); trimestral e semestral saíram da vitrine por decisão do Davi (04/12 e 08/12) e quem já assina continua (fonte: `demandas/entregas/D-20261211-professor-5.md`, corrigido pelo Shelby em 14/12; versão em produção a confirmar). Nunca "vitalício" (oferta antiga). (Léo, 16/11)
- **TEM teste de 7 dias com cartão** (Léo, 30/11; o RevenueCat mostra testes desde 26/11). Fluxo: onboarding → cadastro da moto → paywall → cartão cadastrado inicia o teste → depois do teste vira pago. ~~"Não existe teste grátis" (Léo, 20/11)~~ superada. Medida do funil: instalação → teste iniciado → pago. ~~**Comunicação ao público: "grátis", "teste" e "7 dias" só com OK do Léo**~~ superada em 09/12 (Léo): "7 dias grátis" liberado nos criativos de venda (`DESIGN-MINHAMOTO.md`); loja, print, resposta de avaliação e carrossel orgânico seguem sem a palavra sem OK. **1.0.9 (decisão do Davi, 17/12, `decisoes.md`): "Assinar o MinhaMoto Pro" cobra na hora e só "3 dias grátis" abre o teste, que cai de 7 para 3 dias. ~~Nenhuma loja tem a 1.0.9 ainda: em produção o teste segue de 7 dias.~~ **Desde 18/12 a 1.0.9 está na App Store (relatório de vendas da Apple; Android: forte indício, o Davi confirma o dia no Play), então o teste novo é de 3 dias e "7 dias grátis" já é promessa falsa em qualquer anúncio, ficha ou CTA. Corrigido pelo Shelby em 21/12; o público segue "3 dias grátis" só em criativo de venda, com o texto aprovado pelo Léo.**
- Paywall não se mexe agora (preço, ordem dos planos); só volta a ser proposto com dado de funil. (Léo, 20/11)
- Próxima build (semana de 23/11): estética nova + SDK do AppsFlyer. (Léo, 18/11)
- Falha de sincronização no Android: o Davi corrige depois da build de 23/11. (Léo, 19/11)
- Diferencial a explorar: plano por modelo, sem digitar a moto (concorrente Drivvo recebe reclamação de modelo digitado). [rascunho do Claude — confirmar que o app escolhe a moto numa lista]
- **Fluxo do app (código de 17/11, a confirmar com o Davi na build de 23/11):** boas-vindas, cadastro da moto (marca, modelo, versão), configuração (km, respostas, cuidados, ritmo), diagnóstico (briefing de 4 telas), tour, "Esse é o MinhaMoto" (itens reais do plano da moto, até 6) e paywall (teste de 7 dias com cartão, Léo 30/11; na 1.0.9, na App Store desde 18/12, paga na hora ou 3 dias grátis, Davi 17/12; "grátis/teste/7 dias" em criativo de venda liberado em 09/12, nos demais lugares só com OK do Léo). O plano da moto já aparece antes do paywall, só que no fim do caminho. O código lido não tem SDK do AppsFlyer nem eventos de funil. Moto sem plano disponível: a tela do plano não aparece. (Jobs, leitura do código, D-20261122-produto-1; registrado pelo Shelby em 23/11)
- **Documentos e avisos (código de 17/11):** o app guarda o vencimento do licenciamento e mostra o selo "Documento vencendo" na Garagem aos 30 dias. Não achei push de documento nem aviso de CRLV ou CNH. Texto de anúncio pode dizer "o app avisa na Garagem", não "te notifica". (Stark, D-20261123-mercado-3)

### Corretores (infoproduto)
- **Mapa Visual Completo do Fechamento Imobiliário**: 125 mapas visuais sobre tudo que vem depois do "sim" do cliente (formas de aquisição, crédito, FGTS, documentação, contrato, cartório, vistoria e chaves). Material de consulta, não curso. Digital, acesso vitalício, garantia de 30 dias, venda pela Kavoo. (página de vendas, 23/11)
- Ofertas: Acesso Essencial (só o Mapa) e Pacote Completo (Mapa + 5 complementares: WhatsApp pronto, 10 quebras de objeção, guia da reunião pós-aceite, 2 planilhas). (página, 23/11)
- 4 order bumps nos dois checkouts: Dicionário Visual do Imóvel, 37 Mapas de Perfis de Compradores, Cálculos do Mercado Imobiliário na Prática, Carisma Aplicado à Venda de Imóveis. Todos validados e vendem. (Léo e checkout, 23/11)
- O Léo garante: o material é muito bom, preenche um gap real do mercado e entrega o que promete. (Léo, 23/11)

## Perguntas pro Léo
- [x] O que o app faz, em uma frase que um motoqueiro entende? → "Tudo da sua moto num lugar só" (Léo, 23/11).
- [x] Quais as 5 funções que mais seguram o assinante? → Ainda sem dado; a aposta é plano de revisão, lembretes, histórico e documentos (Léo, 23/11). Turing confirma quando o RevenueCat/AppsFlyer tiverem uso por função.
- [x] Planos e preços hoje? (~~teste grátis: NÃO existe, Léo 20/11~~ superado: há teste de 7 dias com cartão, Léo 30/11; vitrine "por R$19,90"; planos à venda: mensal e anual, ver linha de preço acima) ⚠️ OFERTA MUDOU pra 3 dias (Davi, 17/12; vale desde 18/12, quando a 1.0.9 chegou na App Store, decisoes.md): "3 dias" no público só com OK do Léo (D-20261217-produto-3; pergunta de 21/12 pelo Stark).
- [x] O que vem nas próximas versões? → Depois da build desta semana (estética + AppsFlyer): foco máximo em VENDER (Léo, 23/11).
- [x] Qual a maior reclamação do produto hoje? → Ainda não sabemos (pouca avaliação) (Léo, 23/11).
