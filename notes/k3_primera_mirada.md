# k = 3 operandos: el prefijo propagante gobierna F

Fecha: 2026-12-02. Verificación: `verificar_k3.py`,
`verificar_k_general.py`.

Notación: `k` es el número de operandos; `m` es la longitud del
prefijo propagante (como en el binario, donde `m` era la corrida
inicial de I).

## 1. El modelo

Tres operandos, base `b = 2` y `b = 3`. Una posición es el triple
`(x, y, z)`; `s = x+y+z`; acarreo saliente `(s+q)//b` con
`q ∈ {0,1,2}` (`k−1 = 2`). Costo = suma de acarreos salientes.

## 2. El escalón y el prefijo

Para una palabra `X`:

- `q*` depende solo del primer símbolo: es el menor `q ≥ 1` con
  `⌊(s₀+q)/b⌋ ≠ ⌊s₀/b⌋`; si no hay, `F` es constante. Para `b = 3`:
  `s₀ = 2` da `q* = 1`, `s₀ = 1` o `4` da `q* = 2`, `s₀ ≡ 0
  (mod 3)` da constante. Para `b = 2`: `s₀` impar da `q* = 1`,
  `s₀` par da `q* = 2`.
- Un salto vivo se apaga en cuanto una posición no salta: los saltos
  forman un prefijo de `X`, de longitud `m`. La posición `i`
  (`i ≥ 1`) salta si `sᵢ + cᵢ(0) ≡ b−1 (mod b)`, con `cᵢ(0)` el
  acarreo entrante en la rama `q = 0`.
- `F_X(q) = F_X(0) + m·[q ≥ q*]`.

Verificado: `b = 2`, 37449 palabras L ≤ 5; `b = 3`, 551881 palabras
L ≤ 4. Cero fallas.

Es el análogo exacto del binario: `m` hace el papel de la corrida
inicial de I, y `J = m` pasa a ser el prefijo propagante.

## 3. Barreras y factorización

- `b = 2`: no hay barreras (ningún triple tiene salida 0 para todo
  `q`; el `(0,0,0)` saca 1 con `q = 2`). La palabra entera es una
  sola componente.
- `b = 3`: la barrera es `(0,0,0)` (única con `s = 0`).
  Factorización `C(q₀,w) = F_{X₀}(q₀) + Σ_{i≥1} F_{Xᵢ}(0)`: OK,
  61320 casos, L ≤ 3.

## 4. Resumen y monoide

El resumen es `(δ, C(0), C(1), C(2))`, con `δ: {0,1,2} → {0,1,2}`
monótona. Composición: `δ_w(q) = δ_v(δ_u(q))`,
`C_w(q) = C_u(q) + C_v(δ_u(q))`. OK en 22737 particiones (`b = 2`,
L ≤ 4) y 80974 (`b = 3`, L ≤ 3).

Pero `δ_X` salta solo cuando todo `X` está en el prefijo
(`m = L`): si el salto muere antes, el acarreo de salida ya no
depende de `q`. Verificado (`verificar_k_general.py`, prueba 3).
Con eso el resumen se reduce a `(δ(0), C(0), q*, m)` más el
indicador `[m = L]`: si `m < L`, `δ` es constante `δ(0)`; si
`m = L`, `δ(q) = δ(0) + [q ≥ q*]`; y siempre
`C(q) = C(0) + m·[q ≥ q*]`. Es el análogo directo de `(R,K,J)`:
`R` ↔ `(δ(0), [m = L])`, `K` ↔ `C(0)`, `J` ↔ `m`, con `q*` como
dato nuevo (el punto del salto).

## 5. El umbral exacto (demostrado)

Con `q ∈ {0,…,k−1}` hay `k−1` transiciones, y el primer símbolo
salta una vez por cada múltiplo de `b` en `(s₀, s₀+k−1]`. Hay a lo
sumo uno para todo `s₀` si y solo si `k−1 ≤ b`, es decir,
`k ≤ b+1`. Y con `s₀ ≡ b−1 (mod b)` hay dos en cuanto `k = b+2`:
el primer múltiplo está a distancia 1 (`q = 1`) y el siguiente a
distancia `b+1`. Por ejemplo, `k = 4`, `b = 2`, `s₀ = 1`:
`f(q) = (0,1,1,2)`, saltos en `q = 1` y `q = 3`. La fuerza bruta
confirma: el lema vale para `k ≤ b+1` y se rompe en `k = b+2`
(`verificar_k_general.py`, prueba 1: `k = 4`, `b = 3` cumple en
538084 palabras L ≤ 3; `k = 5`, `b = 3` se rompe con `s = 2`,
`f(q) = (0,1,1,1,2)`).

## 6. La vía para k ≥ b+2: contracción

La diferencia de acarreo entre ramas se contrae: si dos acarreos
entrantes difieren en `d`, los salientes difieren a lo sumo en
`⌈d/b⌉`. La diferencia máxima entre `q = 0` y `q = k−1` empieza en
`k−1` y baja como `D → ⌈D/b⌉` en cada posición. Llega a 1 después
de `r = ⌈log_b(k−1)⌉` posiciones, y desde ahí el acarreo entrante
tiene solo dos valores, así que vuelve el régimen de un escalón.
Eso da la forma:

```
F_X = (costo de los primeros r símbolos, escalonado con varios saltos)
    + (cola con un solo escalón y prefijo propagante)
```

Para `k = 3` da `r ≤ 1` siempre, y `r ≤ 1` equivale exactamente a
`k ≤ b+1`. Para `k = 2` da `r = 0`, que es el caso de dos operandos.

Verificado (`verificar_k_general.py`, prueba 2) para `k = 4`,
`b = 2` (`r = 2`): la diferencia de acarreo en la posición 2 es
`≤ 1` y la cola `B(q) = C(q,X) − C(q,X[:2])` es un solo escalón,
en 89905 palabras (L ≤ 4 exhaustivo más muestra aleatoria de
L = 5, 6). Cero fallas.

## 7. Qué queda

- ~~El caso `k ≥ b+2` ya tiene forma (§6); falta la expresión cerrada
  de la cabeza (los primeros `r` símbolos) y del `q†` de la cola.~~
  **Cerrado en `cabeza_cola.md` (2026-12-02):** la fórmula unificada
  `F_X(q) = Σ_i ⌊(Sᵢ+q)/b^{i+1}⌋` da la cabeza como los primeros `r`
  términos, y `q† = ((−S_{r−1}) mod b^r)` (con el caso borde
  `q† = b^r = k−1`); la cola es `G(a) + m_cola·[q ≥ q†]` con el
  prefijo propagante dentro de la cola. Verificado en `k = 4, b = 2`
  (69905 palabras) y `k = 5, b = 3` (59293 + muestra aleatoria).
- Para `k = 3`, `b = 2` no hay factorización en componentes (sin
  barreras, el "componente" es la palabra entera); la estructura
  que gobierna es el prefijo del §2.
