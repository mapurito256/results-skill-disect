# Cobertura sistemática

Dos análisis independientes del mismo artefacto deberían encontrar los mismos fallos estructurales y calificarlos igual. Lo que más separa a dos lecturas es (1) qué fallos buscan, (2) cómo califican el mismo hecho y (3) cómo cuentan las dependencias. Este archivo fija los tres puntos para que el resultado no dependa del criterio de quien analiza.

## Índice
A. Requisitos derivados y matriz de alineación
B. Barrido de rutas excepcionales
C. Calibración de estados: la prueba de las dos lecturas
D. Hallazgo o elemento no verificable
E. Recuento y cobertura

---

## A. Requisitos derivados y matriz de alineación

Cuándo usarlo: artefactos con puertas, límites, estados o varios pasos encadenados (orquestadores, agentes con reglas de parada, flujos con aprobación humana). Para un comando de diez líneas, sáltalo.

**Derivar (paso 2b, neutral).** Extrae entre 8 y 20 requisitos del propio artefacto, sin criterio externo. Las fuentes, por orden de rendimiento:

1. Reglas con cuantificador: «nunca», «siempre», «solo», «como máximo», «al menos», «exactamente».
2. Condiciones de salida de cada paso y condiciones de parada del conjunto.
3. Promesas de la descripción y de la introducción (qué entrega, qué no hará).
4. Prohibiciones («do not», «no hagas»).

Cada requisito lleva un identificador (R01…), una frase corta y la línea de origen. No los valores: un requisito describe lo que debe ocurrir, no si ocurre.

**Evaluar (paso 4, juicio).** Para cada requisito, traza qué paso del recorrido lo implementa y asigna una sola etiqueta:

| Etiqueta | Significa |
|---|---|
| Cubierto en el texto | Hay una instrucción o ruta que lo implementa. No implica que se haya demostrado. |
| Conflicto | Otra instrucción del mismo artefacto lo impide en algún caso alcanzable. |
| Sin cubrir | Ningún paso lo implementa ni lo comprueba. |
| No verificable | Su implementación vive en algo que no pudiste ver. |

