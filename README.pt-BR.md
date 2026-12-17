[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 1286">

# ARA 1286 · Consultor de Projetos Comerciais

**Um diagnóstico de atrasos em laranja claro para projetos comerciais — etapa gargalo, causa dominante e correções ranqueadas, local e privado.**

![Demo](assets/demo.gif)

## O que faz

O ARA 1286 **diagnostica gargalos e sugere melhorias** em projetos comerciais a partir de números que você descreve em JSON. Cada projeto informa, por etapa, dias planejados/reais/de espera/de retrabalho, além de repasses, aprovações, tarefas bloqueadas, mudanças de escopo e carga da equipe. A partir disso ele calcula:

- **atraso em dias e percentual**, parcela de espera e retrabalho por projeto;
- a **etapa gargalo** (maior pressão de excesso + espera + retrabalho);
- a **causa dominante do atraso** (filas de espera, retrabalho, aprovações, tarefas bloqueadas, mudanças de escopo, sobrecarga da equipe, ritmo de execução);
- uma **severidade** (saudável, observar, atrasado, crítico) e uma **pontuação de eficiência (0–100)**;
- **recomendações ranqueadas** com economia estimada em dias (paralelizar filas de espera, portão de qualidade, aprovações rápidas, desbloqueio diário, congelar escopo, rebalancear carga, dono único, dividir a etapa gargalo).

A interface web é um **diagnóstico de atrasos** escuro premium: cartões de KPI, barras planejado vs real por projeto, pílulas de filtro por severidade, trilho de recomendações ranqueadas e caixa JSON para seu portfólio. A interface é totalmente **trilíngue (EN/PT/ES)** com seletor visível, preferência salva e inglês como padrão.

## Demo (projetos fictícios, data fixa 2026-12-17)

```text
$ ./bin/ara1286 demo
ARA 1286 Commercial Project Consultant — demo (fictional projects) (2026-12-17)
Projects: 7 · Average delay: 33.5% · Total delay: 139.0 d · Waiting: 128.0 d · Rework: 55.0 d
Severity: healthy 1 · watch 1 · delayed 3 · critical 2 · Most common bottleneck: delivery

Diagnosis (worst delay first):
  C-207 Insurance Claims Portal    delay  39.0 d ( 67.2%)  critical bottleneck delivery   cause scope      efficiency 23.1
  C-201 Retail Chain Rollout       delay  26.0 d ( 49.1%)  critical bottleneck approval   cause approvals  efficiency 43.0
  ...
Top recommendations (potential saving 181.4 days):
  [high] C-207 save ~14.4 d — Parallelize work stuck in waiting queues (SLA per queue)
  [medium] C-207 save ~11.2 d — Daily unblocking ritual for stalled tasks
```

![Print do diagnóstico](assets/print.png)

![Gráfico planejado vs real](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Só biblioteca padrão, zero dependências, sem passo de instalação.

```bash
./bin/ara1286 demo                                # demo offline
./bin/ara1286 demo --json                         # demo em JSON
./bin/ara1286 diagnose exemplo/projetos.json      # seus projetos em JSON
./bin/ara1286 diagnose file.json --json           # diagnóstico completo em JSON
./bin/ara1286 grafico                             # escreve assets/grafico.svg
./bin/ara1286 serve                               # diagnóstico em http://127.0.0.1:12860/
./bin/ara1286 --version
make check                                        # testes + diff do gráfico + demo + exemplo
```

JSON de entrada: uma lista de projetos, ou `{"projects":[...]}`. Cada projeto: `id`, `name`, `stages` (lista de `{name, plannedDays, actualDays, waitDays, reworkDays}`), `handoffs`, `approvals`, `blockedTasks`, `totalTasks`, `scopeChanges`, `teamLoadPct` (opcionalmente `client`). Veja `exemplo/projetos.json`.

## API (só local)

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1286","porta":12860}` |
| `GET /api/demo` | Diagnóstico da demo em JSON |
| `POST /api/diagnose` | Corpo: JSON de projetos → diagnóstico completo |

## Testes

```bash
python3 -m unittest discover -s tests -v   # núcleo, paridade de chaves i18n, READMEs, servidor HTTP
make check                                 # o acima + diff do gráfico determinístico
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:12860`, sem conta, sem telemetria, sem rede externa e sem dependências. Os números dos seus projetos nunca saem da máquina.

## Limites honestos

As pontuações de causa e economias em dias são heurísticas transparentes para discussão, não medições: o consultor raciocina sobre os indicadores que você fornece e não enxerga seus contratos, equipe ou cliente. Não substitui sua própria revisão de projeto nem um consultor profissional.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
