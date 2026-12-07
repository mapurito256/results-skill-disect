# Generación, validación y prueba de archivos base para agentes de IA en desarrollo de software

**Fecha de consulta:** 7 de diciembre de 2026
**Alcance:** skills (`SKILL.md`), archivos de contexto (`AGENTS.md`, `CLAUDE.md`), servidores y descripciones MCP, y metodologías guiadas por especificación.
**Método:** búsqueda web dirigida, no es una revisión sistemática. La mayoría de las fuentes son preprints de 2026. Las cifras vienen de la página o del resumen de cada fuente; en varios artículos no se leyó el texto completo. Las marcadas con † solo se vieron en resultados de búsqueda.

## 1. Conclusiones

1. **Añadir un archivo no garantiza mejora.** En tareas de ingeniería de software el efecto medio medido es casi nulo, aunque algunos archivos concretos ayudan o perjudican bastante.
2. **Que el agente termine la tarea no demuestra que el archivo esté bien.** Los agentes cumplen solo una parte de las instrucciones, siguen instrucciones obsoletas y aun así resuelven el problema.
3. **Generar una sola vez rinde menos que generar, probar y refinar**, aunque las ganancias del refinamiento pueden confundirse con la variación entre corridas.
4. **La revisión estática no sustituye la ejecución.** Sirve para formular hipótesis de fallo; confirmarlas exige correr el agente.
5. **En lo revisado no apareció un marco único** que cubra generar, validar, probar y mantener con trazabilidad.

## 2. ¿Ayudan estos archivos?

