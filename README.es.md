[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="96" alt="Logo de ARA 1286">

# ARA 1286 · Consultor de Proyectos Comerciales

**Un diagnóstico de retrasos en naranja claro para proyectos comerciales — etapa cuello de botella, causa dominante y correcciones ordenadas, local y privado.**

![Demo](assets/demo.gif)

## Qué hace

ARA 1286 **diagnostica cuellos de botella y sugiere mejoras** en proyectos comerciales a partir de números que describes en JSON. Cada proyecto informa, por etapa, días planificados/reales/de espera/de retrabajo, además de traspasos, aprobaciones, tareas bloqueadas, cambios de alcance y carga del equipo. Con eso calcula:

- **retraso en días y porcentaje**, proporción de espera y retrabajo por proyecto;
- la **etapa cuello de botella** (mayor presión de exceso + espera + retrabajo);
- la **causa dominante del retraso** (colas de espera, retrabajo, aprobaciones, tareas bloqueadas, cambios de alcance, sobrecarga del equipo, ritmo de ejecución);
- una **severidad** (saludable, observar, retrasado, crítico) y una **puntuación de eficiencia (0–100)**;
- **recomendaciones ordenadas** con ahorro estimado en días (paralelizar colas de espera, puerta de calidad, aprobaciones rápidas, desbloqueo diario, congelar alcance, reequilibrar carga, dueño único, dividir la etapa cuello de botella).

La interfaz web es un **diagnóstico de retrasos** oscuro premium: tarjetas KPI, barras planificado vs real por proyecto, píldoras de filtro por severidad, riel de recomendaciones ordenadas y caja JSON para tu cartera. La interfaz es totalmente **trilingüe (EN/PT/ES)** con selector visible, preferencia guardada e inglés por defecto.

## Demo (proyectos ficticios, fecha fija 2026-12-17)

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

![Captura del diagnóstico](assets/print.png)

![Gráfico planificado vs real](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.10+. Solo biblioteca estándar, cero dependencias, sin paso de instalación.

```bash
./bin/ara1286 demo                                # demo sin conexión
./bin/ara1286 demo --json                         # demo en JSON
./bin/ara1286 diagnose exemplo/projetos.json      # tus proyectos en JSON
./bin/ara1286 diagnose file.json --json           # diagnóstico completo en JSON
./bin/ara1286 grafico                             # escribe assets/grafico.svg
./bin/ara1286 serve                               # diagnóstico en http://127.0.0.1:12860/
./bin/ara1286 --version
make check                                        # pruebas + diff del gráfico + demo + ejemplo
```

JSON de entrada: una lista de proyectos, o `{"projects":[...]}`. Cada proyecto: `id`, `name`, `stages` (lista de `{name, plannedDays, actualDays, waitDays, reworkDays}`), `handoffs`, `approvals`, `blockedTasks`, `totalTasks`, `scopeChanges`, `teamLoadPct` (opcionalmente `client`). Mira `exemplo/projetos.json`.

## API (solo local)

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1286","porta":12860}` |
| `GET /api/demo` | Diagnóstico de la demo en JSON |
| `POST /api/diagnose` | Cuerpo: JSON de proyectos → diagnóstico completo |

## Pruebas

```bash
python3 -m unittest discover -s tests -v   # núcleo, paridad de claves i18n, READMEs, servidor HTTP
make check                                 # lo anterior + diff del gráfico determinístico
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:12860`, sin cuenta, sin telemetría, sin red externa y sin dependencias. Los números de tus proyectos nunca salen de la máquina.

## Límites honestos

Las puntuaciones de causa y los ahorros en días son heurísticas transparentes para discutir, no mediciones: el consultor razona sobre los indicadores que le das y no ve tus contratos, equipo ni cliente. No sustituye tu propia revisión del proyecto ni a un consultor profesional.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
