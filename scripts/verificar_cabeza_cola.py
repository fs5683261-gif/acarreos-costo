#!/usr/bin/env python3
"""Cabeza y cola: forma cerrada del costo para k operandos.

Fórmula unificada: F_X(q) = Σ_i ⌊(S_i + q)/b^{i+1}⌋, S_i = Σ_{j≤i} s_j b^j.
Cabeza (i<r): A(q) = Σ_{i<r} ⌊(S_i+q)/b^{i+1}⌋.
Cola (i≥r): B(q) = G(a) + m_cola·[q ≥ q†], con q† = b^r − (S_{r-1} mod b^r)
∈ {1,…,b^r} (en rango si q† ≤ k−1) y m_cola el prefijo propagante
dentro de la cola.
r = ⌈log_b(k-1)⌉. Corolario k=2: K = Σ ⌊S_i/b^{i+1}⌋,
J = #{i : S_i ≡ -1 (mod b^{i+1})}. Control independiente (suma de
dígitos): C(q) = (Σ s_i + q − s_b(resultado)) / (b−1), sin recursión
de acarreos; para k=2, b=2 es S₂(a+b) = S₂(a)+S₂(b)−C(a,b).
"""
import random
from itertools import product

def S_vals(X, b):
    S = []
    acc = 0
    for i, p in enumerate(X):
        acc += sum(p) * (b ** i)
        S.append(acc)
    return S

def cost_direct(w, b, k):
    qs = list(range(k))
    ts = [0] * k
    for p in w:
        s = sum(p)
        for i in range(k):
            qs[i] = (s + qs[i]) // b
            ts[i] += qs[i]
    return tuple(ts)

