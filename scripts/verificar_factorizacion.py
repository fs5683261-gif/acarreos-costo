#!/usr/bin/env python3
"""Verificación por fuerza bruta de la factorización C(P) = Σ F(X)
para los acarreos binarios.

Modelo (igual que suficiencia_terna.md): palabras sobre {Z,I,O},
w0 menos significativo. Barrera = posición Z (símbolo μ A=(0,0)).
Componentes = segmentos maximales sin Z, de abajo arriba.
F_X(q) = costo de la componente X con acarreo entrante q.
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

def components(w):
    comps, cur = [], []
    for s in w:
        if s == 'Z':
            comps.append(tuple(cur))
            cur = []
        else:
            cur.append(s)
    comps.append(tuple(cur))
    return comps

def m_of(X):
    # nº de I por debajo de la primera O; L si no hay O
    for i, s in enumerate(X):
        if s == 'O':
            return i
    return len(X)

def F(X, q):
    L = len(X)
    m = m_of(X)
    return (L - m) + m * q

def words_upto(n):
    for L in range(0, n + 1):
        for w in product(SYMS, repeat=L):
            yield w

def main():
    # 1. Forma cerrada de F == costo directo en componentes (palabras sobre {I,O}).
    bad = 0
    n = 0
    for L in range(0, 7):
        for X in product(('I', 'O'), repeat=L):
            n += 1
            for q in (0, 1):
                if F(X, q) != cost(q, X):
                    bad += 1
                    print('FALLA F', X, q, F(X, q), cost(q, X))
    print(f'1. F(X,q) = (L-m) + m*q: {"OK" if bad == 0 else f"{bad} fallas"} ({n} componentes, L<=6)')

    # 2. Factorización: C(q0,w) = F(X0,q0) + Σ_{i>=1} F(Xi,0).
    bad = 0
    n = 0
    for w in words_upto(7):
        comps = components(w)
        for q0 in (0, 1):
            n += 1
            total = F(comps[0], q0) + sum(F(X, 0) for X in comps[1:])
            if total != cost(q0, w):
                bad += 1
                print('FALLA factorización', w, q0, total, cost(q0, w))
    print(f'2. C(q0,w) = Σ F(Xi): {"OK" if bad == 0 else f"{bad} fallas"} ({n} casos, L<=7)')

    # 3. Corolarios: K = Σ(Li-mi), J = m0; R desde componentes.
    bad = 0
    for w in words_upto(7):
        comps = components(w)
        K = cost(0, w)
        J = cost(1, w) - cost(0, w)
        K2 = sum(len(X) - m_of(X) for X in comps)
        J2 = m_of(comps[0])
        if 'O' in comps[-1]:
            R2 = 'O'
        elif 'Z' in w:
            R2 = 'Z'
        else:
            R2 = '∅'
        if (K, J, R_of(w)) != (K2, J2, R2):
            bad += 1
            print('FALLA corolario', w, (K, J, R_of(w)), (K2, J2, R2))
    print(f'3. K, J, R desde componentes: {"OK" if bad == 0 else f"{bad} fallas"}')

    # 4. Regla de fusión de componentes al concatenar. (Casi definicional:
    # se sigue de que una componente es un segmento entre Z; chequeo de
    # cordura, no evidencia independiente. La que tiene contenido es la 2.)
    bad = 0
    n = 0
    for w in words_upto(7):
        for k in range(len(w) + 1):
            u, v = w[:k], w[k:]
            cu, cv = components(u), components(v)
            merged = cu[:-1] + [cu[-1] + cv[0]] + cv[1:]
            n += 1
            if merged != components(w):
                bad += 1
                print('FALLA fusión', w, u, v, merged, components(w))
    print(f'4. Fusión de componentes: {"OK" if bad == 0 else f"{bad} fallas"} ({n} particiones)')

    # 5. Puente con el monoide: C(q0, u·v) = C(q0,u) + C(δ_u(q0), v),
    # con δ_u(q0) = 1 si R(u)=O, 0 si R(u)=Z, q0 si R(u)=∅.
    def delta_u(R, q0):
        return {'O': 1, 'Z': 0, '∅': q0}[R]
    bad = 0
    n = 0
    for w in words_upto(6):
        for k in range(len(w) + 1):
            u, v = w[:k], w[k:]
            Ru = R_of(u)
            for q0 in (0, 1):
                n += 1
                if cost(q0, w) != cost(q0, u) + cost(delta_u(Ru, q0), v):
                    bad += 1
                    print('FALLA puente', w, u, v, q0)
    print(f'5. Puente C(q0,uv) = C(q0,u) + C(δ_u(q0),v): {"OK" if bad == 0 else f"{bad} fallas"} ({n} particiones)')

if __name__ == '__main__':
    main()
