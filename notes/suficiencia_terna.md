# Suficiencia y minimalidad de la terna (R, K, J) — acarreos binarios

Fecha: 2026-12-02. Verificación por fuerza bruta:
`verificar_suficiencia.py` (todas las palabras sobre {Z,I,O} con L ≤ 6,
7108 particiones; asociatividad sobre las 36 ternas de L ≤ 5).

## 1. Modelo

Palabra `w = w₀…w_{L−1}` sobre {Z, I, O}, `w₀` = posición menos significativa.
Cada símbolo es una función del acarreo entrante `q ∈ {0,1}`:

- Z (Kill): `f_Z(q) = 0`
- I (Propaga): `f_I(q) = q`
- O (Genera): `f_O(q) = 1`

Acarreo de salida: `δ(q₀, w) = f_{w_{L−1}} ∘ … ∘ f_{w₀}(q₀)`.

**Costo** `C(q₀, w)` = número de posiciones con acarreo de salida 1,
con acarreo entrante `q₀`. Estas son definiciones **de esta prueba**,
no citas de la nota: la nota afirma la fórmula
`C = A + B_O + q₀B_∅`, pero en las 17 capturas no define `A, B_O,
B_∅` en ningún lado. Descomposición (verificada):

```
C(q₀, w) = A(w) + B_O(w) + q₀·B_∅(w)
```

- `A(w)` = nº de posiciones O. (Definimos así.)
- `B_O(w)` = nº de posiciones I cuyo no-I más cercano por debajo es O.
- `B_∅(w)` = longitud de la corrida inicial de I desde abajo.
- `B_Z(w)` = nº de posiciones I cuyo no-I más cercano por debajo es Z:
  no interviene en el costo (esas posiciones sacan 0), igual que la
  nota dice "(y B_Z, que no interviene)".

Se define `K(w) = C(0, w) = A + B_O`, `J(w) = C(1, w) − C(0, w) = B_∅`,
y `R(w)` = símbolo no-I más alto (último absorbente), o `∅` si `w = I^L`.
Entonces `δ(q₀, w) = q₀` si `R = ∅`, `0` si `R = Z`, `1` si `R = O`
(la regla del no-I más alto, verificada el 30-11-2026 en 363 palabras).

Advertencia (comparación con la nota, 2026-12-02, 17 capturas leídas):
la nota usa `A` también para el símbolo `A = (0,0)` del alfabeto μ
(la "barrera"). Bajo esa lectura, `A(P)` sería el conteo de posiciones
(0,0), o sea de kills (Z), y la fórmula contaría kills como costo —
lo contrario de lo que aquí se define. Las capturas no resuelven cuál
lectura es la de la monografía original. Por tanto `A(P)` = nº de O
es una decisión interpretativa de esta prueba, que hay que confirmar
contra el material original. Lo que SÍ está verificado es todo lo
demás como enunciados sobre el costo aquí definido: ley de
composición, suficiencia y minimalidad no dependen de esa lectura.

## 2. Lema (afinidad)

`C(q₀, w) = K(w) + q₀·J(w)`.

*Prueba.* El acarreo que entra en cada posición es afín en `q₀`
(0, `q₀` o 1, por inducción desde abajo: `f_Z`, `f_I`, `f_O` preservan
la afinidad), y el costo es la suma sobre posiciones. `K = C(0, w)`,
`J = C(1, w) − C(0, w)`. ∎

## 3. Lema (ley de composición)

Para `w = u·v` (u abajo, v arriba), con `𝔖 = (R, K, J)`:

```
R(w) = R(v)  si R(v) ≠ ∅, si no R(u)
K(w) = K(u) + K(v) + J(v)·[R(u) = O]
J(w) = J(u) + J(v)·[R(u) = ∅]
```

*Prueba.* El costo se parte: `C(q₀, u·v) = C(q₀, u) + C(δ(q₀, u), v)`,
porque las posiciones de `v` ven como acarreo entrante el acarreo de
salida de `u`. Expandiendo con el lema 2 y con
`δ(q₀, u) = q₀ / 0 / 1` según `R(u) = ∅ / Z / O`:

- `R(u) = ∅`: `C = K(u)+K(v) + q₀(J(u)+J(v))`
- `R(u) = Z`: `C = K(u)+K(v) + q₀J(u)`
- `R(u) = O`: `C = K(u)+K(v)+J(v) + q₀J(u)`

Comparando coeficientes sale la ley. Para `R`: el no-I más alto de `w`
está en `v` si `v` tiene alguno; si no, está en `u`. ∎

Escribiendo `⊗` para esta operación, `𝔖(u·v) = 𝔖(u) ⊗ 𝔖(v)`,
con identidad `(∅, 0, 0)` (la palabra vacía) y `⊗` asociativa.
Verificado por fuerza bruta: ley en 7108 particiones, asociatividad
en 46656 ternas, identidad en las 36 ternas de L ≤ 5. Cero fallas.

## 4. Teorema (suficiencia)

