# Cifrado César — Taller 1 de Ciberseguridad (SI3006)

Universidad EAFIT — Punto 4: *Cifrado y programación*

Script en Python que permite **cifrar y descifrar** texto usando el método
criptográfico **César**, escogiendo libremente la **llave numérica** (desplazamiento).

## Requisitos

Python 3.8 o superior. No requiere librerías externas.

## Uso

### Modo línea de comandos

```bash
python3 cesar.py cifrar      -k 3 -t "Hola Mundo"      # -> Krod Pxqgr
python3 cesar.py descifrar   -k 3 -t "Krod Pxqgr"      # -> Hola Mundo
python3 cesar.py fuerzabruta      -t "Sh jshcl lz zptwsl"
```

| Argumento | Descripción |
|---|---|
| `cifrar` / `descifrar` / `fuerzabruta` | Operación a realizar |
| `-t`, `--texto` | Texto de entrada |
| `-k`, `--llave` | Llave numérica (entero; admite negativos y > 26) |

### Modo interactivo

```bash
python3 cesar.py
```

Muestra un menú con las opciones de cifrar, descifrar y fuerza bruta.

## Funcionamiento

El cifrado César es una **sustitución monoalfabética** que desplaza cada letra
*k* posiciones en el alfabeto:

- Cifrar:    `C = (P + k) mod 26`
- Descifrar: `P = (C − k) mod 26`

Características de la implementación:

- Conserva mayúsculas y minúsculas.
- Los caracteres no alfabéticos (espacios, dígitos, signos) no se modifican.
- La llave se normaliza con `mod 26`, por lo que `k = 29` equivale a `k = 3` y
  se admiten llaves negativas.
- Incluye un modo de **criptoanálisis por fuerza bruta** que recorre las 25
  llaves posibles, evidenciando la debilidad del algoritmo.

## Pruebas

Las evidencias de las 5 pruebas realizadas están en [`evidencia_pruebas.txt`](evidencia_pruebas.txt).

| # | Caso | Entrada | k | Salida |
|---|---|---|---|---|
| 1 | Cifrado básico | `Hola Mundo` | 3 | `Krod Pxqgr` |
| 2 | Descifrado / reversibilidad | `Krod Pxqgr` | 3 | `Hola Mundo` |
| 3 | Llave fuera de rango | `Hola Mundo` | 29 | `Krod Pxqgr` |
| 4 | Números y signos | `Universidad EAFIT 2026 - Ciberseguridad!` | 13 | `Havirefvqnq RNSVG 2026 - Pvorefrthevqnq!` |
| 5 | Llave negativa | `Ataque al amanecer` | −5 | `Vovlpz vg vhvizxzm` |

## Nota académica

Este código se desarrolló con fines exclusivamente académicos. El cifrado César
**no es seguro** y no debe usarse para proteger información real.
