#!/usr/bin/env python3
"""Extrae la tabla del Apéndice A (Plan Técnico Nacional de Radiodifusión
Sonora en FM, ANE) a CSV y SQLite.

Uso:
    python extraer_ane.py ApendiceAResolucion000111de2026.pdf \
        --db emisoras.db --csv emisoras.csv [--paginas 1-20] [--sep ","]
"""
import argparse
import csv
import logging
import re
import sqlite3
import sys
import unicodedata
from collections import Counter

import pdfplumber

NCOLS = 12
TABLE_SETTINGS = {
    "vertical_strategy": "lines",
    "horizontal_strategy": "lines",
    # Valores por defecto de pdfplumber; la calibración (págs. 1, 2, 280 y 561)
    # detectó exactamente 12 columnas sin necesidad de ajustarlos.
    "snap_tolerance": 3,
    "join_tolerance": 3,
    "intersection_tolerance": 3,
}

CAMPOS = [
    "clase_estacion", "departamento", "division_territorial", "tipo_division",
    "codigo_dane", "frecuencia_mhz", "potencia_kw", "estado_canal",
    "frecuencia_enlace_mhz", "distintivo_llamada", "num_divisiones_servicio",
    "codigos_dane_servicio",
]
COLUMNAS_CSV = ["id"] + CAMPOS + ["pagina"]

HEADER_KEYS = ("CLASE DE", "ESTACIÓN", "DEPARTAMENTO", "DIVISIÓN TERRITORIAL",
               "ÁREA DE SERVICIO", "NÚMERO DE DIVISIONES", "CÓDIGO DANE DE",
               "FRECUENCIA DE", "POTENCIA DE", "ESTADO DEL CANAL",
               "DISTINTIVO DE")
RE_CODIGO = re.compile(r"\d+")

log = logging.getLogger("extraccion")


# ----------------------------------------------------------------- utilidades
def normalizar(texto):
    """Mayúsculas y sin tildes (misma función que usa buscar_emisoras.py)."""
    if texto is None:
        return None
    nfd = unicodedata.normalize("NFD", texto)
    return "".join(c for c in nfd if not unicodedata.combining(c)).upper()


def limpiar(celda):
    if celda is None:
        return None
    s = re.sub(r"\s+", " ", celda).strip()
    return s or None


def a_float(valor, campo, pagina, raw):
    if valor is None:
        return None
    try:
        return float(valor.replace(",", "."))
    except ValueError:
        log.warning("p.%d | %s no numérico (%r) | fila: %r", pagina, campo, valor, raw)
        return None


def parse_paginas(spec, total):
    if not spec:
        return 1, total
    m = re.fullmatch(r"(\d+)(?:-(\d+))?", spec.strip())
    if not m:
        raise SystemExit(f"--paginas inválido: {spec!r} (use N o N-M)")
    ini = int(m.group(1))
    fin = int(m.group(2) or ini)
    if ini < 1 or fin < ini:
        raise SystemExit(f"--paginas inválido: {spec!r}")
    return ini, min(fin, total)


def es_encabezado_o_titulo(fila):
    """Detecta título, filas de encabezado (ambos niveles) y pie de página."""
    celdas = [c for c in (limpiar(x) for x in fila) if c]
    if not celdas:
        return True  # fila totalmente vacía
    texto = " ".join(celdas).upper()
    if texto.startswith("APÉNDICE A") or "SUBDIRECCIÓN DE GESTIÓN" in texto \
            or texto.startswith("TRD:"):
        return True
    # Los datos reales nunca contienen estas etiquetas en sus celdas.
    claves = sum(1 for c in celdas if any(c.upper().startswith(k) for k in HEADER_KEYS))
    return claves >= 1 and claves >= len(celdas) - 1 or claves >= 3


# ------------------------------------------------------------------ registros
def construir_registro(fila, pagina):
    """fila: lista de 12 celdas ya limpias (str|None) -> dict."""
    rec = dict(zip(CAMPOS, fila))
    rec["pagina"] = pagina
    rec["_raw"] = [list(fila)]
    rec["_codigos"] = []
    rec["_num_txt"] = rec["num_divisiones_servicio"]
    texto_codigos = rec["codigos_dane_servicio"]
    if texto_codigos:
        _agregar_codigos(rec, texto_codigos, pagina)
    return rec


def _agregar_codigos(rec, texto, pagina):
    for tok in RE_CODIGO.findall(texto):
        # El PDF omite el cero inicial en los códigos del área de servicio de
        # los departamentos 05 y 08 ("5001" por "05001"). Los códigos DANE
        # tienen 5 dígitos (municipio) u 8 (centro poblado): se restaura.
        # Solo si empieza por 5 u 8 (deptos. 05 y 08); otro caso es un código
        # truncado en la fuente y no se inventa: se deja para la advertencia.
        if len(tok) in (4, 7) and tok[0] in "58":
            tok = tok.zfill(len(tok) + 1)
            rec["_ceros_restaurados"] = rec.get("_ceros_restaurados", 0) + 1
        if len(tok) in (5, 8):
            rec["_codigos"].append(tok)
        else:
            log.warning("p.%d | código de servicio con longitud inesperada (%r) | fila: %r",
                        pagina, tok, rec["_raw"][0])


