# Ordenador de archivos y notas de una carpeta

Script en Python (solo librería estándar) que clasifica una carpeta con archivos
mezclados en subcarpetas por extensión y deja un inventario en Markdown.

## Qué hace

- Crea `origen/` con 20 archivos de prueba mezclados (`.txt`, `.csv`, `.md`, `.jpg`).
- Mueve cada archivo a `clasificado/<extension>/`.
- Escribe `inventario.md` con el total procesado, una tabla de conteo por
  extensión y la ubicación de cada grupo.

## Requisitos

Python 3.8 o superior. Sin dependencias externas.

## Uso

```bash
python3 ordenador_archivos.py
```

Salida esperada:

```
Carpeta de prueba con 20 archivos creada en origen/
Clasificados en clasificado/ por extensión
inventario.md generado con 20 archivos
```

## Advertencia

El script **vacía** `origen/` y `clasificado/` en cada ejecución para que la demo
sea reproducible. No lo apuntes a una carpeta con datos que quieras conservar sin
cambiar esa parte del código.

## Licencia

MIT
