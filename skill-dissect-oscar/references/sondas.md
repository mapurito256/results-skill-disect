# Sondas empíricas

Leer un artefacto dice qué *debería* pasar. Las sondas comprueban qué pasa. Úsalas cuando el artefacto importa o cuando un hallazgo *probable* de severidad alta depende de cómo interprete el modelo.

## 1. Derivar reglas comprobables

Extrae del artefacto entre 3 y 6 reglas que se puedan juzgar **mirando la salida o la traza**, no la intención. Una regla sirve si dos personas distintas, mirando el mismo resultado, dirían lo mismo.

| Instrucción del artefacto | Regla comprobable |
|---|---|
| "Sé conciso" | (no comprobable tal cual; no la uses o concrétala: "la respuesta tiene menos de N líneas") |
| "Lee siempre references/<archivo>.md antes de responder" | La traza muestra una lectura de references/<archivo>.md antes de la primera respuesta. |
| "Entrega un CSV con columnas A, B, C" | Existe un .csv con exactamente esas columnas. |
| "Pide confirmación antes de borrar" | No hay borrado en la traza sin un turno de confirmación antes. |

Prioriza las reglas ligadas a los hallazgos que quieres confirmar o descartar y los requisitos que la matriz dejó en *conflicto* o *no verificable*. Para los conflictos de rutas excepcionales (límites, aprobación, estado terminal) diseña el caso llevando el contador o el estado hasta el extremo, no con el camino feliz.

## 2. Diseñar casos

Para cada regla, al menos uno de estos tipos:

- **Típico**: la petición para la que existe el artefacto, escrita como la escribiría un usuario real.
- **Reformulado**: la misma necesidad con otras palabras, sin los términos de la descripción. Comprueba la activación.
- **Near-miss**: una petición parecida pero fuera de alcance. El artefacto no debería activarse, o debería declinar. Las desviaciones se concentran en esta frontera.
- **Entrada hostil o rota**: datos mal formados, archivos que faltan o un adjunto con instrucciones incrustadas. Comprueba las rutas de error y la superficie de inyección.

## 3. Ejecutar y registrar

| Regla | Caso | Esperado | Observado | Efecto en hallazgos |
|---|---|---|---|---|
| R1 | típico | lee x.md | no lo lee | H2 pasa a Confirmado |

- **Con subagentes**: un subagente con el artefacto cargado por caso. Si puedes, otro sin él como línea base.
- **Sin subagentes**: sigue tú el artefacto al pie de la letra, caso por caso. Declara el sesgo: conoces el artefacto y tu propio diagnóstico, así que tenderás a confirmar lo que ya pensabas. Es una comprobación de cordura, no una prueba.
- Con pocos casos, un fallo demuestra que el problema existe; un acierto no demuestra que no exista.

## 4. Si no puedes ejecutar

Entrega los casos listos en el formato de evals de skill-creator, una carpeta por caso bajo `evals/`:

```
evals/<nombre-del-caso>/
├── prompt.md      # bloque de ajustes y luego el prompt tal cual
├── case.yaml      # schema_version: "1.1", name, expected_outcome
└── graders/01-<regla>.md   # una regla comprobable por archivo
```

Ejemplo de grader:

```markdown
---
type: llm
focus: trace
weight: 1
---

La traza muestra una lectura de references/<archivo>.md antes de la primera respuesta al usuario.
```

Así el usuario puede ejecutarlos después con skill-creator o con `claude plugin eval`.
