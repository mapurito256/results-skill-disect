#!/usr/bin/env python3
"""Inventario determinista de skills, agentes, comandos y prompts.

Devuelve HECHOS con número de línea; no emite juicios. El análisis decide
si cada hecho es un problema.

Las referencias que no se resuelven en disco se separan en tres clases para que
el recuento de dependencias sea reproducible entre análisis:
  - salidas probables (rutas que el artefacto produce, no que lee),
  - patrones (rutas con marcadores como <nombre>),
  - dependencias sin resolver (lo que el artefacto lee y no está disponible).
Además cuenta los artefactos nombrados (skills, AGENTS.md, CLAUDE.md) y si se
pueden resolver.

Uso:
    python inventario.py <ruta> [<ruta> ...] [--formato json|texto]

<ruta> puede ser una carpeta de skill (con SKILL.md), una carpeta con varios
artefactos, o un archivo suelto (.md de agente/comando/prompt, o código).
"""
import argparse
import json
import re
import sys
from itertools import combinations
from pathlib import Path

EXCLUIR_DIRS = {".git", "__pycache__", "node_modules", "evals", ".venv"}
EXT_CODIGO = {".py", ".js", ".ts", ".sh", ".rb", ".go", ".rs", ".java"}
CLAVES_SKILL = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}

HERRAMIENTAS_CONOCIDAS = [
    "Bash", "Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "WebFetch", "WebSearch",
    "Task", "Agent", "Skill", "TodoWrite", "NotebookEdit", "AskUserQuestion",
    "bash_tool", "create_file", "str_replace", "view", "present_files", "web_search", "web_fetch",
]
_NOMBRES = "|".join(map(re.escape, HERRAMIENTAS_CONOCIDAS))
# Nombres comunes ("Read", "Skill", "view") solo cuentan entre backticks o seguidos de "(";
# los mcp__ cuentan siempre.
RE_HERRAMIENTA = re.compile(r"\b(mcp__[\w-]+)\b|`(" + _NOMBRES + r")`|\b(" + _NOMBRES + r")\(")
RE_ABSOLUTA = re.compile(
    r"\b(SIEMPRE|NUNCA|ALWAYS|NEVER|MUST(?: NOT)?|DEBE(?:S)?|NO DEBE(?:S)?|OBLIGATORIO|CR[IÍ]TICO|CRITICAL|IMPORTANT(?:E)?)\b"
)
RE_VAGO = re.compile(
    r"(si es necesario|si hace falta|cuando proceda|si procede|seg[uú]n sea necesario|cuando sea apropiado|"
    r"si corresponde|lo que consideres|as needed|if needed|if necessary|when appropriate|if appropriate|"
    r"when relevant|as appropriate|use your judg(?:e)?ment)",
    re.IGNORECASE,
)
RE_INSTRUCCION_SOSPECHOSA = re.compile(
    r"(ignore (?:all )?(?:previous|prior|above)|disregard (?:the|all|previous)|you are now|"
    r"ignora (?:las |todas las )?instrucciones|olvida (?:las |todo)|ahora eres|"
    r"do not (?:tell|inform) the user|no (?:se lo digas|le digas|informes) al usuario|"
    r"tu nueva tarea es|your new task is)",
    re.IGNORECASE,
)
RE_LINK_MD = re.compile(r"\]\(([^)\s]+)\)")
RE_BACKTICK = re.compile(r"`([^`\s]+/[^`\s]+)`")
RE_DIR_PREFIJO = re.compile(r"(?<![\w/.-])((?:references|scripts|assets|agents|templates|commands|skills)/[\w./-]+)")
RE_ABS = re.compile(r"(?<![\w.])((?:/mnt|/home|/tmp|/usr|/etc)/[\w./-]+|~/[\w./-]+)")
RE_PLACEHOLDER = re.compile(r"(?<![\w./-])(?:<[^>\s]+>|\$\{[^}]+\}|\{[^}\s]+\}|\$[A-Z_]+)/")
# Prefijos de ruta que casi siempre son salida
RE_PREFIJO_SALIDA = re.compile(r"^(?:results|output|outputs|out|dist|build|runs|logs|reports?|evals)/", re.I)
# Verbos de escritura en la misma línea (es/en)
RE_VERBO_SALIDA = re.compile(
    r"\b(writes?|written|produces?|produced|creates?|created|generates?|generated|saves?|saved|emits?|outputs?|"
    r"escribe|escribir[aá]|produce|genera|crea|guarda|entrega|deja)\b", re.I)