def cost_formula(X, b, k):
    S = S_vals(X, b)
    return tuple(sum((S[i] + q) // (b ** (i + 1)) for i in range(len(X)))
                 for q in range(k))

def r_of(b, k):
    r = 0
    while b ** r < k - 1:
        r += 1
    return r

def tail_stats(X, b, k, r, S):
    """(A, a, q_dagger, m_cola, G_a, G_a1) para r >= 1."""
    L = len(X)
    s = [sum(p) for p in X]
    A = tuple(sum((S[i] + q) // (b ** (i + 1)) for i in range(min(r, L)))
              for q in range(k))
    a = S[r - 1] // (b ** r) if r <= L else 0
    # q† = b^r − (S_{r-1} mod b^r) ∈ {1,…,b^r}; en rango si q† ≤ k−1.
    if r <= L:
        q_dagger = b ** r - (S[r - 1] % (b ** r))
        if q_dagger > k - 1:
            q_dagger = None
    else:
        q_dagger = None
    def tail_cost(c0):
        c = c0
        tot = 0
        for i in range(r, L):
            c = (s[i] + c) // b
            tot += c
        return tot
    G_a = tail_cost(a)
    m_cola = 0
    live = True
    c = a
    for i in range(r, L):
        if live and (s[i] + c) % b == b - 1:
            m_cola += 1
        else:
            live = False
        c = (s[i] + c) // b
    return A, a, q_dagger, m_cola, G_a, tail_cost(a + 1)

def cost_digitsum(X, b, k):
    """Costo por la identidad de suma de dígitos, sin recursión de
    acarreos: C(q) = (Σ s_i + q − s_b(resultado)) / (b−1), con s_b la
    suma de dígitos del resultado incluyendo el acarreo final.
    (De s_i + c_i = d_i + b·c_{i+1}, sumando: Σ s_i + q − s_b = (b−1)·C.)"""
    s_sum = sum(sum(p) for p in X)
    out = []
    for q in range(k):
        c = q
        ds = 0
        for p in X:
            tot = sum(p) + c
            ds += tot % b
            c = tot // b
        ds += c  # acarreo final
        num = s_sum + q - ds
        assert num % (b - 1) == 0, (X, b, q, num)
        out.append(num // (b - 1))
    return tuple(out)

def check_word(X, b, k, r, counters):
    counters['n'] += 1
    F = cost_direct(X, b, k)
    if cost_formula(X, b, k) != F:
        counters['bad_f'] += 1
        if counters['bad_f'] <= 3:
            print('FALLA fórmula', k, b, X, F, cost_formula(X, b, k))
    if cost_digitsum(X, b, k) != F:
        counters['bad_d'] += 1
        if counters['bad_d'] <= 3:
            print('FALLA suma de dígitos', k, b, X, F, cost_digitsum(X, b, k))
    if r >= 1 and len(X) >= r:
        S = S_vals(X, b)
        A, a, q_dagger, m_cola, G_a, G_a1 = tail_stats(X, b, k, r, S)
        if G_a1 - G_a != m_cola:
            counters['bad_m'] += 1
            if counters['bad_m'] <= 3:
                print('FALLA m_cola', k, b, X, (G_a, G_a1, m_cola))
        pred = tuple(A[q] + G_a + (m_cola if (q_dagger is not None and q >= q_dagger) else 0)
                     for q in range(k))
        if pred != F:
            counters['bad_h'] += 1
            if counters['bad_h'] <= 3:
                print('FALLA cabeza+cola', k, b, X, F, pred, (q_dagger, m_cola))

def main():
    # casos (k, b, Lmax exhaustivo)
    cases = [(2, 2, 6), (2, 3, 4), (3, 2, 5), (3, 3, 3),
             (4, 2, 4), (4, 3, 3), (5, 3, 2)]
    for k, b, lmax in cases:
        POS = list(product(range(b), repeat=k))
        r = r_of(b, k)
        counters = {'n': 0, 'bad_f': 0, 'bad_h': 0, 'bad_m': 0, 'bad_d': 0}
        for L in range(0, lmax + 1):
            for X in product(POS, repeat=L):
                check_word(X, b, k, r, counters)
        print(f'k={k},b={b}: fórmula unificada {"OK" if counters["bad_f"] == 0 else str(counters["bad_f"]) + " fallas"}; '
              f'cabeza+cola {"OK" if counters["bad_h"] == 0 else str(counters["bad_h"]) + " fallas"}; '
              f'm_cola=G(a+1)-G(a) {"OK" if counters["bad_m"] == 0 else str(counters["bad_m"]) + " fallas"}; '
              f'suma de dígitos {"OK" if counters["bad_d"] == 0 else str(counters["bad_d"]) + " fallas"} '
              f'({counters["n"]} palabras, L<={lmax}, r={r})')
    # (5,3): muestra aleatoria L=3,4
    k, b, r = 5, 3, r_of(3, 5)
    POS = list(product(range(b), repeat=k))
    random.seed(7)
    counters = {'n': 0, 'bad_f': 0, 'bad_h': 0, 'bad_m': 0, 'bad_d': 0}
    for _ in range(20000):
        L = random.choice([3, 4])
        X = tuple(random.choice(POS) for _ in range(L))
        check_word(X, b, k, r, counters)
    print(f'k={k},b={b}: muestra aleatoria L=3,4: fórmula {"OK" if counters["bad_f"] == 0 else "FALLA"}; '
          f'cabeza+cola {"OK" if counters["bad_h"] == 0 else "FALLA"}; '
          f'm_cola {"OK" if counters["bad_m"] == 0 else "FALLA"}; '
          f'suma de dígitos {"OK" if counters["bad_d"] == 0 else "FALLA"} ({counters["n"]} palabras, r={r})')
    # Corolario k=2: K, J desde S_i (base b, no 2).
    for b in (2, 3):
        k = 2
        POS = list(product(range(b), repeat=k))
        lmax = 6 if b == 2 else 4
        bad = 0
        n = 0
        for L in range(0, lmax + 1):
            for X in product(POS, repeat=L):
                n += 1
                S = S_vals(X, b)
                K = sum(S[i] // (b ** (i + 1)) for i in range(len(X)))
                J = sum(1 for i in range(len(X)) if S[i] % (b ** (i + 1)) == b ** (i + 1) - 1)
                F = cost_direct(X, b, 2)
                if (K, F[1] - F[0]) != (F[0], J):
                    bad += 1
                    if bad <= 3:
                        print('FALLA corolario k=2', b, X, F, (K, J))
        print(f'k=2,b={b}: K=Σ⌊S_i/b^(i+1)⌋, J=#{{S_i≡-1 mod b^(i+1)}}: {"OK" if bad == 0 else str(bad) + " fallas"} ({n} palabras)')

if __name__ == '__main__':
    main()