| Estudio | Qué midió | Resultado | Reserva |
|---|---|---|---|
| [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | CTXbench (138 casos) y SWE-bench Lite | No mejora en general y sube el costo más de 20 %. Generados por LLM: −0,5 a −2 puntos (no significativo). Escritos por desarrolladores: +2,4 % (p=21 %), y mejores que los de LLM (p=3,8 %) | Solo Python, una corrida por agente |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | 98 skills de software, 3.920 evaluaciones pareadas | 92 sin efecto significativo; media 76,6 % → 76,9 %; extremos +17,7 y −17,0 puntos | Preprint |
| [SkillsBench](https://arxiv.org/abs/2602.12670) | 87 tareas, 8 dominios, skills curadas | 33,9 % → 50,5 %. Rinden más las skills enfocadas (hasta tres módulos) | Multidominio, no solo software |
| [Probe-and-Refine](https://arxiv.org/abs/2606.20512) | Guía de repositorio afinada con bugs sintéticos | Sin guía 25,5 %, estática 28,3 %, refinada 33,0 % | Un modelo pequeño abierto |
| [Estructura de archivos](https://arxiv.org/abs/2605.10039) | 1.650 sesiones variando tamaño, posición, arquitectura y contradicciones | Sin efecto detectable en el cumplimiento | Instrucción objetivo trivial |

## 3. ¿Siguen los agentes las instrucciones?

| Estudio | Resultado |
|---|---|
| [Adherencia a instrucciones](https://arxiv.org/abs/2611.13709) | Cumplimiento medio de 59,8 % en 2.053 instrucciones verificables, con distribución bimodal. Los scripts de medición acertaron en 71,3 % de una muestra |
| [Skill Coverage](https://arxiv.org/abs/2606.20659) | Las trayectorias cubren solo entre 38,66 % y 45,51 % de las restricciones de las skills |
| [Archivos obsoletos que pisan el código](https://arxiv.org/abs/2610.30571) | El 90,1 % de las decisiones siguió el archivo obsoleto. Una frase que da prioridad al código existente hizo que el 91,4 % lo siguiera |
| [Deuda documental](https://arxiv.org/abs/2611.09802) | Un comando de pruebas obsoleto se usó en 78 de 80 corridas y el bug se corrigió en 79 de 80. En 732 corridas ningún agente corrigió el archivo |

## 4. Herramientas y métodos por etapa

### 4.1 Generación

| Recurso | Qué hace |
|---|---|
| [skill-creator](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) | Crea evaluaciones, compara a ciegas y ajusta la descripción para mejorar la activación |
| [Spec Kit](https://github.com/github/spec-kit) | Genera especificación, plan y tareas mediante comandos |
| [SkillAxe](https://arxiv.org/abs/2606.10546) | Autorrefinamiento de skills escritas por LLM; +28 % relativo en SkillsBench |
| [TRUSS](https://arxiv.org/abs/2608.17588) | Compuerta estática más agente sombra en entorno controlado, con trazas que devuelven cada fallo al contenido de la skill |
| [Optimización de skills de repositorio](https://arxiv.org/abs/2609.12742) | GEPA: +4,9 puntos, que los autores no logran separar de la variación entre corridas |
| [Code2Skill](https://arxiv.org/pdf/2609.05571)† y [Repo-To-Skill](https://arxiv.org/pdf/2609.02749)† | Sintetizan skills desde repositorios y las validan contra la evidencia del código |

### 4.2 Validación de formato (determinista)

| Recurso | Qué revisa |
|---|---|
| [`skills-ref validate`](https://agentskills.io/specification) | Frontmatter y nombres según la especificación Agent Skills |
| [agnix](https://github.com/agent-sh/agnix) | 787 reglas para `CLAUDE.md`, `AGENTS.md`, `SKILL.md`, hooks y MCP; autocorrección, LSP y GitHub Action. Proyecto joven (514 estrellas) |
| [`claude plugin validate`](https://code.claude.com/docs/en/plugin-evals.md) | Sintaxis y esquema de plugins |

`AGENTS.md` es [Markdown libre sin campos obligatorios](https://agents.md/), así que admite menos validación formal que una skill.

### 4.3 Auditoría de calidad (semántica)

- **[Smells en AGENTS.md](https://arxiv.org/abs/2606.15828)** (SCAM 2026): seis tipos con heurísticas de detección. En 100 repositorios: reglas propias de un linter 62 %, contexto inflado 42 %, contenido que debería ser skill 35 %.
- **[Smells en descripciones MCP](https://arxiv.org/abs/2602.14878):** 97,1 % de 856 herramientas tiene al menos uno. Mejorarlas sube el éxito 5,85 puntos (mediana), pero aumenta los pasos 67 % y empeora 16,67 % de los casos.
- **[SkillAudit](https://arxiv.org/abs/2610.18927):** detecta inconsistencias entre documento, código y entorno con verificadores deterministas y LLM, y adjudicación manual. No reporta precisión ni exhaustividad del detector.
- **[SkillCT](https://arxiv.org/abs/2610.38147):** estima un perfil de calidad sin ejecutar, a partir de skills similares. Correlación de Spearman entre 0,25 y 0,72 con la evaluación completa. No mide mejora en la tarea.

### 4.4 Seguridad

- [SkillSpector](https://github.com/NVIDIA/SkillSpector) (NVIDIA): 71 patrones, análisis estático y LLM opcional, salida SARIF.
- [Skills maliciosas](https://arxiv.org/abs/2602.06547) (USENIX Security 2026): 157 confirmadas entre 98.380 de dos registros.

### 4.5 Pruebas con ejecución

| Recurso | Cómo prueba |
|---|---|
| [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals.md) | Con y sin plugin, 3 corridas por defecto; calificadores deterministas (`regex`, `tool_used`, `tool_order`, `file_exists`) y con LLM; simulación de MCP; códigos de salida para CI. Solo plugins, desde la versión 2.1.269 |
| [Guía de OpenAI](https://developers.openai.com/blog/eval-skills) | `codex exec --json`, revisión de la traza, casos que deben y no deben activar la skill |
| [Agent Skills: evaluación](https://agentskills.io/skill-creation/evaluating-skills) | Procedimiento con `evals/evals.json`, con y sin skill |
| [ACES / SkillEvaluator](https://arxiv.org/abs/2608.20614) | Pruebas pareadas y métrica *Skill Lift* ([código](https://github.com/NVIDIA/SkillEvaluator)) |
| [Tessl task evals](https://tessl.io/blog/introducing-task-evals-measure-whether-your-skills-actually-work) | Genera escenarios y criterios, compara con y sin skill |
| [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) | Depura servidores MCP y llama herramientas; no evalúa el comportamiento del agente |

### 4.6 Metodologías de proceso

Una [comparación de seis marcos](https://arxiv.org/abs/2606.04967) (Spec Kit, OpenSpec, BMAD, entre otros) concluye que ninguno cubre con fuerza las seis dimensiones: especificación, contexto, roles, ejecución, validación y portabilidad. Un [estudio de un flujo con compuertas](https://arxiv.org/abs/2611.05094) señala como punto débil que el orquestador juzga sus propias comprobaciones (nueve funcionalidades, todas ejecutadas por los autores). Estas metodologías ordenan el trabajo del agente; no se vio que validen sus propios archivos de instrucciones.

## 5. Revisión estática frente a ejecución

- En ACES (62 skills), las puntuaciones estructural y de juez LLM no se correlacionan con la mejora real (ρ = −0,018 y −0,027). Entre sí apenas coinciden (ρ = 0,14).
- En SkillAudit (49 tareas, 3 modelos), cerca de dos tercios de las skills tenían inconsistencias. El agente cayó en el fallo en 30 %, 24 % y 12 % de las corridas según el modelo; reparar la inconsistencia mejoró la puntuación en +0,136, +0,085 y +0,023.

La lectura no es que auditar sea inútil: una inconsistencia concreta sí puede causar fallos. Lo que no sirve como medida de calidad es el **conteo o la nota** de una revisión estática, y el daño depende del modelo.

## 6. Vacíos

Son vacíos de esta búsqueda; pueden existir trabajos que no encontré.

1. **Fiabilidad del auditor.** No hallé mediciones de precisión y exhaustividad de auditores semánticos de skills fuera del ámbito de seguridad.
2. **Trazabilidad.** No hallé una cadena requisito → instrucción → prueba → evidencia. Skill Coverage es lo más cercano.
3. **Mantenimiento.** La obsolescencia está medida, pero no vi una herramienta madura que la detecte.
4. **Archivos de contexto.** Las herramientas de prueba revisadas se centran en skills y plugins.
5. **Sistemas de varias skills.** No busqué a fondo la auditoría de interacciones entre skills.

## 7. Propuesta de marco base

Esto es recomendación propia, no un resultado de la literatura.

| Etapa | Entrada → salida | Con qué |
|---|---|---|
| 1. Generar con procedencia | Repositorio y requisitos → archivos donde cada instrucción tiene ID y fuente | Plantilla propia, skill-creator |
| 2. Validar formato | Archivos → errores deterministas | agnix, `skills-ref` |
| 3. Auditar | Archivos → hipótesis de fallo, cada una con su regla comprobable | `skill-dissect`, `skill-group-dissect` |
| 4. Escanear seguridad | Archivos → riesgos | SkillSpector |
| 5. Probar | Reglas → resultados con y sin archivo, varias corridas, calificadores deterministas | `claude plugin eval`, Codex |
| 6. Medir cobertura | Trazas → instrucciones nunca ejercitadas | Enfoque de Skill Coverage |
| 7. Mantener | Cambio en el código → instrucciones afectadas y pruebas repetidas | CI |

### Qué implica para las skills de este repositorio

- El paso 5 de `skill-dissect` ya describe casos en el formato de `claude plugin eval` (`evals/<caso>/prompt.md`, `case.yaml`, `graders/`).
- La comprobación de referencias con `inv.py` falla en casos básicos; las reglas de formato conviene delegarlas a una herramienta determinista.
- Un veredicto basado solo en lectura debe presentarse como hipótesis, no como medida de rendimiento.

### Experimento posible

**Pregunta:** ¿los hallazgos de un auditor predicen fallos reales?

1. Sembrar defectos conocidos en skills y medir precisión y exhaustividad del auditor.
2. Tomar hallazgos sobre skills reales y escribir una tarea que active cada uno.
3. Comparar sin skill, original y reparada, con varias corridas y más de un modelo.
4. Reportar qué severidades se asocian con mejora al reparar.

El diseño de los pasos 2 y 3 sigue al de SkillAudit; el paso 1 cubre el vacío 1.
