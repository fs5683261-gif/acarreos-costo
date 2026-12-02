#!/usr/bin/env python3
"""Fuerza bruta para k=3 operandos (acarreo en {0,1,2}) y corrección
del caso b=3 con dos operandos.

Posición = triple (x,y,z); s = x+y+z; acarreo saliente = (s+q)//b.
Costo = suma de acarreos salientes. q en {0,1,2} (k-1 = 2).
"""
from itertools import product

def cost3(w, b):
    q0, q1, q2 = 0, 1, 2
    t0 = t1 = t2 = 0
    for p in w:
        s = p[0] + p[1] + p[2]
        q0 = (s + q0) // b; t0 += q0
        q1 = (s + q1) // b; t1 += q1
        q2 = (s + q2) // b; t2 += q2
    return (t0, t1, t2)

def delta3(w, b):
    q0, q1, q2 = 0, 1, 2
    for p in w:
        s = p[0] + p[1] + p[2]
        q0 = (s + q0) // b
        q1 = (s + q1) // b
        q2 = (s + q2) // b
    return (q0, q1, q2)

def step_rule(X, b):
    """(q*, m) con F_X(q) = F_X(0) + m*[q>=q*], o (None, 0) si constante.
    q* del primer símbolo; prefijo por s_i + c_i(0) == b-1 (mod b).
    m = longitud del prefijo propagante (k queda para el nº de
    operandos)."""
    if not X:
        return None, 0
    s0 = sum(X[0])
    q_star = None
    for q in (1, 2):
        if (s0 + q) // b != s0 // b:
            q_star = q
            break
    if q_star is None:
        return None, 0
    m = 1
    live = True
    c = s0 // b  # acarreo entrante a la posición 1 en la rama q=0
    for p in X[1:]:
        s = sum(p)
        if live and (s + c) % b == b - 1:
            m += 1
        else:
            live = False
        c = (s + c) // b
    return q_star, m

def words_upto(positions, n):
    for L in range(0, n + 1):
        for w in product(positions, repeat=L):
            yield w

def main():
    # 0. Corrección: b=3, dos operandos, q en {0,1}: clases por s.
    print('0. b=3, dos operandos, q en {0,1}:')
    for s in range(0, 5):
        f = tuple((s + q) // 3 for q in (0, 1))
        cls = 'Z (mata)' if f == (0, 0) else ('I (propaga)' if f == (0, 1) else 'O (genera)')
        print(f'   s={s}: f(q)={f} -> {cls}')
    bar = [p for p in [(x, y) for x in range(3) for y in range(3)]
           if all((p[0] + p[1] + q) // 3 == 0 for q in (0, 1))]
    print(f'   barrera (salida 0 para todo q en {{0,1}}): {bar}')

    for b, lmax_step, lmax_comp in ((2, 5, 4), (3, 4, 3)):
        POS = [(x, y, z) for x in range(b) for y in range(b) for z in range(b)]
        # 1. Escalón + prefijo.
        bad = 0
        n = 0
        for X in words_upto(POS, lmax_step):
            fs = cost3(X, b)
            q_star, m = step_rule(X, b)
            n += 1
            if q_star is None:
                ok = fs[0] == fs[1] == fs[2]
            else:
                ok = all(fs[q] == fs[0] + (m if q >= q_star else 0) for q in (0, 1, 2))
            if not ok:
                bad += 1
                print('FALLA escalón', b, X, fs, (q_star, m))
        print(f'1. b={b}: F_X escalón con (q*,m) de la regla: {"OK" if bad == 0 else f"{bad} fallas"} ({n} palabras, L<={lmax_step})')
        # 2. Barreras y factorización.
        barriers = [p for p in POS if all((sum(p) + q) // b == 0 for q in (0, 1, 2))]
        print(f'2. b={b}: barreras (salida 0 para todo q): {barriers}')
        if barriers:
            def components(w):
                comps, cur = [], []
                for p in w:
                    if p in barriers:
                        comps.append(tuple(cur)); cur = []
                    else:
                        cur.append(p)
                comps.append(tuple(cur))
                return comps
            bad = 0
            n = 0
            for w in words_upto(POS, 3):
                comps = components(w)
                for q0 in (0, 1, 2):
                    n += 1
                    total = cost3(comps[0], b)[q0] + sum(cost3(X, b)[0] for X in comps[1:])
                    if total != cost3(w, b)[q0]:
                        bad += 1
                        print('FALLA factorización', b, w, q0)
            print(f'   factorización: {"OK" if bad == 0 else f"{bad} fallas"} ({n} casos, L<=3)')
        # 3. Resumen (δ, C(0),C(1),C(2)) cerrado bajo composición.
        def summary(w):
            return (delta3(w, b), cost3(w, b))
        bad = 0
        n = 0
        for w in words_upto(POS, lmax_comp):
            for k in range(len(w) + 1):
                u, v = w[:k], w[k:]
                du, Cu = summary(u)
                dv, Cv = summary(v)
                pred_d = tuple(dv[du[q]] for q in range(3))
                pred_C = tuple(Cu[q] + Cv[du[q]] for q in range(3))
                n += 1
                if (pred_d, pred_C) != summary(w):
                    bad += 1
                    print('FALLA composición', b, w, u, v)
        print(f'3. b={b}: resumen cerrado bajo composición: {"OK" if bad == 0 else f"{bad} fallas"} ({n} particiones, L<={lmax_comp})')

    # 4. Umbral: k=4, b=2, un solo símbolo s=1 salta dos veces.
    p = (1, 0, 0, 0)
    f4 = tuple((sum(p) + q) // 2 for q in (0, 1, 2, 3))
    print(f'4. k=4, b=2, símbolo s=1 {p}: f(q)={f4} (saltos en q=1 y q=3: el lema se rompe en k=b+2)')

if __name__ == '__main__':
    main()