def fusionar(rec, fila, pagina):
    """Continuación de una fila partida: concatena códigos de área de servicio."""
    rec["_raw"].append(list(fila))
    otros = [c for i, c in enumerate(fila) if i != 11 and c]
    if otros:
        log.warning("p.%d | continuación con celdas inesperadas distintas de col. 12 | fila: %r",
                    pagina, fila)
    if fila[11]:
        _agregar_codigos(rec, fila[11], pagina)


def finalizar(rec):
    """Convierte tipos y valida. Devuelve el registro listo o None si no sirve."""
    pagina = rec["pagina"]
    raw = rec["_raw"] if len(rec["_raw"]) > 1 else rec["_raw"][0]

    rec["frecuencia_mhz"] = a_float(rec["frecuencia_mhz"], "frecuencia_mhz", pagina, raw)
    rec["potencia_kw"] = a_float(rec["potencia_kw"], "potencia_kw", pagina, raw)
    rec["frecuencia_enlace_mhz"] = a_float(
        rec["frecuencia_enlace_mhz"], "frecuencia_enlace_mhz", pagina, raw)

    f = rec["frecuencia_mhz"]
    if f is None or not 88 <= f <= 108:
        log.warning("p.%d | frecuencia_mhz fuera de 88-108 (%r) | fila: %r", pagina, f, raw)

    dane = rec["codigo_dane"]
    if dane and dane.isdigit() and len(dane) in (4, 7) and dane[0] in "58":
        log.info("p.%d | cero inicial restaurado en codigo_dane %r", pagina, dane)
        dane = rec["codigo_dane"] = dane.zfill(len(dane) + 1)
    if dane and dane.isdigit() and len(dane) not in (5, 8):
        log.warning("p.%d | codigo_dane con longitud inesperada (%r) | fila: %r", pagina, dane, raw)
    if not dane or not dane.isdigit():
        log.warning("p.%d | codigo_dane no numérico (%r) | fila: %r", pagina, dane, raw)

    num_txt = rec["_num_txt"]
    num = None
    if num_txt is not None:
        try:
            num = int(num_txt)
        except ValueError:
            log.warning("p.%d | num_divisiones_servicio no entero (%r) | fila: %r",
                        pagina, num_txt, raw)
    rec["num_divisiones_servicio"] = num

    codigos = rec["_codigos"]
    if num is None and not codigos:
        # Dato legítimo de la fuente (p. ej. canales proyectados): solo INFO.
        rec["_area_vacia"] = True
        log.info("p.%d | área de servicio vacía en el PDF (sin número ni códigos) | fila: %r",
                 pagina, raw)
    elif num is None or not codigos:
        log.warning("p.%d | área de servicio incompleta (num=%r, %d códigos) | fila: %r",
                    pagina, num, len(codigos), raw)
    elif num != len(codigos):
        log.warning("p.%d | num_divisiones_servicio=%s pero se extrajeron %d códigos | fila: %r",
                    pagina, num, len(codigos), raw)
    rec["codigos_dane_servicio"] = "|".join(codigos) if codigos else None

    rec["departamento_norm"] = normalizar(rec["departamento"])
    rec["division_norm"] = normalizar(rec["division_territorial"])
    return rec


# ----------------------------------------------------------------- extracción
def extraer(ruta_pdf, ini, fin):
    registros = []
    pendiente = None

    def emitir(rec):
        r = finalizar(rec)
        if r is not None:
            registros.append(r)

    with pdfplumber.open(ruta_pdf) as pdf:
        total = len(pdf.pages)
        fin = min(fin, total)
        for num in range(ini, fin + 1):
            page = pdf.pages[num - 1]
            try:
                tablas = page.extract_tables(TABLE_SETTINGS)
            except Exception as e:  # no detener la ejecución
                log.error("p.%d | error extrayendo tablas: %r", num, e)
                tablas = []
            if not tablas:
                log.warning("p.%d | no se detectó ninguna tabla", num)
            for tabla in tablas:
                for fila in tabla:
                    if len(fila) != NCOLS:
                        log.warning("p.%d | fila con %d columnas (se esperaban %d) | fila: %r",
                                    num, len(fila), NCOLS, fila)
                        continue
                    celdas = [limpiar(c) for c in fila]
                    if es_encabezado_o_titulo(fila):
                        continue
                    if not any(celdas[0:3]) and pendiente is not None:
                        fusionar(pendiente, celdas, num)
                        continue
                    if not any(celdas[0:3]):
                        log.warning("p.%d | continuación sin fila previa | fila: %r", num, fila)
                        continue
                    if pendiente is not None:
                        emitir(pendiente)
                    pendiente = construir_registro(celdas, num)
            page.flush_cache()
            if num % 50 == 0:
                print(f"  ... página {num}/{fin} ({len(registros)} filas)", flush=True)
        if pendiente is not None:
            emitir(pendiente)
    for i, r in enumerate(registros, 1):
        r["id"] = i
    restaurados = sum(r.get("_ceros_restaurados", 0) for r in registros)
    log.info("Ceros iniciales restaurados en %d códigos de área de servicio", restaurados)
    return registros


