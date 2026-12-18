# D-20261216-professor-3 · Play até 15/02/2027: DEX, memória P90 e plano do R8

**Tony Stark (Produto) · 18/12/2026 · só leitura no app (`fix/codigo-amigo`, ponta `e8a5997f`, 1.0.9 em preparo)**

**Resposta curta:** hoje **não dá pra dizer "só acompanhar" nem "precisa agir"**: o tamanho do DEX só o Davi vê. O que o código prova é que o R8 está desligado (`android/app/build.gradle:71`, `minifyEnabled false`, e `proguard-rules.pro` só tem comentários). Recomendo ligar na versão normal de janeiro, com margem de 3 semanas até 15/02, **porque custa pouco e tira o risco de ter instalações novas pausadas** se o DEX passar de 10 MB.

**Fonte do prazo:** anúncio do Google de 09/12/2026, https://support.google.com/googleplay/android-developer/answer/19029379?hl=en (tabela de prazos: https://support.google.com/googleplay/android-developer/table/12921780?hl=en). ⚠️ **Hoje a página não abriu pra mim** (a leitura foi bloqueada); os números (DEX > 10 MB, 25% de otimização/redução/ofuscação, 15/02/2027, memória P90) vêm do registro do Lojas em `conhecimento/areas/lojas/NOVIDADES.md`, não de leitura minha da página. O caminho exato dos menus do Play Console abaixo também não foi conferido na tela: o Davi corrige se o nome mudou.

## 1) Duas perguntas prontas pro Davi (respondíveis com um número)
1. **Quantos MB de DEX tem a versão de produção do Android?** Dois jeitos, o mais fácil primeiro:
   - No Play Console: app MinhaMoto > **Qualidade do app / Explorador de pacotes** (App bundle explorer) > escolher a versão em produção > aba de arquivos/tamanho > somar os `classes*.dex`. 
   - Sem Play: baixar o `.aab` da build (Codemagic) e rodar `unzip -l app-release.aab | grep dex`; somar a coluna de tamanho (não a comprimida). Qualquer um dos dois serve; pode ser da 1.0.9 interna.
   **Responder:** "X MB".
2. **A memória está dentro do limite P90?** No Play Console: **Qualidade técnica (Android vitals) > Desempenho/Memória** (e a caixa de avisos da página inicial do app, onde o Google costuma pôr o alerta de política). **Responder:** "dentro" ou "fora (valor e limite que a tela mostra)", ou "não aparece nada".

## 2) Regra de decisão
- **DEX > 10 MB → "precisa agir":** o app precisa chegar a 25% de cobertura de otimização/redução/ofuscação até 15/02/2027. Ligar o R8 (item 3) vira obrigatório, não opcional.
- **DEX ≤ 10 MB → "só acompanhar"** a regra do DEX; ainda assim vale o R8 (menor, mais rápido, e o Play já mostrou aviso de "sem arquivo de desofuscação" no AAB de 23/10, `docs/BUGS_CADASTRO_MEDIA_DICAS_2026-10-23.md`).
- **Memória fora do P90 → "precisa agir"** à parte: investigar a tela que mais pesa (fotos da moto/Garagem) antes do R8; R8 não corrige memória.
- **Indício, não prova:** o AAB inteiro tinha ~10,25 MB em 23/10 (inclui o site embutido, imagens e assets), antes do SDK do AppsFlyer (18/11) e dos widgets. O DEX é uma parte desse arquivo, então a chance de passar de 10 MB parece baixa, mas **não é número de DEX**: não usar como resposta.

## 3) Proposta: ligar o R8 numa versão normal de janeiro
**O que mexe (3 linhas no `build.gradle` + regras):** `minifyEnabled true`, `shrinkResources true`, trocar `proguard-android.txt` por `proguard-android-optimize.txt` (o primeiro desliga a otimização) e preencher `proguard-rules.pro`. Quem mexe e publica é o Davi.

