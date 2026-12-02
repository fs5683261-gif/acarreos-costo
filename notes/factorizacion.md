# Factorización del costo: C(P) = Σ F(X) — acarreos binarios

Fecha: 2026-12-02. Verificación por fuerza bruta:
`verificar_factorizacion.py` (palabras L ≤ 7, componentes L ≤ 6).

Esto es el teorema principal que la nota plantea como objetivo
(`C(P) = Σ F(X)` sobre componentes), probado en el modelo de
`suficiencia_terna.md`. Es un teorema elemental, y eso está bien:
su valor es la forma `C(q₀, w) = K + q₀J`, que muestra que el costo
es afín en `q₀` con pendiente `J` igual a la corrida inicial de I.

## 1. Barreras y componentes

- **Barrera:** una posición Z (el símbolo μ `A = (0,0)` de la nota:
  los dos operandos 0 matan el acarreo, que sale 0 pase lo que pase).
- **Componentes** de `w`: los segmentos maximales sin Z, de abajo
  arriba: `w = X₀ Z X₁ Z … Z Xₖ`, cada `Xᵢ` sobre {I,O},
  posiblemente vacía. Las Z no aportan costo (sacan 0) y reinician
  el acarreo entrante de lo que sigue a 0.
- `F_X(q)` = costo de la componente `X` con acarreo entrante `q`.

Nota de alcance: "barrera" y "componente" se usan aquí como las
enuncia la nota (`A = (0,0)` como barrera; `C(P) = Σ F(X)` como
teorema objetivo). La nota no define "componente" en las capturas.
Este teorema es sobre el modelo definido aquí, con el costo de
`suficiencia_terna.md` §1 (misma salvedad: `A(P)` = nº de O es una
decisión interpretativa).

## 2. Lema (forma cerrada de F)

Para `X` sobre {I,O}, con `L = |X|` y `m` = nº de I por debajo de
la primera O (`m = L` si no hay O):

```
F_X(q) = (L − m) + m·q
```

*Prueba.* Las `m` I de abajo propagan `q` (aportan `m·q`); la
primera O y todo lo de arriba sacan 1 (aportan `L − m`). Si no hay
O, todo propaga: `F = L·q`. ∎

## 3. Teorema (factorización)

```
C(q₀, w) = F_{X₀}(q₀) + Σ_{i≥1} F_{Xᵢ}(0)
```

*Prueba.* El costo es aditivo por posiciones. Cada Z saca 0 y deja
el acarreo entrante de la componente siguiente en 0; la componente
`X₀` recibe `q₀` y las demás reciben 0. ∎

Corolario: `C(q₀, w) = K + q₀J` con `K = Σᵢ(Lᵢ − mᵢ)`, `J = m₀`.
En particular `J` es la corrida inicial de I de `w` (el `B_∅` de
antes), y `K = A + B_O`: en cada componente,
`Lᵢ − mᵢ = #O en Xᵢ + #I-después-de-O en Xᵢ`.

## 4. La terna desde las componentes

- `R = O` si la componente de arriba contiene una O; si no, `Z` si
  hay alguna Z en `w`; si no, `∅`.
- `K`, `J` como en el §3.

Es otra cara de la misma estructura: la factorización y la ley `⊗`
son compatibles — al concatenar, las componentes de la frontera se
fusionan en una sola (§5), y de ahí se recupera la terna completa.

## 5. Fusión al concatenar

Si `w = u·v`:

```
comps(w) = comps(u)[:-1] + [comps(u)[-1] + comps(v)[0]] + comps(v)[1:]
```

La fórmula vale siempre porque en la frontera `u|v` no hay ningún
símbolo entre ambas: el último segmento sin Z de `u` y el primero
de `v` quedan contiguos, así que se concatenan. Por ejemplo, con
`u = ZI` y `v = IZ`, las dos componentes de frontera valen I y se
fusionan en II: `comps(ZIIZ) = [(), II, ()]`.

## 6. Verificación

`verificar_factorizacion.py`, todo OK:

1. `F` cerrada = costo directo: OK (127 componentes sobre {I,O}, L ≤ 6).
2. Factorización `C(q₀,w) = Σ F(Xᵢ)`: OK (6560 casos, L ≤ 7).
   Esta es la que tiene contenido: contrasta la suma factorizada
   contra el autómata directo.
3. `K`, `J`, `R` desde componentes: OK.
4. Fusión de componentes: OK (24604 particiones). Esta es casi
   tautológica: se sigue de la definición de componente como
   segmento entre Z, así que es un chequeo de cordura, no evidencia
   independiente.
5. Puente `C(q₀,uv) = C(q₀,u) + C(δ_u(q₀),v)`: OK (14216 casos:
   7108 particiones × q₀ ∈ {0,1}, L ≤ 6).

## 7. Puente con el monoide

La identidad que une la factorización con la ley `⊗`:

```
C(q₀, uv) = C(q₀, u) + C(δ_u(q₀), v)
```

donde `δ_u(q₀)` es el acarreo que sale de `u` con entrada `q₀`:
vale 1 si `R(u) = O`, 0 si `R(u) = Z`, y `q₀` si `R(u) = ∅`.
(Es la misma descomposición que prueba la ley de composición en
`suficiencia_terna.md` §3: el costo se parte en lo que cuesta `u`
más lo que cuesta `v` con el acarreo que `u` le entrega.)

De ahí sale la ley `⊗` para `(R, K, J)` directamente. Escribiendo
`C(q, u) = K(u) + qJ(u)` y `C(q, v) = K(v) + qJ(v)`:

- si `R(u) = ∅`, `δ = q₀`: `K(uv) = K(u) + K(v)`,
  `J(uv) = J(u) + J(v)`;
- si `R(u) = O`, `δ = 1`: `K(uv) = K(u) + K(v) + J(v)`,
  `J(uv) = J(u)`;
- si `R(u) = Z`, `δ = 0`: `K(uv) = K(u) + K(v)`,
  `J(uv) = J(u)`.

Y `R(uv) = R(v)` si `R(v) ≠ ∅`, si no `R(u)`, porque el acarreo de
salida de `uv` es `δ_v(δ_u(q₀))`: si `R(v) ≠ ∅` es constante, y si
`R(v) = ∅` es `δ_u(q₀)`.

Con esto, factorización y monoide quedan demostrados como
compatibles, no solo verificados por separado.

## 8. Qué queda

- El paso que la nota pedía ("conectar Σ con el monoide M = {Z,I,O}
  para expresión cerrada de C(q,W) en términos de corridas maximales")
  queda cubierto en lo esencial: las componentes se leen de la forma
  normal (las barreras son las corridas de Z) y `F` es cerrada en
  `L` y `m`.
- Falta el caso `k > b` operandos (autómata extendido). El caso de otra
  base con dos operandos colapsa a {Z,I,O} (`b3_primera_mirada.md`,
  corregida 2026-12-02); el contenido del escalón vive en `k = 3`
  operandos (`k3_primera_mirada.md`), donde el prefijo propagante
  gobierna `F`, y el lema se rompe en `k = b+2`.
- La correspondencia con la monografía original sigue pendiente
  (definiciones de `A, B_O, B_∅` no están en las capturas).
