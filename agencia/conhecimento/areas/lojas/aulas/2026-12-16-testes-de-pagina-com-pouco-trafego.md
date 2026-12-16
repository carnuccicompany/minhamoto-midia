# Aula 16/12/2026 · Testar a página da loja com pouco tráfego: experimento do Play, PPO da Apple e o que fazer quando não há amostra

Para: Jeff Bezos (lojas). Cópia útil: Disney (arte) e Escobar (tráfego).
Por que importa agora: a página da loja fica entre o anúncio e o teste de 7 dias. Com o anúncio parado desde 09/12, as instalações do Play caíram pra 1 dígito por dia: **hoje um teste A/B na loja não termina**. Esta aula diz quando testar, quando só melhorar e como não se enganar.
Legenda: **[OF]** oficial · **[ESP]** especialista · **[CALC]** conta nossa · **[CASA]** dado nosso.

## 1. As duas ferramentas
| | Google Play, experimentos da página | Apple, Product Page Optimization (PPO) |
|---|---|---|
| Versões | até **2 variantes** + atual | até **3** + original |
| O que testa | ícone, imagem de destaque, prints; no experimento por idioma, também descrições (até 5 idiomas) | ícone, prints e vídeo |
| Ao mesmo tempo | 1 experimento padrão **ou** até 5 por idioma | 1 teste por vez (uma página de ajuda diz que dá pra ter testes separados; seguir a mais restritiva) |
| Duração | para sozinho em **6 meses** | até **90 dias** |
| Mudar no meio | não mudar | "you cannot change a test once it's started" |
| Revisão | revisão normal da loja | imagens novas passam pela App Review; ícone alternativo precisa estar no binário publicado |
| Resultado | melhor, empate ou "mais dados necessários" | melhor ou pior só com **90% de confiança**; senão "provavelmente inconclusivo" |
| Quem vê | % da audiência que você escolhe | iOS 15 ou mais novo |

Fontes [OF] lidas em 16/12: Google, https://support.google.com/googleplay/android-developer/answer/12053285?hl=en · Apple, https://developer.apple.com/app-store/product-page-optimization/ e https://developer.apple.com/help/app-store-connect-analytics/acquisition/product-page-optimization/
**Cuidado com guia velho:** AppTweak (2022, revisto em 2024) e Phiture (2022) falam em 3 variantes no Play e na métrica "retained first-time installers". A página atual do Google diz 2 variantes e métricas de clique de instalar, abrir e pré-registro. Vale a oficial.

## 2. A conta que decide se vale abrir o teste
Visitantes **por versão** pra enxergar o ganho (90% de confiança, 80% de poder) [CALC]:

| Conversão atual da página | ganho de 10% | ganho de 20% | ganho de 30% | ganho de 50% |
|---|---|---|---|---|
| 15% | ~7.300 | ~1.900 | ~870 | ~330 |
| 25% | ~3.800 | ~1.000 | ~450 | ~170 |
| 35% | ~2.350 | ~600 | ~270 | ~100 |

Ganho é relativo: 25% → 30% é ganho de 20%. Com 2 versões, dobrar. A ordem de grandeza bate com a Phiture (base de 19% e ~600 visitas por dia: ~9 mil por variante e 22 dias pra efeito pequeno) [ESP].
**Dias de teste = (visitantes por versão × número de versões) ÷ visitantes por dia.** Com 20 visitas por dia, página a 25% e ganho de 20%, são **100 dias**: passa do limite da Apple. Com 300 por dia, uma semana.

## 3. Regra de entrada
1. **Menos de 100 visitas por dia na loja:** não abrir A/B. Melhorar a página por revisão (§5).
2. **De 100 a 500:** um teste, **uma variante só**, mudança grande (print 1 com outra promessa, não outra cor), 50/50.
3. **Acima de 500:** pode 2 variantes e mudança média.
4. Sempre semana cheia, mínimo de 7 dias, ideal 14 (Phiture [ESP]).
5. A loja com mais visitas vai primeiro; a vencedora vira **hipótese** na outra, não verdade.