# --------------------------------------------------------------------- salida
def escribir_sqlite(ruta, registros):
    import os
    if os.path.exists(ruta):
        os.remove(ruta)
    con = sqlite3.connect(ruta)
    try:
        con.executescript("""
        CREATE TABLE emisoras (
          id INTEGER PRIMARY KEY,
          clase_estacion TEXT, departamento TEXT, division_territorial TEXT,
          tipo_division TEXT, codigo_dane TEXT, frecuencia_mhz REAL,
          potencia_kw REAL, estado_canal TEXT, frecuencia_enlace_mhz REAL,
          distintivo_llamada TEXT, num_divisiones_servicio INTEGER,
          codigos_dane_servicio TEXT,
          pagina INTEGER,
          departamento_norm TEXT,
          division_norm TEXT
        );
        CREATE TABLE area_servicio (
          emisora_id INTEGER REFERENCES emisoras(id),
          codigo_dane TEXT
        );
        CREATE INDEX ix_div ON emisoras(division_norm);
        CREATE INDEX ix_dep ON emisoras(departamento_norm);
        CREATE INDEX ix_dane ON emisoras(codigo_dane);
        CREATE INDEX ix_as ON area_servicio(codigo_dane);
        """)
        cols = COLUMNAS_CSV + ["departamento_norm", "division_norm"]
        filas = [tuple(r[c] for c in cols) for r in registros]
        servicio = [(r["id"], c) for r in registros for c in r["_codigos"]]
        with con:  # una sola transacción
            con.executemany(
                f"INSERT INTO emisoras ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
                filas)
            con.executemany(
                "INSERT INTO area_servicio (emisora_id, codigo_dane) VALUES (?, ?)", servicio)
    finally:
        con.close()


def escribir_csv(ruta, registros, sep):
    with open(ruta, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh, delimiter=sep)
        w.writerow(COLUMNAS_CSV)
        for r in registros:
            w.writerow(["" if r[c] is None else r[c] for c in COLUMNAS_CSV])


class _ContadorAdvertencias(logging.Handler):
    def __init__(self):
        super().__init__(logging.WARNING)
        self.n = 0

    def emit(self, record):
        self.n += 1


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--db", default="emisoras.db")
    ap.add_argument("--csv", default="emisoras.csv")
    ap.add_argument("--sep", default=",", help="separador del CSV (por defecto ',')")
    ap.add_argument("--paginas", help="rango de páginas, p. ej. 1-20 (por defecto todas)")
    ap.add_argument("--log", default="extraccion_errores.log")
    args = ap.parse_args()

    # El log va solo a archivo: las anomalías no se imprimen por stdout.
    log.setLevel(logging.INFO)
    fh = logging.FileHandler(args.log, mode="w", encoding="utf-8")
    fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    contador = _ContadorAdvertencias()
    log.addHandler(fh)
    log.addHandler(contador)
    log.propagate = False

    with pdfplumber.open(args.pdf) as pdf:
        total = len(pdf.pages)
    ini, fin = parse_paginas(args.paginas, total)
    print(f"Procesando páginas {ini}-{fin} de {total}...", flush=True)

    registros = extraer(args.pdf, ini, fin)
    escribir_sqlite(args.db, registros)
    escribir_csv(args.csv, registros, args.sep)

    print(f"\nTotal de filas: {len(registros)}")
    print("Filas por estado_canal:")
    for k, v in sorted(Counter(r["estado_canal"] or "(vacío)" for r in registros).items()):
        print(f"  {k}: {v}")
    print("Filas por departamento:")
    for k, v in sorted(Counter(r["departamento"] or "(vacío)" for r in registros).items()):
        print(f"  {k}: {v}")
    vacias = sum(1 for r in registros if r.get("_area_vacia"))
    print(f"Filas con área de servicio vacía en el PDF (INFO, no error): {vacias}")
    print(f"Advertencias en {args.log}: {contador.n}")
    print(f"Escrito: {args.db}, {args.csv}")


if __name__ == "__main__":
    sys.exit(main())