La terna `𝔖(P) = (R(P), K(P), J(P))` es una representación suficiente:
por inducción con el lema 3, la terna de cualquier palabra se calcula
a partir de las ternas de sus letras, y la terna determina todo
experimento de acarreo: `C(0, P) = K`, `C(1, P) = K + J` y
`δ(·, P)` vía `R`. Dos palabras con la misma terna son indistinguibles
por cualquier experimento de acarreo. Verificado: ninguna colisión
de terna con distinto comportamiento en L ≤ 6. ∎

Dicho en una línea: `𝔖` es un homomorfismo de monoides de las palabras
`{Z,I,O}*` al monoide de ternas con `⊗`. Ojo: el monoide de ternas es
infinito — `K` y `J` no están acotados, crecen con la longitud de la
palabra. Lo finito es el tamaño del resumen: tres componentes fijas.
Por eso conviene decir "monoide de ternas" o "resumen de tamaño
finito", no "monoide de resúmenes finitos".

## 5. Teorema (minimalidad fuerte)

La terna equivale exactamente al comportamiento observable completo:
`𝔖(P) ≡ (δ(0, P), δ(1, P), C(0, P), C(1, P))`.

*Prueba.* `K = C(0, P)`, `J = C(1, P) − C(0, P)`, y `R` equivale al par
`(δ(0, P), δ(1, P))`: `∅ ↔ (0,1)`, `Z ↔ (0,0)`, `O ↔ (1,1)`, y el
caso `(1,0)` es imposible porque `δ(·, P)` es monótona en `q₀`
(cada `f_Z, f_I, f_O` lo es). En el otro sentido, la terna determina
`δ(0), δ(1), C(0) = K, C(1) = K + J`. ∎

Corolario (cociente exacto, estilo Myhill–Nerode): definamos
`u ~ v` si tienen el mismo comportamiento (mismo `δ` y mismo `C`).
Por el §3, `~` es una congruencia: si `u ~ u'` y `v ~ v'`, entonces
`u·v ~ u'·v'`, porque `𝔖(u·v)` depende solo de `𝔖(u)` y `𝔖(v)`.
Y `𝔖(u) = 𝔖(v) ⟺ u ~ v`. Así que `𝔖` es el cociente exacto por
indistinguibilidad: ningún resumen más grueso distingue lo que la
terna distingue, y ninguno más fino hace falta. ∎

Los testigos anteriores quedan como corolarios (cada componente es
independiente de las otras dos):

- **R necesaria:** `(O,Z)` y `(Z,O)` tienen la misma `(K,J) = (1,0)`
  pero `R = Z` con `δ = 0` la primera y `R = O` con `δ = 1` la segunda.
- **K necesaria:** `(O,)` y `(O,O)` tienen el mismo `(R,J) = (O,0)`
  pero `K = 1` y `K = 2`.
- **J necesaria:** `(I,)` y `(I,I)` tienen el mismo `(R,K) = (∅,0)`
  pero `J = 1` y `J = 2`.

Corrección a una primera versión de este enunciado: la terna NO
equivale a `(δ(0,·), C(0,·), C(1,·))` — falta `δ(1,·)`.
Contraejemplos: `(I,)` y `(I,Z)` dan ambas `(δ(0), C(0), C(1)) =
(0,0,1)` pero tienen ternas distintas `(∅,0,1)` y `(Z,0,1)` (y
`δ(1)` distinto: 1 y 0). Igual la palabra vacía y `(Z,)`, ambas
`(0,0,0)`. El comportamiento completo son los cuatro números.

## 6. Matiz corregido: R no sobra, está recodificado

La versión anterior de este matiz era circular: decía que `R` era
redundante porque `(K_bit, J_bit) = (δ(0,w), [R = ∅])` lo determinaba,
pero `[R = ∅]` ya usa `R`. La versión limpia:

`R` equivale exactamente al par `(δ(0, w), δ(1, w))`:
`∅ ↔ (0,1)`, `Z ↔ (0,0)`, `O ↔ (1,1)`, `(1,0)` imposible.
Es la misma información recodificada — el comportamiento en los
extremos — no redundancia.

Y el par `(K, J)` NO determina `R`: la palabra vacía `(∅,0,0)` y
`(Z,)` `(Z,0,0)` comparten `(K,J) = (0,0)`; `(I,)` `(∅,0,1)` y
`(I,Z)` `(Z,0,1)` comparten `(K,J) = (0,1)`. Lo que `R` aporta es
justo `δ(1,·)`, que `(K, J)` no ve.

## 7. Qué queda

- La actualización incremental (CRA): con el lema 3, añadir un símbolo
  por arriba es `𝔖 ⊗ 𝔖(letra)` — O(1) por símbolo, sin reescanear
  la palabra. **Hecho el 2026-12-02**: autómata explícito en
  `automata_incremental.md`, verificado en `verificar_automata.py`
  (1093 palabras, L ≤ 6, cero fallas). Transición por arriba:
  `+Z → (Z,K,J)`; `+I → (R, K+[R=O], J+[R=∅])`; `+O → (O,K+1,J)`.
- La factorización en componentes y el teorema `C(P) = Σ F(X)` de la
  nota son el siguiente paso, no este.
- El caso `k > b` operandos (acarreo hasta `k−1`, dos posiciones)
  necesita el autómata extendido, fuera de este modelo {Z,I,O}.