## 4. Nosso problema de picos
As instalações do Play vieram quase todas em poucos dias de campanha (01, 06 e 07/12); fora deles, 1 dígito por dia [CASA].
- Em pico, **abrir o teste antes de ligar o anúncio** e fechar com a semana completa.
- Tráfego de anúncio e de busca convertem diferente. Se a mistura muda no meio, o resultado também muda.
- **Não comparar "antes da campanha" com "durante":** isso mede o público, não a página.
- Com página personalizada (CPP) por ângulo, o visitante do anúncio não passa pelo PPO da página padrão. Escolher um dos dois pra cada tráfego (aula de 27/11).
- **A loja não vê pagante.** Print que instala mais e assina menos perde. Depois do teste, conferir teste iniciado e teste → pago da mesma janela.

## 5. Sem tráfego: melhorar sem teste
Ordem de trabalho, com OK do Léo:
1. **Erro de verdade primeiro:** print de versão velha, plano que não existe mais, promessa que nem todo modelo recebe, resposta pública dizendo "corrigido" sem prova. Isso não precisa de teste.
2. **Print 1 = promessa do anúncio** com tela da versão publicada. Na App Store, sem preço na imagem.
3. **Teste de 5 segundos** com 5 motoqueiros fora da equipe: mostrar print 1 e 2 e perguntar "o que esse app faz?". Se 2 dos 5 errarem, refazer. É filtro, não prova.
4. **Ler as avaliações** e usar a palavra do cliente na legenda.
5. **Nota e respostas:** com as duas lojas abaixo de 4,5, responder 1 a 3★ rápido tende a valer mais que trocar ícone (aula de 07/12).
6. **Anotar data e hora** de cada troca, uma por vez, com 14 dias entre elas, e escrever "antes × depois, sem prova".

## 6. Como ler
- "Empate" no Play quer dizer diferença **menor que o mínimo escolhido**, não que as páginas são iguais.
- Não parar no primeiro verde. Olhar no dia 3 só pra ver se algo quebrou.
- Três variantes pequenas em base pequena = falso vencedor.
- Vencedor instável: repetir com A/B/B (duas cópias iguais); se as cópias divergirem, era ruído [ESP].
- Na Apple, aplicar uma versão durante o teste **encerra** o teste.

## 7. Erros comuns
1. Abrir teste com 10 visitas por dia e esperar 90 dias por "inconclusivo".
2. Trocar ícone, prints e descrição juntos.
3. Testar detalhe (cor do fundo) antes da promessa.
4. Usar conversão de outro app como se fosse a nossa.
5. Esquecer que ícone alternativo no iOS depende de versão nova.
6. Declarar vencedor por instalação e nunca olhar o pagante.

## 8. Como aplicamos aqui
1. **Até o anúncio voltar (043): nenhum A/B nas lojas.** Trabalho = §5.
2. **Deixar pronto o primeiro teste:** Play, print 1, uma variante, promessa do estilo de anúncio que o Léo escolher pra religar. Arte e ficha prontas antes do anúncio.
3. **Ficha do teste:** hipótese, métrica, conversão de hoje, ganho mínimo, visitas por dia, dias necessários (conta da §2), data de fim e quem aplica.
4. **Falta um número:** visitantes da página por dia e conversão, por loja. Vem do Play Console e do App Store Connect; sem ele, "sem dado", nunca benchmark.
5. Quem cria, aplica ou encerra teste na loja é Léo ou Davi.

## Fontes
Oficiais na §1. AppTweak (26/09/2022, revisto 19/09/2024): https://www.apptweak.com/en/aso-blog/store-listing-experiments-a-guide-to-play-store-a-b-testing · Phiture (27/04/2022): https://phiture.com/asostack/google-play-experiments-a-technical-deep-dive-into-the-new-updates/ · Casa: `agencia/lojas/relatorio-2026-12-14.md`, CEREBRO de 15/12.
