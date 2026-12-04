# Emisoras FM – Apéndice A (ANE, Res. 111 de 2026)

Instalación:

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt

Extracción (PDF → `emisoras.db` + `emisoras.csv` + `extraccion_errores.log`):

    python extraer_ane.py ApendiceAResolucion000111de2026.pdf --db emisoras.db --csv emisoras.csv
    python extraer_ane.py ApendiceAResolucion000111de2026.pdf --paginas 1-20 --sep ";"

Búsqueda (sin distinguir mayúsculas ni tildes; parcial por defecto, `--exacto` para exacta;
varios filtros se combinan con AND; `--dane` busca también en el área de servicio):

    python buscar_emisoras.py --municipio leticia
    python buscar_emisoras.py --departamento antioquia --municipio "santa fe"
    python buscar_emisoras.py --dane 05001
    python buscar_emisoras.py --municipio medellin --exacto

Código de salida del buscador: 0 con resultados, 1 sin coincidencias.

Notas sobre la fuente: el PDF omite el cero inicial en algunos códigos DANE de Antioquia y
Atlántico (`5001` por `05001`); el extractor lo restaura. Algunas filas traen el área de servicio
vacía y la fila de Santa Marta (p. 347) trae 40 de 57 códigos; ver el log.
