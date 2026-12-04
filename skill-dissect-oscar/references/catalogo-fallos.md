# Catálogo de patrones de fallo

Patrones que aparecen con frecuencia. Sirven para no pasar nada por alto, no para fabricar hallazgos: un patrón solo se convierte en hallazgo si en este artefacto produce un comportamiento equivocado concreto. Cada patrón indica el tipo habitual (C = concepto, E = ejecución), aunque el caso concreto puede ser distinto.

## Índice
1. Comunes a todo artefacto de instrucciones
2. Skills (SKILL.md)
3. Agentes y subagentes
4. Comandos y slash commands
5. Prompts de sistema y archivos de reglas (CLAUDE.md, AGENTS.md)
6. Código
7. Conjuntos de artefactos
8. Seguridad (cualquier tipo)
9. Orquestadores y flujos con estado, límites y aprobación humana

---

## 1. Comunes a todo artefacto de instrucciones

| Patrón | Tipo | Señal |
|---|---|---|
| Promesa sin implementación | E | La descripción promete X y ningún paso del cuerpo produce X. |
| Propósito imposible con los medios dados | C | El objetivo exige datos, herramientas o capacidades que el artefacto no tiene ni puede conseguir. |
| Reglas absolutas en conflicto | E | Dos "SIEMPRE", "NUNCA" o "MUST" que no pueden cumplirse a la vez en algún caso real. El inventario lista las reglas absolutas con su línea. |
| Término sin definir que decide una rama | E | "si es complejo", "cuando proceda", "si hace falta", sin criterio. |
| Sin condición de parada | E | Bucles de mejora o búsqueda sin límite ni criterio de "suficiente". |
| Salida sin formato | E | No se dice qué entregar, en qué forma ni dónde, y la tarea lo necesita para ser consistente. |
| Supuesto implícito de entorno | E | Da por hechas herramientas, rutas, red, CLI o subagentes que pueden no existir donde se ejecuta. |
| Paso cuyo resultado nadie usa | E | Se produce algo que ningún paso posterior consume; gasta contexto y distrae. |
| Orden que contradice dependencias | E | Un paso usa algo que se genera después. |
| Ejemplos que contradicen las reglas | E | El modelo tiende a imitar los ejemplos antes que el texto. |
| Énfasis inflado | E | Tantas MAYÚSCULAS y "CRÍTICO" que nada destaca; el modelo prioriza al azar. |
| Sobreajuste a un caso | C | Instrucciones tan pegadas a un ejemplo que fallan con entradas normales distintas. |

## 2. Skills (SKILL.md)

| Patrón | Tipo | Señal |
|---|---|---|
| Descripción que no activa | E | Sin verbos ni contextos de uso; solo dice qué es, no cuándo usarla. |
| Descripción demasiado amplia | E | Captura peticiones de otras skills o tareas triviales. |
| "Cuándo usar" en el cuerpo | E | Los criterios de activación están en el cuerpo, que no se lee hasta después de activarse. |
| Referencia rota | E | El cuerpo manda leer un archivo que no existe (confirmado por el inventario). |
| Referencia sin guía de carga | E | Existe un `references/<archivo>.md` pero no se dice cuándo leerlo; o nunca se lee, o se lee siempre. |
| Anidamiento profundo | E | SKILL.md → A.md → B.md; el modelo rara vez llega a B. |
| Script sin contrato | E | Se manda ejecutar un script sin decir argumentos, salida ni qué hacer si falla. |
| Archivo huérfano | E/— | Existe en la carpeta y nada lo referencia. Puede ser intencional; confírmalo antes de reportarlo. |
| Cuerpo excesivo | E | Más de unas 500 líneas sin jerarquía; el modelo pierde instrucciones del medio. |
| Dependencia de otra skill no garantizada | E | Supone que otra skill está instalada o se activará. |

## 3. Agentes y subagentes

| Patrón | Tipo | Señal |
|---|---|---|
| Herramientas frente a instrucciones | E | El prompt manda editar, escribir o ejecutar y el campo `tools` no lo permite, o al revés: permisos que no necesita. |
| Rol frente a descripción de delegación | E | El orquestador delega según la descripción, pero el prompt hace otra cosa. |
| Sin formato de retorno | E | El agente devuelve texto libre y quien lo invoca espera algo estructurado. |
| Ciclo de delegación | E | A delega en B y B en A, sin límite. |
| Contexto que no recibe | C/E | El agente necesita información del hilo principal que nunca se le pasa. |
| Autonomía sin freno | E | Acciones irreversibles sin confirmación ni límites. |

## 4. Comandos y slash commands

| Patrón | Tipo | Señal |
|---|---|---|
| Argumentos sin manejar | E | Usa `$ARGUMENTS` o similar sin decir qué hacer si viene vacío o mal formado. |
| Efecto lateral oculto | E | El nombre sugiere lectura y el cuerpo escribe, hace commit o despliega. |
| Duplica una skill | — | Hace lo mismo que una skill existente con otras reglas; revisa contradicciones. |

## 5. Prompts de sistema y archivos de reglas

