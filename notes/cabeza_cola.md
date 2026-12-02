# Cabeza y cola: la forma cerrada de F para k operandos

Fecha: 2026-12-02. Verificación: `verificar_cabeza_cola.py`.
Cierra el pendiente del §7 de `k3_primera_mirada.md`.

Notación: `k` operandos, base `b`, `q ∈ {0,…,k−1}`. Una palabra
`X` tiene en la posición `i` la suma de dígitos `sᵢ` (suma de los
`k` dígitos de esa columna). `Sᵢ = Σ_{j≤i} sⱼ b^j` es el valor
parcial de la palabra hasta la posición `i`.

## 1. La fórmula unificada

El acarreo saliente de la posición `i` es el cociente del valor
parcial por `b^{i+1}`:

```
c_{i+1}(q) = ⌊(Sᵢ + q) / b^{i+1}⌋
```

*Demostración (inducción).* Para `i = 0` es directo
(`S₀ = s₀`). Para el paso: `Sᵢ + q = sᵢb^i + S_{i−1} + q =
(sᵢ + cᵢ(q))·b^i + e`, con `e = (S_{i−1}+q) mod b^i`,
`0 ≤ e < b^i`. Escribiendo `sᵢ + cᵢ(q) = b·c_{i+1}(q) + dᵢ`
con `0 ≤ dᵢ < b`, queda `(Sᵢ+q)/b^{i+1} = c_{i+1}(q) + dᵢ/b +
e/b^{i+1}`, y `0 ≤ dᵢ/b + e/b^{i+1} < (b−1)/b + 1/b = 1`, así que
el piso es `c_{i+1}(q)`. ∎

Como el costo es la suma de los acarreos salientes:

```
F_X(q) = Σ_{i=0}^{L−1} ⌊(Sᵢ + q) / b^{i+1}⌋
```

Vale para todo `k` y todo `b`, sin umbral. La cabeza y la cola
son la lectura estructural de esta suma.

## 2. La cabeza: los primeros r símbolos

Con `r = ⌈log_b(k−1)⌉`, la cabeza es simplemente la suma hasta
`i = r−1`:

```
A(q) = Σ_{i<r} ⌊(Sᵢ + q) / b^{i+1}⌋
```

Es una función escalonada con varios saltos: cada término salta
una vez por cada múltiplo de `b^{i+1}` en `(Sᵢ, Sᵢ+k−1]`. No
hay más misterio en la cabeza que esta suma: los `r` términos
son los únicos que pueden saltar más de una vez, porque en
`i ≥ r` el acarreo entrante ya solo toma dos valores.

## 3. El q† de la cola

El acarreo que entra a la cola es `c_r(q) = ⌊(S_{r−1}+q)/b^r⌋`.
El intervalo `(S_{r−1}, S_{r−1}+k−1]` tiene longitud `k−1 ≤ b^r`,
así que contiene a lo sumo un múltiplo de `b^r`: `c_r` salta a
lo sumo una vez. El salto está en

```
q† = b^r − (S_{r−1} mod b^r)   ∈ {1, …, b^r}
```

y cae dentro del dominio `q ∈ {1, …, k−1}` si y solo si
`q† ≤ k−1`; si no, no hay salto (la cola es constante). La forma
antigua `((−S_{r−1}) mod b^r)` da 0 cuando
`S_{r−1} ≡ 0 (mod b^r)`, y entonces `[q ≥ q†]` valdría 1
siempre; el caso correcto es el salto en `q = b^r`, que sí está
en el dominio cuando `k−1 = b^r` (por ejemplo `k = 4`, `b = 3`,
`r = 1`). El valor base es `a = ⌊S_{r−1}/b^r⌋ = c_r(0)`.

Chequeo contra `k = 3` (`r = 1`, `S₀ = s₀`): `q† =
b − (s₀ mod b)` recupera la regla de `q*` del §2 de
`k3_primera_mirada.md` (`b = 3`: `s₀ = 2 → 1`, `s₀ = 1, 4 → 2`,
`s₀ ≡ 0 → q† = 3`, fuera de rango para `k = 3`, sin salto;
`b = 2`: `s₀` impar `→ 1`, par `→ 2`, y `b^r = 2 = k−1`,
así que `q† = 2` sí está en rango).

