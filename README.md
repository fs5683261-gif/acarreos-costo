# Acarreos y su costo: formalización y verificación

Notas de trabajo sobre el **costo de los acarreos** en la suma de números en base `b`, modelada como un autómata de acarreo y estudiada con el monoide de transformaciones `{Z, I, O}`. Incluye demostraciones y scripts de verificación por fuerza bruta.

**Estado:** trabajo en curso (diciembre de 2026). No ha pasado revisión por pares.

---

## Léelo primero

1. **Es una formalización propia, no la prueba de ninguna monografía.** Las definiciones de `A(P)`, `B_O(P)` y `B_∅(P)` no provienen de una fuente que se haya podido consultar: son reconstrucciones. En particular, tomar `A(P)` como el número de símbolos `O` es una decisión interpretativa. Si la fuente original define esos objetos de otra forma, los teoremas valen en el modelo de este repositorio, no necesariamente en el original.
2. **"Verificado por fuerza bruta" no significa "demostrado".** La tabla de abajo distingue ambas cosas. Las verificaciones numéricas solo cubren palabras cortas.
3. **Advertencia sobre el caso `b = 3` con dos operandos.** En la suma de dos números el acarreo es siempre 0 o 1 (en cualquier base, `(b−1)+(b−1)+1 < 2b`). La primera versión de las notas de `b = 3` permitía un acarreo entrante `q = 2`, que no ocurre en una suma real de dos operandos; esa versión está corregida en `b3_primera_mirada.md` y el script `verificar_b3.py` no se incluye por estar superado. Con `q ∈ {0,1}` todo símbolo se reduce a una de tres clases (matar, propagar, generar), es decir, exactamente `{Z, I, O}`. El caso con contenido propio es `k ≥ 3` operandos, donde el acarreo llega a `k−1`.

---

## El modelo

- Se suman `k` operandos en base `b`. Cada posición es una tupla de dígitos con suma `s`; el acarreo saliente es `(s + q) // b`, con `q` el acarreo entrante, `q ∈ {0, …, k−1}`.
- **Costo** `C(q₀, w)`: suma de los acarreos salientes sobre las posiciones de la palabra `w`, partiendo de un acarreo entrante `q₀`.
- **Binario, dos operandos:** cada posición actúa como `Z` (mata el acarreo, `(0,0)`), `I` (lo propaga) u `O` (lo genera, `(1,1)`).
- **Barrera:** posición cuya salida no depende de `q`. **Componente:** segmento maximal sin barreras.

---

## Resultados y estado

