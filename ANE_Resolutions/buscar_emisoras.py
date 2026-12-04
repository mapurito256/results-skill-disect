#!/usr/bin/env python3
"""Buscador de emisoras FM (Apéndice A, ANE) sobre emisoras.db.

Ejemplos:
    python buscar_emisoras.py --municipio leticia
    python buscar_emisoras.py --departamento antioquia --municipio "santa fe"
    python buscar_emisoras.py --dane 05001
    python buscar_emisoras.py --municipio medellin --exacto
    python buscar_emisoras.py --departamento amazonas --estado proyectado
"""
import argparse
import os
import sqlite3
import sys
import unicodedata


ESTADOS = ("ASIGNADO", "PROYECTADO")


def normalizar(texto):
    """Mayúsculas y sin tildes (igual que las columnas *_norm de extraer_ane.py)."""
    nfd = unicodedata.normalize("NFD", texto.strip())
    return "".join(c for c in nfd if not unicodedata.combining(c)).upper()


def construir_consulta(args):
    where, params = [], []
    if args.municipio:
        if args.exacto:
            where.append("e.division_norm = ?")
            params.append(normalizar(args.municipio))
        else:
            where.append("e.division_norm LIKE ?")
            params.append(f"%{normalizar(args.municipio)}%")
    if args.departamento:
        if args.exacto:
            where.append("e.departamento_norm = ?")
            params.append(normalizar(args.departamento))
        else:
            where.append("e.departamento_norm LIKE ?")
            params.append(f"%{normalizar(args.departamento)}%")
    if args.dane:
        dane = args.dane.strip()
        where.append("(e.codigo_dane = ? OR EXISTS (SELECT 1 FROM area_servicio a "
                     "WHERE a.emisora_id = e.id AND a.codigo_dane = ?))")
        params += [dane, dane]
    if args.estado:
        where.append("e.estado_canal = ?")
        params.append(args.estado)
    sql = ("SELECT e.* FROM emisoras e WHERE " + " AND ".join(where) +
           " ORDER BY e.departamento_norm, e.division_norm, e.frecuencia_mhz, e.id")
    return sql, params


def fmt(valor, unidad=""):
    if valor is None:
        return "—"
    return f"{valor:g} {unidad}".strip() if isinstance(valor, float) else f"{valor} {unidad}".strip()


def imprimir(i, r):
    codigos = (r["codigos_dane_servicio"] or "").split("|") if r["codigos_dane_servicio"] else []
    area = ", ".join(codigos) if codigos else "—"
    print(f"[{i}] {r['division_territorial']} ({r['departamento']}) – {r['tipo_division']} "
          f"– DANE {r['codigo_dane']}")
    print(f"    Clase: {fmt(r['clase_estacion'])} | Frecuencia: {fmt(r['frecuencia_mhz'], 'MHz')} "
          f"| Potencia: {fmt(r['potencia_kw'], 'kW')}")
    print(f"    Estado: {fmt(r['estado_canal'])} | Enlace: {fmt(r['frecuencia_enlace_mhz'], 'MHz')} "
          f"| Distintivo: {fmt(r['distintivo_llamada'])}")
    print(f"    Área de servicio: {fmt(r['num_divisiones_servicio'])} división(es): {area} "
          f"| Página: {r['pagina']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--municipio", help="municipio o división territorial")
    ap.add_argument("--departamento")
    ap.add_argument("--dane", help="código DANE (emisora o área de servicio)")
    ap.add_argument("--estado", type=lambda s: normalizar(s), choices=ESTADOS,
                    help="estado del canal: ASIGNADO o PROYECTADO (no distingue mayúsculas)")
    ap.add_argument("--exacto", action="store_true",
                    help="coincidencia exacta en lugar de parcial (LIKE %%texto%%)")
    ap.add_argument("--db", default="emisoras.db")
    args = ap.parse_args()

    if not (args.municipio or args.departamento or args.dane or args.estado):
        ap.error("se requiere al menos un filtro: --municipio, --departamento, --dane o --estado")
    if not os.path.exists(args.db):
        print(f"No existe {args.db}. Ejecute primero extraer_ane.py.", file=sys.stderr)
        return 2

    con = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        sql, params = construir_consulta(args)
        filas = con.execute(sql, params).fetchall()
    finally:
        con.close()

    if not filas:
        print("Sin coincidencias.")
        return 1
    for i, r in enumerate(filas, 1):
        imprimir(i, r)
        print()
    print(f"Total de resultados: {len(filas)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
