#!/usr/bin/env python3
"""Pruebas para k operandos generales (k >= 2), base b.

Posición = k-tupla de dígitos en {0,...,b-1}; s = suma;
acarreo saliente = (s+q)//b, q en {0,...,k-1} (el acarreo llega
a k-1). Costo = suma de acarreos salientes.

Pruebas (2026-12-02):
1. k=4, b=3 cumple el lema de un escalón (k=b+1); k=5, b=3 lo
   rompe (s=2 da (0,1,1,1,2)).
2. k=4, b=2: a partir del tercer símbolo F ya es de un solo
   escalón (r = ceil(log_2(3)) = 2): la diferencia de acarreo en
   la posición 2 es <= 1 y la cola B(q) = C(q,X) - C(q,X[:2]) es
   un solo escalón.
3. k=3: δ_X salta solo cuando todo X está en el prefijo (m = L);
   el resumen se reduce a (δ(0), C(0), q*, m) + [m=L].
"""
import random
from itertools import product

def cost_all(w, b, k):
    qs = list(range(k))
    ts = [0] * k
    for p in w:
        s = sum(p)
        for i in range(k):
            qs[i] = (s + qs[i]) // b
            ts[i] += qs[i]
    return tuple(ts)

def delta_all(w, b, k):
    qs = list(range(k))
    for p in w:
        s = sum(p)
        for i in range(k):
            qs[i] = (s + qs[i]) // b
    return tuple(qs)

def step_rule(X, b, k):
    """(q*, m) con F_X(q) = F_X(0) + m*[q>=q*], o (None, 0) si constante.
    q* del primer símbolo; prefijo por s_i + c_i(0) == b-1 (mod b).
    Válida en el régimen de un escalón (k <= b+1). m = longitud del
    prefijo propagante (k queda para el nº de operandos)."""
    if not X:
        return None, 0
    s0 = sum(X[0])
    q_star = None
    for q in range(1, k):
        if (s0 + q) // b != s0 // b:
            q_star = q
            break
    if q_star is None:
        return None, 0
    m = 1
    live = True
    c = s0 // b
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

def is_single_step(fs):
    return list(fs) == sorted(fs) and len(set(fs)) <= 2

def main():
    # --- Prueba 1: k=4,b=3 cumple; k=5,b=3 rompe ---
    b, k = 3, 4
    POS = list(product(range(b), repeat=k))
    bad = 0
    n = 0
    for X in words_upto(POS, 3):
        fs = cost_all(X, b, k)
        q_star, m = step_rule(X, b, k)
        n += 1
        if q_star is None:
            ok = len(set(fs)) == 1
        else:
            ok = all(fs[q] == fs[0] + (m if q >= q_star else 0) for q in range(k))
        if not ok:
            bad += 1
            if bad <= 3:
                print('FALLA escalón k=4,b=3', X, fs, (q_star, m))
    print(f'1a. k=4,b=3 un escalón: {"OK" if bad == 0 else f"{bad} fallas"} ({n} palabras, L<=3)')
    b, k = 3, 5
    p = (2, 0, 0, 0, 0)
    fs = tuple((sum(p) + q) // b for q in range(k))
    print(f'1b. k=5,b=3 símbolo s=2 {p}: f(q)={fs} (dos saltos: rompe el lema)')

    # --- Prueba 2: k=4, b=2, r=2 ---
    b, k, r = 2, 4, 2
    POS = list(product(range(b), repeat=k))
    rng = random.Random(20261202)
    words = list(words_upto(POS, 4))
    for L in (5, 6):
        for _ in range(10000):
            words.append(tuple(rng.choice(POS) for _ in range(L)))
    bad_a = 0
    bad_b = 0
    n = 0
    ex_a = ex_b = None
    for X in words:
        n += 1
        if len(X) >= r:
            d_head = delta_all(X[:r], b, k)
            D = max(d_head) - min(d_head)
            if D > 1:
                bad_a += 1
                if ex_a is None:
                    ex_a = (X, d_head)
        Cfull = cost_all(X, b, k)
        Chead = cost_all(X[:r], b, k)
        B = tuple(Cfull[q] - Chead[q] for q in range(k))
        if not is_single_step(B):
            bad_b += 1
            if ex_b is None:
                ex_b = (X, B)
    print(f'2a. k=4,b=2 contracción D_2<=1: {"OK" if bad_a == 0 else f"{bad_a} fallas"} ({n} palabras)' + (f' ej. {ex_a}' if ex_a else ''))
    print(f'2b. k=4,b=2 cola B(q) un escalón: {"OK" if bad_b == 0 else f"{bad_b} fallas"} ({n} palabras)' + (f' ej. {ex_b}' if ex_b else ''))

    # --- Prueba 3: k=3, δ salta <=> m=L; resumen reducido ---
    for b in (2, 3):
        k = 3
        POS = list(product(range(b), repeat=k))
        lmax = 5 if b == 2 else 3
        bad_a = 0
        bad_b = 0
        n = 0
        ex_a = ex_b = None
        for X in words_upto(POS, lmax):
            n += 1
            d, C = delta_all(X, b, k), cost_all(X, b, k)
            q_star, m = step_rule(X, b, k)
            L = len(X)
            jumps = len(set(d)) > 1
            if jumps != (m == L):
                bad_a += 1
                if ex_a is None:
                    ex_a = (X, d, (q_star, m))
            if L > 0:
                ind = 1 if m == L else 0
                if q_star is None:
                    d_rec = tuple(d[0] for _ in range(k))
                    C_rec = tuple(C[0] for _ in range(k))
                else:
                    d_rec = tuple(d[0] + (ind if q >= q_star else 0) for q in range(k))
                    C_rec = tuple(C[0] + (m if q >= q_star else 0) for q in range(k))
                if (d_rec, C_rec) != (d, C):
                    bad_b += 1
                    if ex_b is None:
                        ex_b = (X, (d, C), (d_rec, C_rec), (q_star, m))
        print(f'3a. k=3,b={b} δ salta <=> m=L: {"OK" if bad_a == 0 else f"{bad_a} fallas"} ({n} palabras, L<={lmax})' + (f' ej. {ex_a}' if ex_a else ''))
        print(f'3b. k=3,b={b} resumen reducido: {"OK" if bad_b == 0 else f"{bad_b} fallas"} ({n} palabras)' + (f' ej. {ex_b}' if ex_b else ''))

if __name__ == '__main__':
    main()
