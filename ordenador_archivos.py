#!/usr/bin/env python3
"""
Ordenador de archivos y notas de una carpeta.

Crea una carpeta de prueba (origen/) con 20 archivos mezclados (.txt, .csv,
.md, .jpg), los mueve a subcarpetas por extensión dentro de clasificado/ y
genera inventario.md con el resumen (conteo por tipo y total).

Sin librerías externas: solo os, random, pathlib.
Uso: python3 ordenador_archivos.py
"""
import os
import random
from pathlib import Path

BASE = Path(__file__).resolve().parent
ORIGEN = BASE / "origen"
CLASIF = BASE / "clasificado"
INVENTARIO = BASE / "inventario.md"

EXTENSIONES = ["txt", "csv", "md", "jpg"]
NOMBRES = [
    "notas_reunion", "pedidos_enero", "informe_q1", "foto_factura",
    "claves_acceso", "inventario_bodega", "lectura_semanal", "evidencia_entrega",
    "presupuesto", "datos_clientes", "cronica_lunes", "recibo_luz",
    "guia_operativa", "plantilla_precios", "resumen_dia", "captura_pantalla",
    "borrador_memo", "ventas_febrero", "bitacora", "imagen_almacen",
]


def crear_prueba():
    if ORIGEN.exists():
        # limpiar para demo reproducible
        for p in ORIGEN.rglob("*"):
            if p.is_file():
                p.unlink()
    else:
        ORIGEN.mkdir()
    random.seed(7)
    for nombre in NOMBRES:
        ext = random.choice(EXTENSIONES)
        p = ORIGEN / f"{nombre}.{ext}"
        p.write_text(f"Contenido de ejemplo para {nombre}\n", encoding="utf-8")


def clasificar():
    if CLASIF.exists():
        for p in CLASIF.rglob("*"):
            if p.is_file():
                p.unlink()
    else:
        CLASIF.mkdir()

    conteo = {}
    for p in ORIGEN.iterdir():
        if not p.is_file():
            continue
        ext = p.suffix.lstrip(".").lower() or "sin_ext"
        destino = CLASIF / ext
        destino.mkdir(exist_ok=True)
        p.rename(destino / p.name)
        conteo[ext] = conteo.get(ext, 0) + 1
    return conteo


def escribir_inventario(conteo):
    lineas = ["# Inventario de archivos clasificados", ""]
    lineas.append(f"- Origen: `origen/` · Destino: `clasificado/`")
    lineas.append(f"- Total de archivos procesados: **{sum(conteo.values())}**")
    lineas.append("")
    lineas.append("## Conteo por tipo")
    lineas.append("")
    lineas.append("| Extensión | Cantidad |")
    lineas.append("|-----------|---------:|")
    for ext in sorted(conteo):
        lineas.append(f"| {ext} | {conteo[ext]} |")
    lineas.append("")
    lineas.append("## Ubicación")
    lineas.append("")
    for ext in sorted(conteo):
        lineas.append(f"- `clasificado/{ext}/` → {conteo[ext]} archivo(s)")
    lineas.append("")
    INVENTARIO.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main():
    crear_prueba()
    conteo = clasificar()
    escribir_inventario(conteo)
    print(f"Carpeta de prueba con 20 archivos creada en origen/")
    print(f"Clasificados en clasificado/ por extensión")
    print(f"inventario.md generado con {sum(conteo.values())} archivos")


main()
