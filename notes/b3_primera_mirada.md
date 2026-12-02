# b = 3, dos operandos: colapso a {Z,I,O} (corrección)

Fecha: 2026-12-02. Esta nota corrige la primera mirada del mismo día.

## El error

La primera versión modelaba mal el caso: con dos operandos el
acarreo nunca llega a 2. En cualquier base,
`(b−1)+(b−1)+1 = 2b−1 < 2b`, así que el acarreo es siempre 0 o 1.
La cota general es `k−1` para `k` operandos, no `b−1`. La frase
"hasta `b−1`, como debe ser" era incorrecta, y contradecía lo ya
anotado ("con `k` operandos el acarreo llega a `k−1`").

## Con q ∈ {0,1}, b = 3 colapsa a {Z,I,O}

Verificado (`verificar_k3.py`, chequeo 0):

| s | f(q) = (f(0), f(1)) | clase |
|---|---|---|
| 0, 1 | (0, 0) | Z (mata) |
| 2 | (0, 1) | I (propaga) |
| 3, 4 | (1, 1) | O (genera) |

La barrera real es `{(0,0), (0,1), (1,0)}`: los pares con `s ≤ 1`,
no solo `(0,0)`. Es exactamente `{Z,I,O}`, ya verificado como
independiente de la base.

## Qué era artefacto

- La columna `q = 2` de la tabla anterior y las funciones "no
  afines": con `q ∈ {0,1}` toda función de dos puntos es afín.
- Los 63 resúmenes con L ≤ 4 y la ley con `δ` en 3 valores: en buena
  parte artefactos del estado inalcanzable `q = 2`.

## Lo que sobrevive: el lema del escalón

El lema del escalón sigue siendo válido como argumento, pero su
contenido vive en `k ≥ 3` operandos, donde `q` toma 3 o más valores.
El salto de `⌊(s+q)/b⌋` en `q` ocurre a lo sumo una vez mientras `q`
tome a lo sumo `b+1` valores (`k ≤ b+1`); puede ocurrir dos veces
desde `k = b+2` (ver `k3_primera_mirada.md`, §5). El caso `k = 3` es
el primero con contenido, y el prefijo propagante sigue gobernando
`F` ahí.
