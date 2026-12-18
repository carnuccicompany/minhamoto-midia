## mkt:publicador · 2026-12-18 18:02
- tipo: melhoria
- o quê: o publicar.yml continua desligado de propósito (422 no disparo); esta tarefa das 12h/15h/18h/21h só dispara um workflow parado, então vale o Léo pausar a tarefa ou apontá-la pro trocar.yml.
- prova: publicar.yml state=disabled_manually (updated_at 2026-12-11T15:38-03:00); últimos runs dele em 11/12 (18:03Z dispatch success); disparo de hoje 18/12 retornou HTTP 422.