| # | Resultado | Estado | Verificación |
|---|-----------|--------|--------------|
| 1 | Compresión del costo: `C(q₀,P) = K(P) + q₀·J(P)`; terna `(R,K,J)` y su ley de composición `⊗` | Demostrado en el modelo | `verificar_suficiencia.py`: ley en 7108 particiones; asociatividad en 3 176 523 casos |
| 2 | Autómata incremental (CRA): un `⊗` por símbolo nuevo, O(1), sin reescanear; transiciones cerradas por arriba y por abajo | Demostrado y verificado | `verificar_automata.py`: 1093 palabras, `L ≤ 6` |
| 3 | Forma cerrada `F_X(q) = (L−m) + m·q` (binario, dos operandos) | Demostrado (elemental) | `verificar_factorizacion.py`: 127 componentes, `L ≤ 6` |
| 4 | Factorización `C(q₀,w) = F_{X₀}(q₀) + Σᵢ≥₁ F_{Xᵢ}(0)` | Demostrado (elemental) | 6560 casos, `L ≤ 7` |
| 5 | Fusión de componentes al concatenar | Demostrado; la verificación numérica es casi tautológica | 24604 particiones |
| 6 | `b = 3`, dos operandos: colapsa a `{Z, I, O}` (`s ≤ 1` mata, `s = 2` propaga, `s ≥ 3` genera); la barrera real es `{(0,0),(0,1),(1,0)}` | Corregido (la primera versión usaba `q = 2`, inalcanzable; `verificar_b3.py` superado y no incluido) | Demostrado por inspección (tabla de `s`) |
| 7 | `k = 3`: `F_X(q) = F_X(0) + m·[q ≥ q*]`; `q*` depende solo del primer símbolo; los saltos forman un prefijo de longitud `m` | Esquema de prueba por inducción y verificado | `verificar_k3.py`: `b=2`, 37449 palabras (`L ≤ 5`); `b=3`, 551881 (`L ≤ 4`) |
| 8 | `k = 3`, `b = 3`: factorización en componentes con barrera `(0,0,0)` | Verificado | 61320 casos, `L ≤ 3` |
| 9 | `k = 3`: composición del resumen `(δ, C(0), C(1), C(2))` | Verificado | `b=2`: 22737 (`L ≤ 4`); `b=3`: 80974 (`L ≤ 3`) |
| 10 | El lema del escalón vale si y solo si `k ≤ b+1` | Demostrado por conteo: el primer símbolo salta una vez por cada múltiplo de `b` en `(s₀, s₀+k−1]`. Contraejemplo en `k=4`, `b=2` | No necesaria |
| 11 | `δ_X` salta solo si todo `X` está en el prefijo | Verificado | `verificar_k_general.py`, prueba 3: `b=2`, 37449 palabras; `b=3`, 20440 |
| 12 | `k ≥ b+2`: la diferencia de acarreo entre ramas se contrae, `D → ⌈D/b⌉`, y llega a 1 tras `r = ⌈log_b(k−1)⌉` posiciones | Demostrado y verificado (el paso es elemental: la diferencia de `⌊(s+q)/b⌋` entre dos acarreos que difieren en `d` es a lo sumo `⌈d/b⌉`) | `verificar_k_general.py`, prueba 2: `k=4`, `b=2`, 89905 palabras (`L ≤ 4` exhaustivo más muestra aleatoria de `L = 5, 6`) |
| 13 | Forma cerrada de cabeza y cola: `F_X(q) = Σᵢ ⌊(Sᵢ+q)/b^{i+1}⌋` con `Sᵢ = Σ_{j≤i} sⱼ b^j`; cabeza = primeros `r` términos; cola = `G(a) + m_cola·[q ≥ q†]`, `q† = b^r − (S_{r−1} mod b^r)` (valores en `{1,…,b^r}`; en rango si `q† ≤ k−1`) | Demostrado (inducción sobre el acarreo saliente) y verificado | `verificar_cabeza_cola.py`: `k=4, b=2`, 69905 palabras; `k=4, b=3`, 538084; `k=5, b=3`, 59293 + 20000 aleatorias. Control independiente por suma de dígitos: `C(q₀,w) = (Σ sᵢ + q₀ − s_b(resultado)) / (b−1)` |
| 14 | `k = 2` en cualquier base: `K = Σᵢ ⌊Sᵢ/b^{i+1}⌋`, `J = #{i : Sᵢ ≡ −1 (mod b^{i+1})}` | Demostrado (de la fórmula unificada) y verificado | `verificar_cabeza_cola.py`: `b=2`, 5461 palabras; `b=3`, 7381. Para `k=2, b=2` la identidad de suma de dígitos es `S₂(a+b) = S₂(a) + S₂(b) − C(a,b)` |

---

## Problemas abiertos

- La ley de composición `⊗` compacta para `k` general: ¿hay un resumen finito análogo a `(R,K,J)`, por ejemplo `(δ(0), C(0), q*, m)` más el indicador `[m = L]` de `k = 3`, que se componga en forma cerrada y capture todo el comportamiento observable?
- Comparar las definiciones de `A`, `B_O`, `B_∅` con las de la fuente original, si se consigue.

---

## Contenido

```
README.md
LICENSE
notas/      # notas en Markdown, una por bloque de resultados
scripts/    # verificar_suficiencia.py, verificar_automata.py, verificar_factorizacion.py, verificar_k3.py, verificar_k_general.py, verificar_cabeza_cola.py
logs/       # salida de las corridas de verificación
```

Para reproducir una verificación, desde la raíz del repositorio:

```
python3 scripts/verificar_factorizacion.py
```

Requisitos: Python 3, solo biblioteca estándar.

---

## Cómo se hizo

El trabajo es de Serafin Soria Camacho. Varias derivaciones y revisiones se discutieron con un asistente de IA (Claude, de Anthropic), que señaló errores y propuso rutas de verificación; las definiciones, las decisiones de modelado y los scripts son del autor.

## Licencia

- **Código** (`scripts/`): MIT, ver `LICENSE`.
- **Notas y texto**: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Cómo citar

Soria Camacho, S. (2026). *Acarreos y su costo: formalización y verificación.* Repositorio de notas de trabajo.
