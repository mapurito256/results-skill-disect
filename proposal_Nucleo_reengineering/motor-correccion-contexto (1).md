# Motor y metodología para ajustar/mejorar metodologías Agent-driven

## Resumen

Un **ciclo autónomo donde un agente mejora sus propias skills** (metodologías, instrucciones, prompts) de forma continua y segura: diagnóstico contextualizado, memoria que evita repetir trabajo, validación empírica contra datos reales, versionado con rollback, y un criterio de parada que impide el refinamiento infinito. En esencia, **CI/CD con test harness, pero para metodologías de agentes.**

---

## El flujo principal (9 pasos)

El espinazo integra el versionado y el testeo *dentro* del flujo:

1. **Conjunto de skills** — Las instrucciones, prompts y metodologías que el agente ya usa. Punto de partida.
2. **Congelar versión** — Snapshot inmutable de la versión vieja (vₙ). Parte 1 del motor de versionado.
3. **Audit** — Examina la skill, informado por las skills adyacentes a la metodología (ver abajo).
4. **Findings** — Hallazgos accionables. Enriquecidos por HITL y por el feedback de *balance*.
5. **Parche de mejora** — El cambio mínimo que resuelve los findings.
6. **Versión nueva** — La skill con el parche aplicado.
7. **Control de versión** — Consolida la versión nueva (vₙ₊₁). Parte 2 del motor de versionado.
8. **Motor de testing** — Prueba la versión consolidada contra datos reales.
9. **Conjunto de skills verificadas** — El entregable: skills corregidas, probadas y versionadas. Cierra el ciclo volviendo a *Conjunto de skills*.

---

## El motor de versionado (dos partes)

El versionado **no es un lazo de feedback**: es un motor con dos partes, ambas dentro del flujo.

- **Congelar versión** (parte 1, arriba) toma la foto inmutable de la versión vieja (vₙ) al entrar.
- **Control de versión** (parte 2, abajo) recibe esa baseline y consolida la versión nueva (vₙ₊₁).

La conexión dirigida **Congelar versión → Control de versión** (etiqueta *baseline vₙ*) ata las dos partes: la línea base congelada viaja hasta el extremo inferior para consolidarse. Entre ambos extremos ocurre todo el trabajo de corrección. Esto da **rollback y trazabilidad**: siempre sabes qué cambió, por qué, y puedes volver atrás con seguridad.

---

## Audit contextualizado

El **Audit** no evalúa la skill en el vacío. Recibe como entrada las **skills vecinas / cercanas** adyacentes a la metodología, para juzgar la skill *dentro de su marco metodológico correcto*.

No se trata de copiar ni reutilizar, sino de **garantizar que el diagnóstico esté contextualizado** por lo que la metodología tiene alrededor, para que los findings sean pertinentes a ese marco y no juicios fuera de lugar. Lo que detecta lo envía a Registrar findings con la etiqueta *no duplicar*.

---

## El motor de testing y el balance

- **Data Generator → Motor de testing** — El motor se alimenta de un **Data Generator** que fabrica *datos, documentos e instrucciones* para probar la skill contra casos reales.
- **Motor de testing → Findings (balance)** — El resultado del testeo vuelve a Findings como la señal *balance*.

### Qué significa "balance"

Balance = **equilibrio entre la complejidad de la skill y el resultado que produce**.

Llega un punto en que seguir elaborando las instrucciones (más pasos, más reglas, más casos) ya no mejora el desempeño de forma proporcional — la dificultad añadida no se paga con mejor resultado.

Su función real es ser el **criterio de parada**. Sin él, el LLM tendería a **encontrar findings infinitamente por autocomplacencia** — siempre hay "algo que se podría mejorar" —, metiendo la skill en un loop de refinamiento interminable y cada vez más complejo. El balance pone el freno: se corrige mientras la complejidad valga el resultado, y se detiene cuando deja de valer la pena.

Es lo que convierte el loop interno en uno que **converge** en vez de girar para siempre:

```
Findings → Parche de mejora → Versión nueva → Control de versión → Motor de testing → Findings
```

---

## La memoria de findings

**Registrar findings** persiste los hallazgos y evita trabajo redundante mediante tres conexiones:

- **no duplicar** (desde Audit) — antes de registrar, se verifica que no exista ya un finding equivalente.
- **añadir** (desde Findings) — cada finding nuevo se guarda en el registro persistente.
- **Check** (desde Parche de mejora) — cada parche se valida contra los findings registrados para confirmar que los resuelve.

---

## Sistemas laterales (resumen de relaciones)

| Caja main | Entradas (IN) | Salidas (OUT) |
|-----------|---------------|---------------|
| **Audit** | Skill vecino cercano | Registrar findings *(no duplicar)* |
| **Findings** | HITL · Motor de testing *(balance)* | Registrar findings *(añadir)* |
| **Parche de mejora** | — | Registrar findings *(Check)* |
| **Control de versión** | Congelar versión *(baseline vₙ)* | — |
| **Motor de testing** | Data Generator *(datos, docs, instrucciones)* | Findings *(balance)* |

---

## Por qué importa

Mantener a mano las skills de un agente es lento y propenso a regresiones. Este motor lo convierte en un pipeline automatizado con:

- **Diagnóstico contextualizado** por las skills adyacentes.
- **Memoria** que deduplica y valida findings.
- **Validación empírica** vía Data Generator y motor de testing.
- **Versionado** de dos partes con rollback y trazabilidad.
- **Criterio de parada por balance** que impide el refinamiento infinito por autocomplacencia del LLM.

---

## Glosario

| Término | Significado |
|---------|-------------|
| **SOTA** | State of the Art |
| **HIL** | Hardware in the loop |
| **HITL** | Human in the loop |
| **SDR** | Software Defined Radio |
| **Skill** | Metodología / conjunto de instrucciones que usa el agente |
| **Finding** | Hallazgo accionable derivado del audit |
| **Balance** | Equilibrio entre complejidad y resultado de la skill; criterio de parada del refinamiento |
| **vₙ / vₙ₊₁** | Versión congelada (vieja) / versión consolidada (nueva) |
