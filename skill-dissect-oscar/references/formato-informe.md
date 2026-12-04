# Formato del informe

Usa esta estructura. Para artefactos pequeños puedes comprimir las secciones 1 a 3 en unos pocos párrafos y omitir los bloques marcados *(si aplica)*, pero conserva el orden. El orden es parte del método: el lector necesita el propósito antes que los fallos.

```markdown
# Disección: <nombre del artefacto>

**Tipo:** skill | orquestador | agente | comando | prompt de sistema | reglas de repositorio | código | mixto
**Inventario automático:** sí | no (solo texto pegado)

## 1. Descripción del artefacto
**Forma:** <tipo, líneas, n.º de archivos, idioma>

**Estructura:**
| Sección / bloque | Qué hace |
|---|---|
| ... | ... |
<si el orden de las secciones no es el de ejecución, dilo aquí>

**Archivos que lee:** ... · **Archivos que produce:** ...
**Dependencias:** <skills, agentes, scripts, herramientas> · **Inspeccionadas:** ... · **No accesibles:** ...
**Cobertura del análisis:** completa | parcial · <N> dependencias externas únicas, <M> inspeccionadas (cifra del `resumen_dependencias` del inventario)
**Entorno asumido (no cuenta como dependencia):** <herramientas del sistema, guard, subagentes, prefijos de shell>

## 2. Concepto
- **Propósito declarado:** ...
- **Idea central:** ...
- **Entradas → salidas:** ...
- **Supuestos explícitos:** ...
- **Supuestos implícitos:** ...
- **Contrato (promesa / instrucciones / herramientas):** ...

**Requisitos derivados** *(si aplica)*: neutrales, sin valoración.
| ID | Requisito | Origen |
|---|---|---|
| R01 | ... | SKILL.md:NN |

## 3. Recorrido
**Activación.** <caso típico, reformulado y near-miss: ¿se activa?>
1. <Paso>: qué hace el modelo · por qué lo puso el autor · ⚑ punto de interpretación si lo hay
2. ...
**Final.** <condición de parada y entrega>

**Mecanismos de cumplimiento** *(si aplica)*:
| Restricción | La hace cumplir |
|---|---|
| ... | instrucción al modelo · herramienta · guard externo · skill delegada · persona |

**Barrido de rutas excepcionales** *(si aplica)*: una línea por pregunta; «no aplica» donde no haya el elemento.
| Pregunta | Resultado |
|---|---|
| Límites y contadores | ... |
| Entradas insuficientes | ... |
| Puertas humanas | ... |
| Caminos degradados | ... |
| Interrupciones y orden de escrituras | ... |

## 4. Diagnóstico
**Veredicto.** <Una o dos frases: cumple su propósito / lo cumple parcialmente / no lo cumple, y la razón principal. Con cobertura parcial: «coherente en lo inspeccionado», nunca un «cumple» sin matiz.>
**Recuento.** Hallazgos: <n> confirmados · <n> probables · <n> no verificables · Conceptuales: <n> · De ejecución: <n> · Elementos U: <n> · Cobertura: <completa|parcial>

| # | Severidad | Tipo | Estado | Hallazgo (una línea) | Ubicación |
|---|---|---|---|---|---|
| H3 | Alta | Ejecución | Confirmado | ... | SKILL.md:42 |
<ordenada por severidad; numerada según el orden del recorrido>

**Matriz de requisitos** *(si aplica)*
| ID | Evaluación | Enlace |
|---|---|---|
| R01 | cubierto en el texto · conflicto · sin cubrir · no verificable | H# / U# / — |

### H1 · <título breve>
- **Ubicación:** archivo:línea
- **Comportamiento:** qué haría mal el modelo y cuándo
- **Escenario:** entrada o secuencia concreta que lo provoca (obligatorio en severidad media y alta)
- **Tipo / estado / severidad:** Ejecución · Probable · Media
- **Base textual / efecto:** <solo cuando difieren, p. ej. «base confirmada · efecto probable»>
- **Evidencia:** <cita breve o dato del inventario>
- **Lectura alternativa:** <solo en los probables>
- **Para decidirlo haría falta ver:** <solo en los no verificables>

## 5. Sondas (si las hubo)
| Regla comprobable | Caso | Esperado | Observado | Efecto en hallazgos |
|---|---|---|---|---|

## 6. Elementos no verificables y límites del análisis
**Elementos no verificables.** Preguntas sin escenario concreto, no hallazgos.
| ID | Pregunta | Evidencia que falta |
|---|---|---|
| U1 | ... | <archivo o hecho que lo decidiría> |

**Límites.** <Qué no se pudo inspeccionar, qué conclusiones dependen de ello, si las sondas las ejecutó el mismo analista y qué sesgo implica.>
```

## Reglas de redacción

- El veredicto abre la sección de diagnóstico, nunca el informe, y no debe contradecir la tabla. Si hay un hallazgo alto confirmado, el veredicto no puede ser «cumple».
- La descripción del artefacto y los requisitos derivados son neutrales: no adelantes juicios en ellos («la sección X está mal escrita»). Esos van al diagnóstico.
- Cita lo justo para ubicar el problema. No reproduzcas el artefacto entero.
- No incluyas reescrituras dentro de los hallazgos. Si el usuario pidió arreglos, van en una sección final titulada «Propuestas (fuera del diagnóstico)».
- Un solo idioma en todo el informe (el del usuario) y nada ajeno al método: sin preguntas de cortesía, sin pies de página de la interfaz.
- Si no hay hallazgos, la sección 4 dice «Sin desajustes con evidencia» y la sección 6 explica qué se comprobó.
- El recuento de la sección 4 debe coincidir con la tabla de hallazgos y con la lista U; la cifra de dependencias, con el inventario.