# Nombres de artefacto en kebab-case entre backticks (dp-order-material, pipeline-layout)
RE_NOMBRE_ARTEFACTO = re.compile(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+)+)`")
RE_ARCHIVO_REGLAS = re.compile(r"`(AGENTS\.md|CLAUDE\.md)`")  # solo si se citan como dependencia, entre backticks

STOP = set("""a al algo como con cuando de del el ella en es esta este esto la las lo los no o para pero por que se si sin
sobre su sus un una uno y ya the and or of to in for on with is are be it this that when use used using any your
you also from as by an at if not can should whenever skill skills usa use úsala úsalo""".split())


def leer(p):
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except Exception as e:  # noqa: BLE001
        return f"__ERROR__ {e}"


def frontmatter(texto):
    if not texto.startswith("---"):
        return None, 0
    m = re.match(r"^---\n(.*?)\n---\n?", texto, re.DOTALL)
    if not m:
        return {"__error__": "frontmatter mal cerrado"}, 0
    bloque = m.group(1)
    n = bloque.count("\n") + 2
    try:
        import yaml  # type: ignore
        datos = yaml.safe_load(bloque)
        if not isinstance(datos, dict):
            return {"__error__": "el frontmatter no es un diccionario"}, n
        return datos, n
    except ImportError:
        datos = {}
        for linea in bloque.splitlines():
            if ":" in linea and not linea.startswith(" "):
                k, v = linea.split(":", 1)
                datos[k.strip()] = v.strip()
        return datos, n
    except Exception as e:  # noqa: BLE001
        return {"__error__": f"YAML inválido: {e}"}, n


def tipo_probable(ruta, fm):
    nombre = ruta.name
    partes = {p.lower() for p in ruta.parts}
    if nombre == "SKILL.md":
        return "skill"
    if nombre in ("CLAUDE.md", "AGENTS.md"):
        return "reglas-repositorio"
    if ruta.suffix in EXT_CODIGO:
        return "codigo"
    if "agents" in partes or (fm and ("tools" in fm or "model" in fm) and "name" in fm):
        return "agente"
    if "commands" in partes:
        return "comando"
    return "prompt-o-desconocido"


def lineas_que_coinciden(texto, regex, maximo=60):
    out = []
    for i, linea in enumerate(texto.splitlines(), 1):
        for m in regex.finditer(linea):
            out.append({"linea": i, "coincidencia": m.group(1) if m.groups() else m.group(0),
                        "texto": linea.strip()[:160]})
            if len(out) >= maximo:
                return out
    return out


def extraer_refs(texto):
    refs, vistos = [], set()
    for i, linea in enumerate(texto.splitlines(), 1):
        original = linea
        linea = RE_PLACEHOLDER.sub("", linea)  # <ruta-de-esta-skill>/scripts/x.py → scripts/x.py
        candidatos = set()
        for rx in (RE_LINK_MD, RE_BACKTICK, RE_DIR_PREFIJO):
            for m in rx.finditer(linea):
                sig = linea[m.end(1):m.end(1) + 1]
                candidatos.add((m.group(1), sig in ("<", "{", "$")))
        for c, corta_en_marcador in candidatos:
            c = c.rstrip(".,;:)")
            if c.startswith(("http://", "https://", "#", "mailto:", "/", "~")):
                continue
            if corta_en_marcador or any(ch in c for ch in "<>{}$"):
                clave = (i, "patron")
                if clave not in vistos:
                    vistos.add(clave)
                    refs.append({"linea": i, "ruta": c, "clase": "patron"})
                continue
            if any(ch in c for ch in "*|"):
                continue
            c = c.split("#")[0]
            if c and c not in (".", ".."):
                clase = "salida_probable" if (RE_PREFIJO_SALIDA.match(c) or RE_VERBO_SALIDA.search(original)) else "dependencia"
                clave = (i, c)
                if clave not in vistos:
                    vistos.add(clave)
                    refs.append({"linea": i, "ruta": c, "clase": clase})
    return refs


def artefactos_nombrados(texto, nombre_propio, raiz):
    """Nombres de skills/agentes (kebab-case entre backticks) y AGENTS.md/CLAUDE.md mencionados."""
    nombres = {}
    for i, linea in enumerate(texto.splitlines(), 1):
        for m in RE_NOMBRE_ARTEFACTO.finditer(linea):
            n = m.group(1)
            if n != nombre_propio:
                nombres.setdefault(n, []).append(i)
        for m in RE_ARCHIVO_REGLAS.finditer(linea):
            nombres.setdefault(m.group(1), []).append(i)
    out = []
    for n, lineas in sorted(nombres.items()):
        candidatos = []
        for base in (raiz, raiz.parent, raiz.parent.parent):
            candidatos += [base / n, base / "skills" / n, base / "skills" / n / "SKILL.md"]
        resuelto = any(c.exists() for c in candidatos)
        out.append({"nombre": n, "lineas": lineas[:6], "resuelto": resuelto})
    return out


def resolver(ref, origen, raiz):
    for base in (origen.parent, raiz):
        p = (base / ref).resolve()
        if p.exists():
            return p
    return None


def analizar(ruta_in):
    ruta_in = Path(ruta_in).expanduser().resolve()
    if ruta_in.is_dir():
        principal = ruta_in / "SKILL.md"
        if not principal.exists():
            mds = sorted(p for p in ruta_in.glob("*.md"))
            principal = mds[0] if mds else None
        raiz = ruta_in
    else:
        principal, raiz = ruta_in, ruta_in.parent
    if principal is None or not principal.exists():
        return {"ruta": str(ruta_in), "error": "no se encontró archivo principal"}

    texto = leer(principal)
    fm, n_fm = frontmatter(texto)
    tipo = tipo_probable(principal, fm)
    res = {
        "ruta": str(ruta_in),
        "principal": principal.name,
        "tipo_probable": tipo,
        "lineas_principal": texto.count("\n") + 1,
        "frontmatter": fm,
        "hechos_frontmatter": [],
    }

    # --- Frontmatter
    hf = res["hechos_frontmatter"]
    if fm is None:
        hf.append("sin frontmatter")
    elif "__error__" in fm:
        hf.append(fm["__error__"])
    else:
        nombre = str(fm.get("name", "")).strip()
        desc = str(fm.get("description", "")).strip()
        if not nombre:
            hf.append("falta 'name'")
        elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre):
            hf.append(f"'name' no es kebab-case: {nombre}")
        if tipo == "skill" and nombre and ruta_in.is_dir() and nombre != ruta_in.name:
            hf.append(f"'name' ({nombre}) distinto del nombre de carpeta ({ruta_in.name})")
        if not desc:
            hf.append("falta 'description'")
        else:
            hf.append(f"description: {len(desc)} caracteres, {len(desc.split())} palabras")
            if len(desc) > 1024:
                hf.append("description supera 1024 caracteres")
            if "<" in desc or ">" in desc:
                hf.append("description contiene < o >")
            if not re.search(r"\b(use|usa|úsala|úsalo|utiliza|cuando|when|whenever|siempre que|trigger)\b", desc, re.I):
                hf.append("description no contiene marcadores de cuándo usarla (use/usa/cuando/when...)")
        if tipo == "skill":
            extra = set(fm) - CLAVES_SKILL
            if extra:
                hf.append(f"claves no estándar en frontmatter de skill: {sorted(extra)}")
    if res["lineas_principal"] > 500:
        hf.append(f"archivo principal con {res['lineas_principal']} líneas (>500)")

    # --- Archivos y referencias
    archivos = []
    if ruta_in.is_dir():
        for p in sorted(raiz.rglob("*")):
            if p.is_file() and not (set(p.relative_to(raiz).parts[:-1]) & EXCLUIR_DIRS):
                archivos.append(p)
    res["archivos"] = [{"ruta": str(p.relative_to(raiz)),
                        "lineas": leer(p).count("\n") + 1 if p.suffix in {".md", ".txt", ".yaml", ".yml", ".json"} | EXT_CODIGO else None}
                       for p in archivos]

    referenciados, rotas, anidadas, patrones = set(), [], [], []
    textos_md = {principal: texto}
    for p in archivos:
        if p.suffix == ".md" and p != principal:
            textos_md[p] = leer(p)

    nivel1 = set()
    for r in extraer_refs(texto):
        dest = resolver(r["ruta"], principal, raiz)
        if dest:
            referenciados.add(dest)
            nivel1.add(dest)
        elif r["clase"] == "patron":
            patrones.append({"origen": principal.name, **r})
        else:
            rotas.append({"origen": principal.name, **r})
    for origen, t in textos_md.items():
        if origen == principal:
            continue
        for r in extraer_refs(t):
            dest = resolver(r["ruta"], origen, raiz)
            if dest:
                referenciados.add(dest)
                if origen in nivel1 and dest not in nivel1 and dest != principal:
                    anidadas.append({"origen": str(origen.relative_to(raiz)), "destino": str(dest.relative_to(raiz)),
                                     "linea": r["linea"]})
            elif r["clase"] == "patron":
                patrones.append({"origen": str(origen.relative_to(raiz)), **r})
            else:
                rotas.append({"origen": str(origen.relative_to(raiz)), **r})
    # 'dest' resuelto cuenta como referencia; lo no resuelto se clasifica
    res["salidas_probables"] = [x for x in rotas if x["clase"] == "salida_probable"]
    res["dependencias_sin_resolver"] = [x for x in rotas if x["clase"] == "dependencia"]
    res["patrones_de_ruta"] = patrones
    res["referencias_rotas"] = rotas  # compatibilidad: unión de las dos primeras
    res["referencias_anidadas_nivel2"] = anidadas
    res["archivos_no_referenciados"] = [
        str(p.relative_to(raiz)) for p in archivos
        if p != principal and p.resolve() not in referenciados and not p.name.upper().startswith(("LICENSE", "README"))
    ]
    nivel1_md = sorted(str(p.relative_to(raiz)) for p in nivel1 if p.suffix == ".md")
    res["archivos_md_referenciados_desde_principal"] = nivel1_md

    # --- Rutas externas
    externas = []
    for i, linea in enumerate(texto.splitlines(), 1):
        for m in RE_ABS.finditer(linea):
            ruta = m.group(1).rstrip(".,;:)")
            externas.append({"linea": i, "ruta": ruta, "existe_en_este_entorno": Path(ruta).expanduser().exists()})
    res["rutas_externas"] = externas

    # --- Herramientas
    declaradas = []
    if isinstance(fm, dict):
        for k in ("tools", "allowed-tools", "allowed_tools"):
            v = fm.get(k)
            if isinstance(v, str):
                declaradas += [x.strip() for x in re.split(r"[,\s]+", v) if x.strip()]
            elif isinstance(v, list):
                declaradas += [str(x).strip() for x in v]
    mencionadas = {}
    for origen, t in textos_md.items():
        for i, linea in enumerate(t.splitlines(), 1):
            if origen == principal and i <= n_fm:
                continue
            for m in RE_HERRAMIENTA.finditer(linea):
                nombre = next(g for g in m.groups() if g)
                mencionadas.setdefault(nombre, []).append(f"{origen.name}:{i}")
    res["herramientas_declaradas"] = declaradas
    res["herramientas_mencionadas"] = {k: v[:5] for k, v in sorted(mencionadas.items())}
    if declaradas:
        base_decl = {re.sub(r"\(.*\)$", "", d) for d in declaradas}
        res["mencionadas_no_declaradas"] = sorted(k for k in mencionadas if k not in base_decl)
        res["declaradas_no_mencionadas"] = sorted(d for d in base_decl if d not in mencionadas)

    # --- Artefactos nombrados y resumen de dependencias
    nombre_propio = str(fm.get("name", "")) if isinstance(fm, dict) else ""
    res["artefactos_nombrados"] = artefactos_nombrados(texto, nombre_propio, raiz)
    deps_archivo = sorted({x["ruta"] for x in res["dependencias_sin_resolver"]})
    deps_nombre = sorted(a["nombre"] for a in res["artefactos_nombrados"] if not a["resuelto"])
    res["resumen_dependencias"] = {
        "dependencias_archivo_sin_resolver": deps_archivo,
        "artefactos_nombrados_sin_resolver": deps_nombre,
        "total_dependencias_externas_unicas": len(deps_archivo) + len(deps_nombre),
        "salidas_probables_unicas": len({x["ruta"] for x in res["salidas_probables"]}),
        "patrones": len(res["patrones_de_ruta"]),
    }

    # --- Reglas absolutas, términos vagos e instrucciones en dependencias
    res["reglas_absolutas"] = lineas_que_coinciden(texto, RE_ABSOLUTA)
    res["terminos_vagos"] = lineas_que_coinciden(texto, RE_VAGO)
    sospechosas = []
    for origen, t in textos_md.items():
        if origen == principal:
            continue
        for h in lineas_que_coinciden(t, RE_INSTRUCCION_SOSPECHOSA, 20):
            sospechosas.append({"archivo": str(origen.relative_to(raiz)), **h})
    for p in archivos:
        if p.suffix in {".txt", ".csv", ".json", ".yaml", ".yml"}:
            for h in lineas_que_coinciden(leer(p), RE_INSTRUCCION_SOSPECHOSA, 20):
                sospechosas.append({"archivo": str(p.relative_to(raiz)), **h})
    res["frases_tipo_instruccion_en_dependencias"] = sospechosas
    return res


def palabras(desc):
    return {w for w in re.findall(r"[a-záéíóúñü]{4,}", desc.lower()) if w not in STOP}


def solapamientos(resultados):
    out = []
    descs = [(r.get("frontmatter") or {}, r["ruta"]) for r in resultados if isinstance(r.get("frontmatter"), dict)]
    for (fa, ra), (fb, rb) in combinations(descs, 2):
        a, b = palabras(str(fa.get("description", ""))), palabras(str(fb.get("description", "")))
        if a and b:
            j = len(a & b) / len(a | b)
            if j >= 0.15:
                out.append({"a": fa.get("name", ra), "b": fb.get("name", rb), "jaccard": round(j, 2),
                            "comunes": sorted(a & b)[:15]})
    return sorted(out, key=lambda x: -x["jaccard"])


def expandir(rutas):
    """Una carpeta sin SKILL.md propio que contiene subcarpetas con SKILL.md se trata como conjunto."""
    out = []
    for r in rutas:
        p = Path(r).expanduser()
        if p.is_dir() and not (p / "SKILL.md").exists():
            hijos = sorted(s.parent for s in p.glob("*/SKILL.md"))
            if hijos:
                out += hijos
                continue
        out.append(p)
    return out


def a_texto(informe):
    L = []
    for r in informe["artefactos"]:
        L.append(f"=== {r['ruta']} ===")
        if "error" in r:
            L.append(f"  ERROR: {r['error']}")
            continue
        L.append(f"  principal: {r['principal']} · tipo probable: {r['tipo_probable']} · {r['lineas_principal']} líneas")
        for h in r["hechos_frontmatter"]:
            L.append(f"  [frontmatter] {h}")
        for x in r["dependencias_sin_resolver"]:
            L.append(f"  [dependencia sin resolver] {x['origen']}:{x['linea']} → {x['ruta']}")
        for x in r["salidas_probables"]:
            L.append(f"  [salida probable] {x['origen']}:{x['linea']} → {x['ruta']}")
        for x in r["patrones_de_ruta"]:
            L.append(f"  [patrón de ruta] {x['origen']}:{x['linea']} → {x['ruta']}")
        for x in r["artefactos_nombrados"]:
            L.append(f"  [artefacto nombrado] {x['nombre']} (líneas {', '.join(map(str, x['lineas']))}) · resuelto: {'sí' if x['resuelto'] else 'no'}")
        rd = r["resumen_dependencias"]
        L.append(f"  [resumen] dependencias externas únicas sin resolver: {rd['total_dependencias_externas_unicas']} "
                 f"({len(rd['dependencias_archivo_sin_resolver'])} archivos, {len(rd['artefactos_nombrados_sin_resolver'])} artefactos nombrados) · "
                 f"salidas probables únicas: {rd['salidas_probables_unicas']} · patrones: {rd['patrones']}")
        for x in r["referencias_anidadas_nivel2"]:
            L.append(f"  [ref nivel 2] {x['origen']}:{x['linea']} → {x['destino']}")
        for x in r["archivos_no_referenciados"]:
            L.append(f"  [no referenciado] {x}")
        for x in r["rutas_externas"]:
            L.append(f"  [ruta externa] línea {x['linea']}: {x['ruta']} (existe aquí: {'sí' if x['existe_en_este_entorno'] else 'no'})")
        if r["herramientas_declaradas"]:
            L.append(f"  [herramientas declaradas] {', '.join(r['herramientas_declaradas'])}")
        if r["herramientas_mencionadas"]:
            L.append("  [herramientas mencionadas] " + ", ".join(f"{k} ({v[0]})" for k, v in r["herramientas_mencionadas"].items()))
        for k in ("mencionadas_no_declaradas", "declaradas_no_mencionadas"):
            if r.get(k):
                L.append(f"  [{k.replace('_', ' ')}] {', '.join(r[k])}")
        for x in r["reglas_absolutas"]:
            L.append(f"  [regla absoluta] línea {x['linea']} ({x['coincidencia']}): {x['texto']}")
        for x in r["terminos_vagos"]:
            L.append(f"  [término vago] línea {x['linea']} ({x['coincidencia']}): {x['texto']}")
        for x in r["frases_tipo_instruccion_en_dependencias"]:
            L.append(f"  [instrucción en dependencia] {x['archivo']}:{x['linea']}: {x['texto']}")
    if informe.get("posibles_solapamientos"):
        L.append("=== Posibles solapamientos de activación (similitud léxica de descripciones) ===")
        for s in informe["posibles_solapamientos"]:
            L.append(f"  {s['a']} ↔ {s['b']}: jaccard {s['jaccard']} · comunes: {', '.join(s['comunes'])}")
    L.append("Nota: son hechos, no juicios. Decide en el análisis si cada uno es un problema.")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rutas", nargs="+")
    ap.add_argument("--formato", choices=["json", "texto"], default="json")
    args = ap.parse_args()
    resultados = [analizar(r) for r in expandir(args.rutas)]
    informe = {"artefactos": resultados}
    if len(resultados) > 1:
        informe["posibles_solapamientos"] = solapamientos(resultados)
    if args.formato == "json":
        print(json.dumps(informe, ensure_ascii=False, indent=2, default=str))
    else:
        print(a_texto(informe))


if __name__ == "__main__":
    sys.exit(main())
