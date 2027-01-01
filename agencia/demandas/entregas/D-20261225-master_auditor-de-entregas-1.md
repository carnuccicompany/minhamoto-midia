# D-20261225-master_auditor-de-entregas-1 · Horário real do ato no histórico (Turing, 01/01/2027)

**Proposta + diff testado em cópia. Nada aplicado no `scripts/quadro_demandas.py` do repositório.**

## 1. O problema, em 1 linha
O `quando` do histórico hoje é a hora da ronda (ex.: 20:10, 10:00), não o minuto do ato. O script não tem como saber o minuto do ato: só quem faz o ato sabe. Então o campo tem de ser **escrito por quem age**, e o script **confere** que veio.

## 2. Proposta (1 campo, 1 checagem)
- Campo novo `quando_real` em cada entrada de `historico`: ISO com minuto e `-03:00` (ex.: `2027-01-02T09:47-03:00`) = hora em que o ato aconteceu. O `quando` antigo continua (hora do registro); a multa por conferência lenta passa a usar `quando_real` quando existir.
- As entradas da própria `mesa-de-demandas` (cobranças) já gravam `quando_real` = hora exata da execução.
- O script conta as entradas de ato (entregue/aceita/devolvida/recusada/bloqueada) de **02/01/2027 em diante** sem `quando_real` e mostra `atos_sem_hora_real` no `resumo` do `quadro.json`. Antes de 02/01 nada é acusado (não há como saber o minuto do passado).

## 3. Diff (aplicado só em cópia)
```diff
17a18,29
> ATOS = ("entreg", "aceit", "devolv", "recus", "bloque")  # atos que a multa por conferência lenta mede
> 
> def sem_hora_real(d):
>     """Entradas do histórico que registram um ato e não trazem 'quando_real' (ISO com minuto, -03:00), só a hora da ronda.
>     Só lê; não altera o item. Entradas antigas (antes de 2027-01-02) não contam, pra não acusar o passado."""
>     n = 0
>     for h in d.get("historico", []):
>         if h.get("quem") == "mesa-de-demandas" or h.get("quando_real"): continue
>         ini = parse(h.get("quando", ""))
>         if ini and ini >= dt.datetime(2027, 1, 2, tzinfo=TZ) and any(a in h.get("o_que", "").lower() for a in ATOS): n += 1
>     return n
> 
40c52
<             d.setdefault("historico", []).append({"quando": now.isoformat(timespec="minutes"), "quem": "mesa-de-demandas",
---
>             d.setdefault("historico", []).append({"quando": now.isoformat(timespec="minutes"), "quando_real": now.isoformat(timespec="minutes"), "quem": "mesa-de-demandas",
49a62
>     d["_sem_hora_real"] = sem_hora_real(d)
62a76
>     "atos_sem_hora_real": sum(d["_sem_hora_real"] for d in itens),
```
## 4. Teste (cópia dos 509 itens em pasta temporária, rodando a versão com diff)
- Sem entrada nova, versão original e versão com diff rodadas lado a lado na mesma cópia: resumo idêntico (abertas 24, atrasadas 2, entregues 19, aceitas 289, bloqueadas_lider 67); a versão com diff só acrescenta `atos_sem_hora_real: 0`. (As cobranças devidas foram gravadas só nas cópias, não no repositório.)
- Com 1 demanda de teste sintética: entrada "aceita" de 02/01 10:00 sem `quando_real` + entrada "devolvida" com `quando_real` 09:47 → `atos_sem_hora_real: 1` (só a sem campo conta). O item sintético existiu só na cópia.

## 5. O que falta pra valer
1. Sim do Shelby pra aplicar no script do repositório (ele é dono da Mesa).
2. Uma linha em `demandas/README.md` pedindo `quando_real` em todo ato a partir de 02/01 (não editei o README: é regra de todos os agentes).
3. Limite: o campo é declarado por quem age; o script não prova o minuto. Prova de verdade seria o horário do commit (`git log` do arquivo), que só existe com o repositório git aberto; nesta sessão a pasta não é repositório git, então não testei essa via.
