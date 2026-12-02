# Autómata incremental (CRA) de la terna (R, K, J) — acarreos binarios

Fecha: 2026-12-02. Verificación por fuerza bruta:
`verificar_automata.py` (todas las palabras sobre {Z,I,O} con L ≤ 6,
1093 palabras; 36 estados de L ≤ 5).

Esto cierra el punto pendiente del §7 de `suficiencia_terna.md`:
la actualización incremental como autómata explícito.

## 1. El autómata

Estado: la terna `(R, K, J)`. Estado inicial: `(∅, 0, 0)` (palabra vacía).
Se lee la palabra de abajo arriba (del dígito menos significativo al
más significativo, el orden en que llega el acarreo) y cada símbolo
nuevo se incorpora con **una sola operación ⊗**, sin reescanear la
palabra: estado nuevo = estado ⊗ 𝔖(letra). Es O(1) por símbolo y el
estado tiene siempre tres componentes, sea cual sea la longitud.

Ternas de una letra (por simulación directa del costo):

| letra | 𝔖(letra) |
|---|---|
| Z | (Z, 0, 0) |
| I | (∅, 0, 1) |
| O | (O, 1, 0) |

Aplicando la ley de composición del §3 de `suficiencia_terna.md`,
la transición por arriba queda en forma cerrada. Para el estado
`(R, K, J)`:

| símbolo nuevo (por arriba) | estado nuevo |
|---|---|
| Z | `(Z, K, J)` |
| I | `(R, K + [R = O], J + [R = ∅])` |
| O | `(O, K + 1, J)` |

Lectura de cada fila: Z mata el acarreo saliente (R pasa a Z) y no
cambia el costo; O genera un acarreo (R pasa a O) y suma 1 al costo;
I propaga: si todo lo de abajo era I (`R = ∅`) alarga la corrida
inicial y J crece en 1; si lo de abajo termina en O (`R = O`), esa I
saca 1 y K crece en 1; en los demás casos no cambia nada.

Al final, el estado es la terna de la palabra completa, y de él se
lee todo el comportamiento: `C(0) = K`, `C(1) = K + J`, y el acarreo
de salida `δ` vía R (`∅ → q₀`, `Z → 0`, `O → 1`).

## 2. La otra dirección (por abajo)

Si los dígitos llegan al revés (primero el más significativo), añadir
un símbolo por abajo es 𝔖(letra) ⊗ estado:

| símbolo nuevo (por abajo) | estado nuevo |
|---|---|
| Z | `(R si R ≠ ∅, si no Z, K, 0)` |
| I | `(R, K, J + 1)` |
| O | `(R si R ≠ ∅, si no O, K + 1 + J, 0)` |

La dirección natural para el acarreo es la de arriba (§1): los
dígitos se procesan en el orden en que el acarreo los recorre.

## 3. Ejemplo

`w = O·I·Z·I` (de abajo arriba), recorrido por arriba:

```
(∅,0,0) --O--> (O,1,0) --I--> (O,2,0) --Z--> (Z,2,0) --I--> (Z,2,0)
```

Directo: `(Z, 2, 0)`, `C(0) = C(1) = 2`. Coincide: las dos posiciones
de abajo (O y la I sobre O) sacan 1, y la Z de arriba mata el acarreo,
así que la I final no aporta nada.

## 4. Verificación

`verificar_automata.py`, todo OK:

1. Ternas de una letra: OK.
2. Forma cerrada por arriba = `⊗` con la letra: OK (36 estados × 3 símbolos).
3. Recorrido por arriba reproduce la terna directa: OK (1093 palabras, L ≤ 6).
4. Forma cerrada por abajo = `𝔖(letra) ⊗` estado: OK (36 estados × 3 símbolos).
5. Recorrido por abajo reproduce la terna directa: OK (1093 palabras, L ≤ 6).

## 5. Alcance

Igual que la prueba de suficiencia: esto es un enunciado sobre el
costo definido en `suficiencia_terna.md` (§1), con `A(P)` = nº de O
como decisión interpretativa. La nota original no define `A, B_O,
B_∅` en las 17 capturas leídas, así que la correspondencia con la
monografía sigue sin verificar; el autómata es correcto para el
costo definido aquí.

## 6. Qué queda

- La factorización en componentes y el teorema `C(P) = Σ F(X)` de la
  nota son el siguiente paso, no este.
- El caso `k > b` operandos necesita el autómata extendido, fuera de
  este modelo {Z,I,O}.