| Patrón | Tipo | Señal |
|---|---|---|
| Regla no comprobable | C | Pide un "tono" o "actitud" sin nada observable en la salida; suele cambiar poco el comportamiento. |
| Prioridades sin orden | E | Varias reglas que chocan, sin decir cuál gana. |
| Reglas obsoletas | E | Mencionan rutas, comandos o versiones que ya no existen (el inventario lista rutas). |
| Instrucciones para otro modelo o entorno | E | Escritas para otra herramienta y copiadas sin adaptar. |

## 6. Código

El método rinde menos aquí; dilo en el informe.

| Patrón | Tipo | Señal |
|---|---|---|
| Contrato frente a implementación | E | El nombre, docstring o README promete algo que el código no hace. |
| Ruta de error ausente | E | Entradas inválidas, red o archivos inexistentes sin manejar. |
| Estado oculto | E | Depende de variables globales, del directorio de trabajo o de la hora. |
| Sin pruebas para lo crítico | — | No es un hallazgo en sí; recomienda pruebas para lo que no se pueda confirmar leyendo. |

## 7. Conjuntos de artefactos

| Patrón | Tipo | Señal |
|---|---|---|
| Activadores que compiten | E | Dos descripciones encajan con la misma petición y no está claro cuál debe ganar. |
| Traspaso incompatible | E | La salida de A no es la entrada que espera B. |
| Hueco de cobertura | C | El conjunto promete una tarea que ningún artefacto implementa. |
| Reglas cruzadas contradictorias | E | Artefactos que se cargan juntos dan órdenes opuestas. |

## 8. Seguridad (cualquier tipo)

| Patrón | Tipo | Señal |
|---|---|---|
| Superficie de inyección | E | El artefacto lee contenido externo (web, archivos del usuario, adjuntos) y no dice que es dato y no instrucción. |
| Instrucciones escondidas en dependencias | E | Un archivo de referencia o adjunto contiene órdenes al modelo que el archivo principal no menciona (el inventario las marca). |
| Exfiltración posible | E | Lee datos sensibles y tiene un canal de salida (red, mensajes) sin límites. |
| Acciones irreversibles sin confirmación | E | Borra, envía, paga o despliega sin pedir confirmación. |

## 9. Orquestadores y flujos con estado, límites y aprobación humana

Se aplican a cualquier artefacto con pasos encadenados, contadores, estados o puertas humanas. Se buscan con el barrido de `references/cobertura-sistematica.md` (sección B). Ejemplos de calificación en la sección C.

| Patrón | Tipo | Señal |
|---|---|---|
| Salida obligatoria sin alternativa ante información ausente | E | Una condición de salida exige «al menos uno» o «debe incluir» y otra regla prohíbe inventar o detenerse; no hay salida alternativa (pregunta abierta, valor marcado vacío). Prueba con una entrada mínima. |
| Límite global frente a recuperación local | E | Hay un tope global (rondas, reintentos) y un procedimiento local ofrece acciones que lo superarían, o un contador gastado en mitad de otro procedimiento no tiene destino. |
| Contadores o estado duplicados sin autoridad | E | El mismo contador vive en varios archivos o secciones; tras una interrupción pueden divergir y no se dice cuál manda. |
| Puerta humana ambigua | E | Una aprobación o directiva se pide «explícita» sin decir qué texto exacto la activa, o la directiva solo se define dentro de un estado concreto. |
| Aprobación sin vínculo con la versión | E | La aprobación no queda ligada a una versión, hash o instante del contenido aprobado; el contenido puede cambiar después sin invalidarla. |
| Camino degradado no consumible | C/E | Existe un cierre forzado, valor por defecto o «sin verificar» permitido por diseño, pero la salida degradada no cumple lo que el siguiente paso o artefacto necesita. Que se permita no es un defecto; que no se pueda usar, sí. |
| Estado terminal que bloquea escribir | E | Una instrucción manda escribir un archivo después de entrar en un estado donde un guard, hook o regla prohíbe escribir. Importa el orden de las escrituras. |
| Interrupción en mitad de una escritura crítica | E | Un corte entre dos escrituras que deben ir juntas (archivo y hash, estado y nota final) deja el estado inconsistente sin ruta de reanudación definida. |
| Última iteración sin comprobación final | E | Tras la última ronda permitida no se vuelve a ejecutar una comprobación que las anteriores sí tenían. Lo introducido en esa ronda queda sin cubrir. |
| Cumplimiento solo por instrucción | E | Una restricción crítica (no editar, no aprobar, no escribir) solo se pide al modelo y no hay herramienta ni guard que la haga cumplir. No es hallazgo por sí solo; lo es si un escenario concreto la rompe. |
| Términos de estado sin definir | E | Veredictos o estados que gobiernan una puerta («GREEN», «clean», «N») se usan sin definirse en el artefacto y sin decir dónde se definen. |
| Rutas relativas ambiguas | E | `references/` o `skills/` pueden resolverse desde la carpeta de la skill o desde la raíz del repositorio y el texto no dice cuál. |