Regla de cierre: todo requisito en «Conflicto» o «Sin cubrir» enlaza con un hallazgo (H#), y todo «No verificable» con un elemento no verificable (U#). Un requisito sin enlace es un hueco del informe, no del artefacto.

---

## B. Barrido de rutas excepcionales

Los fallos de un flujo suelen vivir en los caminos que no son el feliz. Recórrelos todos con estas cinco preguntas. No son hallazgos por sí mismas: solo se convierten en hallazgo si produces un escenario concreto.

**1. Límites y contadores.** ¿Hay un tope global (rondas, reintentos, iteraciones, presupuesto)? Para cada procedimiento local de recuperación o bloqueo: ¿ofrece acciones que, aceptadas, superarían el tope? ¿Qué pasa exactamente cuando el contador llega al máximo en mitad de otro procedimiento? ¿Quién actualiza el contador y dónde (varias copias del estado sin autoridad)?

**2. Entradas insuficientes.** ¿Alguna condición de salida es obligatoria («al menos uno», «debe incluir») y depende de información que el usuario puede no dar? Si el artefacto prohíbe inventar o detenerse, ¿existe una salida alternativa (pregunta abierta, valor vacío marcado) para esa condición? Prueba con una entrada mínima de una línea.

**3. Puertas humanas.** Para cada aprobación, confirmación o directiva literal: ¿qué texto la activa exactamente?, ¿qué pasa con una respuesta ambigua?, ¿la aprobación queda ligada a la versión del contenido aprobado (hash, versión, fecha) o puede el contenido cambiar después?, ¿la directiva es válida en cualquier momento o solo en un estado?

**4. Caminos degradados.** ¿Existe una forma de cerrar o saltar algo sin cumplirlo (cierre forzado, valor por defecto, «unverified»)? Si es una decisión de diseño, no es defecto. Es hallazgo solo si lo que sale degradado no puede consumirlo el paso o artefacto siguiente.

**5. Interrupciones y orden de escrituras.** ¿Qué ocurre si el proceso se corta entre dos escrituras críticas (contador y registro, archivo y hash, estado y nota final)? ¿Hay una escritura que, al completarse, impide las siguientes (un guard, un estado terminal que bloquea escribir)? ¿Qué fuente manda al reanudar?

Si el artefacto no tiene ningún elemento de una pregunta (no hay contadores, no hay puertas), escribe «no aplica» y sigue. Que no aplique es información; omitir la pregunta no lo es.

---

## C. Calibración de estados: la prueba de las dos lecturas

El desacuerdo más frecuente entre análisis es llamar «confirmado» a un fallo que tiene una lectura alternativa viable. Para decidir el estado, separa dos cosas:

- **Base textual.** ¿Existen dos pasajes citables que se contradicen, o un pasaje que exige algo que otro impide, o un hecho del inventario? Eso es un hecho: se reporta como *Confirmada* con las dos citas.
- **Efecto.** ¿Qué hará el modelo? Eso es inferencia salvo que el texto no deje alternativa.

El **estado del hallazgo** es el del efecto. Para fijarlo, aplica la prueba:

1. Escribe la lectura más favorable al autor (la que salva el fallo).
2. ¿Es una lectura que un modelo razonable seguiría sin ayuda externa, y que el propio texto respalda?
   - **Sí** → *Probable*, con esa lectura en «Lectura alternativa».
   - **No** → *Confirmado*.
3. Si la lectura favorable depende de algo que no pudiste ver → *No verificable*, con lo que habría que ver.

En el informe escribe ambos ejes cuando difieran: «Base textual: confirmada · Efecto: probable». Así dos lectores que coinciden en el hecho y discrepan en el efecto ven exactamente dónde divergen.

Ejemplos genéricos:

| Situación | Base textual | Efecto | Estado |
|---|---|---|---|
| Regla A: «máximo 3 rondas». Procedimiento B: «el usuario puede pedir ajustes (cuentan como ronda)», sin mirar el contador. Otra sección dice que tras la ronda 3 se termina. | Confirmada | Un modelo que trate el tope como invariante global no ofrece la cuarta. | Probable |
| Regla A: «ejecuta siempre `x.sh`». El campo `tools` no incluye Bash. | Confirmada | No hay lectura que lo evite. | Confirmado |
| «Si es necesario, consulta el glosario.» | — | Depende de cómo interprete «necesario». | Probable (si importa) |
| Se menciona un guard externo que bloquea escrituras tras el estado terminal. No pudiste ver el guard. | Confirmada (hay dos instrucciones de escritura posteriores al estado terminal) | Depende del guard. | No verificable |

---

## D. Hallazgo o elemento no verificable

Un desajuste es **hallazgo** si puedes describir un comportamiento concreto y equivocado y un escenario que lo provoca. Si solo puedes formular una pregunta («¿la aprobación queda ligada a una versión?») y no puedes demostrar que la respuesta importe en este artefacto, es un **elemento no verificable (U#)**. Se lista con la evidencia que falta para decidirlo.

Reglas:
- Un hallazgo de estado *No verificable* sigue siendo hallazgo si hay escenario concreto. Un U# no tiene escenario.
- Un U# puede promoverse a hallazgo si una sonda o un archivo posterior aporta la evidencia.
- No conviertas U# en hallazgos para engrosar el informe, ni escondas hallazgos en U# para evitar discutir su severidad.

---

## E. Recuento y cobertura

El inventario devuelve un `resumen_dependencias`. Úsalo tal cual para la línea de cobertura, sin recontar a mano:

- **Dependencias externas únicas** = archivos de apoyo sin resolver + artefactos nombrados sin resolver (skills, agentes, `AGENTS.md`, `CLAUDE.md`).
- Las **salidas probables** no son dependencias y no cuentan como referencias rotas.
- Los **patrones** (`skills/<nombre>/SKILL.md`) no son archivos: se mencionan solo como hecho.
- Dependencias que **no aparecen en el inventario** (herramientas del sistema como `jq`, un guard, subagentes) se listan aparte como entorno, no se suman al total.

**Cobertura del análisis:** *completa* si todas las dependencias que el comportamiento necesita se pudieron inspeccionar; *parcial* si no. Indica «N dependencias externas, M inspeccionadas». Con cobertura parcial el veredicto nunca puede ser «cumple» sin matiz: como mucho «coherente en lo inspeccionado».