## 4. La cola: un solo escalón con prefijo propagante

Con `Tᵢ = Σ_{j=r}^{i} sⱼ b^{j−r}` (el valor parcial de la cola),
el costo de la cola con acarreo entrante `c` es
`G(c) = Σ_{i≥r} ⌊(Tᵢ + c)/b^{i+1−r}⌋`. Como `c_r(q)` solo toma
`a` o `a+1`:

```
B(q) = G(a) + m_cola·[q ≥ q†]
```

donde `m_cola = G(a+1) − G(a)` es la longitud del prefijo
propagante **dentro de la cola**: la posición `i ≥ r` salta si
`sᵢ + cᵢ(a) ≡ b−1 (mod b)`, con `cᵢ(a)` el acarreo entrante en
la rama `a`; en cuanto una posición no salta, las siguientes
tampoco (la misma regla del prefijo de `k = 3`, aplicada a la
cola con acarreo entrante `a` en vez de `0`).

La forma completa:

```
F_X(q) = Σ_{i<r} ⌊(Sᵢ + q) / b^{i+1}⌋  +  G(a)  +  m_cola·[q ≥ q†]
```

## 5. Corolario: k = 2, en cualquier base

Para dos operandos, `F` es afín en `q ∈ {0,1}` y la fórmula
unificada da `K` y `J` desde los valores parciales:

```
K = Σ_i ⌊Sᵢ / b^{i+1}⌋,      J = #{i : Sᵢ ≡ −1 (mod b^{i+1})}
```

Para `b = 2` es la terna `(K, J)` del binario escrita sin
recorrer la palabra símbolo a símbolo: `J` cuenta las
posiciones donde el valor parcial es `−1` módulo la potencia
correspondiente.

## 6. Control independiente: suma de dígitos

Sumando por posición, el costo cumple una identidad que no pasa
por la recursión de acarreos. Con `dᵢ` el dígito de salida de la
posición `i` y `c_L` el acarreo final, `sᵢ + cᵢ = dᵢ + b·c_{i+1}`;
sumando sobre `i`, `Σ sᵢ + q₀ − s_b(resultado) = (b−1)·C`, donde
`s_b` es la suma de dígitos del resultado incluyendo el acarreo
final:

```
C(q₀, w) = (Σᵢ sᵢ + q₀ − s_b(resultado)) / (b−1)
```

Para `k = 2`, `b = 2` es la identidad
`S₂(a+b) = S₂(a) + S₂(b) − C(a,b)`. Sirve como control de los
§§1–5: calcula el costo desde las sumas de dígitos, sin simular
la propagación de acarreos. Verificado en
`verificar_cabeza_cola.py` en todos los casos de la tabla del §7.

## 7. Verificación

`verificar_cabeza_cola.py`: fórmula unificada, descomposición
cabeza+cola, `m_cola = G(a+1) − G(a)`, y la identidad de suma de
dígitos del §6, en todos los casos abajo, cero fallas.

| k | b | r | palabras | alcance |
|---|---|---|----------|---------|
| 2 | 2 | 0 | 5461 | L ≤ 6 |
| 2 | 3 | 0 | 7381 | L ≤ 4 |
| 3 | 2 | 1 | 37449 | L ≤ 5 |
| 3 | 3 | 1 | 20440 | L ≤ 3 |
| 4 | 2 | 2 | 69905 | L ≤ 4 |
| 4 | 3 | 1 | 538084 | L ≤ 3 |
| 5 | 3 | 2 | 59293 | L ≤ 2 |
| 5 | 3 | 2 | 20000 | muestra aleatoria L = 3, 4 |

Corolario `k = 2`: OK en `b = 2` (5461 palabras) y `b = 3`
(7381 palabras).

Nota de método: la primera versión del script llevaba las
etiquetas de los casos cruzadas (corrió `k = 2, 3` en vez de
`k = 4, 5`) y el corolario usaba base 2 en lugar de `b`; ambas
cosas se corrigieron y la tabla es la corrida corregida.
