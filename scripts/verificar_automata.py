#!/usr/bin/env python3
"""Verificación por fuerza bruta del autómata incremental (CRA) para la
terna (R, K, J) de los acarreos binarios.

Modelo: mismo que verificar_suficiencia.py — palabra w = w0...w_{L-1}
sobre {Z,I,O}, w0 = posición menos significativa; Z mata (f=0),
I propaga (f=q), O genera (f=1); C(q0,w) = nº de posiciones con
acarreo de salida 1; K = C(0,w), J = C(1,w)-C(0,w), R = no-I más alto
o ∅ si w = I^L. Ley de composición (lema 3 de suficiencia_terna.md):
  S(u·v) = S(u) ⊗ S(v),
  R = R(v) si R(v) != ∅, si no R(u)
  K = K(u) + K(v) + J(v)·[R(u) = O]
  J = J(u) + J(v)·[R(u) = ∅]

Autómata (este archivo): estado = terna, inicial (∅,0,0). Añadir un
símbolo por arriba (el dígito más significativo nuevo) es un solo ⊗
con la terna de esa letra:
  S(Z) = (Z,0,0),  S(I) = (∅,0,1),  S(O) = (O,1,0)
de donde, para el estado (R,K,J):
  +Z: (Z, K, J)
  +I: (R, K + [R=O], J + [R=∅])
  +O: (O, K+1, J)
También se verifica la variante por abajo (añadir el dígito menos
significativo nuevo, S(letra) ⊗ estado):
  Z+: (R si R!=∅ si no Z, K, 0)
  I+: (R, K, J+1)
  O+: (R si R!=∅ si no O, K+1+J, 0)
"""
from itertools import product

SYMS = ('Z', 'I', 'O')

def f(s, q):
    return {'Z': 0, 'I': q, 'O': 1}[s]

def cost(q0, w):
    q = q0
    total = 0
    for s in w:
        q = f(s, q)
        total += q
    return total

def R_of(w):
    for s in reversed(w):
        if s != 'I':
            return s
    return '∅'

def triple(w):
    return (R_of(w), cost(0, w), cost(1, w) - cost(0, w))

SINGLE = {'Z': ('Z', 0, 0), 'I': ('∅', 0, 1), 'O': ('O', 1, 0)}

def compose(t1, t2):
    R1, K1, J1 = t1
    R2, K2, J2 = t2
    R = R2 if R2 != '∅' else R1
    K = K1 + K2 + (J2 if R1 == 'O' else 0)
    J = J1 + (J2 if R1 == '∅' else 0)
    return (R, K, J)

def step_top(state, s):
    """Añadir s por arriba: estado ⊗ S(s), en forma cerrada."""
    R, K, J = state
    if s == 'Z':
        return ('Z', K, J)
    if s == 'I':
        return (R, K + (1 if R == 'O' else 0), J + (1 if R == '∅' else 0))
    return ('O', K + 1, J)  # s == 'O'

def step_bottom(state, s):
    """Añadir s por abajo: S(s) ⊗ estado, en forma cerrada."""
    R, K, J = state
    if s == 'Z':
        return (R if R != '∅' else 'Z', K, 0)
    if s == 'I':
        return (R, K, J + 1)
    return (R if R != '∅' else 'O', K + 1 + J, 0)  # s == 'O'

def words_upto(n):
    for L in range(0, n + 1):
        for w in product(SYMS, repeat=L):
            yield w

def main():
    nwords = sum(3 ** L for L in range(7))
    # 1. Ternas de una letra, por simulación directa.
    bad = sum(1 for s in SYMS if triple((s,)) != SINGLE[s])
    print(f'1. Ternas de una letra S(Z)=(Z,0,0), S(I)=(∅,0,1), S(O)=(O,1,0): '
          f'{"OK" if bad == 0 else f"{bad} fallas"}')
    # 2. Forma cerrada por arriba == ⊗ con la letra, para todo estado
    #    realizable de L<=5 y los tres símbolos.
    occ = sorted({triple(w) for w in words_upto(5)})
    bad = 0
    for t in occ:
        for s in SYMS:
            if step_top(t, s) != compose(t, SINGLE[s]):
                bad += 1
                print('FALLA +arriba', t, s, step_top(t, s), compose(t, SINGLE[s]))
    print(f'2. Transición por arriba (forma cerrada = ⊗): '
          f'{"OK" if bad == 0 else f"{bad} fallas"} ({len(occ)} estados, 3 símbolos)')
    # 3. Recorrido por arriba reproduce la terna de toda palabra L<=6.
    bad = 0
    for w in words_upto(6):
        st = ('∅', 0, 0)
        for s in w:
            st = step_top(st, s)
        if st != triple(w):
            bad += 1
            print('FALLA recorrido arriba', w, st, triple(w))
    print(f'3. Recorrido por arriba = terna directa: '
          f'{"OK" if bad == 0 else f"{bad} fallas"} ({nwords} palabras, L<=6)')
    # 4. Forma cerrada por abajo == S(letra) ⊗ estado.
    bad = 0
    for t in occ:
        for s in SYMS:
            if step_bottom(t, s) != compose(SINGLE[s], t):
                bad += 1
                print('FALLA +abajo', t, s, step_bottom(t, s), compose(SINGLE[s], t))
    print(f'4. Transición por abajo (forma cerrada = ⊗): '
          f'{"OK" if bad == 0 else f"{bad} fallas"} ({len(occ)} estados, 3 símbolos)')
    # 5. Recorrido por abajo reproduce la terna (palabra leída al revés).
    bad = 0
    for w in words_upto(6):
        st = ('∅', 0, 0)
        for s in reversed(w):
            st = step_bottom(st, s)
        if st != triple(w):
            bad += 1
            print('FALLA recorrido abajo', w, st, triple(w))
    print(f'5. Recorrido por abajo = terna directa: '
          f'{"OK" if bad == 0 else f"{bad} fallas"} ({nwords} palabras, L<=6)')
    # 6. Ejemplo trazado a mano: w = O I Z I (de abajo arriba).
    w = ('O', 'I', 'Z', 'I')
    trace = [('∅', 0, 0)]
    for s in w:
        trace.append(step_top(trace[-1], s))
    print(f'6. Ejemplo O·I·Z·I: {" -> ".join(str(t) for t in trace)}; '
          f'directo {triple(w)}; C(0)={cost(0, w)}, C(1)={cost(1, w)}')

if __name__ == '__main__':
    main()