**Regras a conferir (o código usa tudo isso):**
| Peça | Onde está | Cuidado |
|---|---|---|
| Plugin próprio de avaliação | `MinhaMotoAvaliacao.java` | `@CapacitorPlugin`/`@PluginMethod` são chamados por nome pela ponte do Capacitor: manter classe e métodos (`-keep @com.getcapacitor.annotation.CapacitorPlugin class * { @com.getcapacitor.PluginMethod public *; }`). O Capacitor traz regras próprias no AAR; confirmar na build, não presumir. |
| Widgets | `widget/MinhaMotoWidget`, `ResumoWidget`, `PintorWidget`, `PilhaServico`, `WidgetAbastecimento` | Classes citadas no manifesto o R8 preserva sozinho; o que for chamado por nome (RemoteViewsService, intents explícitas ao `MainActivity`) precisa de teste de aparelho. |
| RevenueCat | `@revenuecat/purchases-capacitor` 13.7.4 | Plugin e SDK nativo; conferir regras do consumidor na documentação oficial deles antes de fechar. |
| AppsFlyer | `appsflyer-capacitor-plugin` 7.0.4 | A doc do AppsFlyer orienta manter `com.appsflyer.**`; conferir. |
| Play Review | `com.google.android.play:review:2.0.2` | Traz regras próprias; testar o pedido de avaliação. |
| WebView + JS | `MainActivity` (Capacitor) | Manter `@JavascriptInterface` (`-keepclassmembers ... @android.webkit.JavascriptInterface <methods>`). |
Guardar o `mapping.txt` de cada versão e subir no Play (resolve o aviso de desofuscação) e incluir na `validar-artefatos.sh`/Codemagic como artefato.

**Roteiro de teste antes de ir à loja (build interna do Play, aparelho Android real, comparar com a 1.0.9 sem R8):**
1. Abrir o app frio e quente; voltar com a seta do Android.
2. **Login:** e-mail, Google; criar conta nova; sair e entrar.
3. **Compra:** mensal e anual na folha do Google (conta de teste), "3 dias grátis", "Assinar" cobrando na hora, **restaurar compras**, cancelar na folha da Google e voltar ao app.
4. **Desconto de primeira assinatura** (card) abre e fecha.
5. **Widget:** adicionar à tela, ver o resumo, tocar em Abastecer (abre o app), girar a tela, reiniciar o aparelho.
6. **AppsFlyer:** com `VITE_APPSFLYER_DEBUG=1` na build de teste, conferir no `adb logcat` o início do SDK e o UID; no RevenueCat > Customer > Attributes ver `$appsflyerId`; criar conta e ver `af_complete_registration`.
7. Aviso do fim do teste (notificação local), avaliação in-app, compartilhar, foto da moto (filesystem).
8. `adb logcat` sem `ClassNotFoundException`/`NoSuchMethodException`; liberar em **lançamento gradual (10%)** e olhar travamentos no Android vitals por 48 h antes de 100%.
**Critério de pronto:** os 8 passos sem erro **e** tamanho do DEX/AAB medido de novo, com a cobertura de otimização que o Play mostrar ≥ 25%.

## 4) Data sugerida (pro Briefing)
- **Até 22/12:** Davi responde as duas perguntas (DEX e memória).
- **Até 09/01/2027:** build interna com R8 e roteiro acima (Davi).
- **Até 23/01/2027:** produção em lançamento gradual (≈ 3 semanas de folga até 15/02).
- Se o DEX vier > 10 MB, a data do meio sobe de importância; se vier ≤ 10 MB e a memória estiver ok, o R8 vira melhoria e pode andar com a versão seguinte, mas **o Davi decide**.
- Atenção: a 1.0.9 (assinar na hora) é a prioridade de dezembro; **não misturar R8 na 1.0.9** (duas mudanças grandes de compra/otimização na mesma build escondem a causa de qualquer bug).

**Ligação com a meta:** Android parado por instalação pausada é venda zero na loja do Android; a regra é barata de cumprir agora e cara em 15/02.
