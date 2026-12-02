#!/usr/bin/env python3
"""Verificación por fuerza bruta de la suficiencia de la terna (R, K, J)
para los acarreos binarios (dos operandos).

Modelo (hilo de acarreos, 29-30 nov 2026):
- Palabra w = w0 ... w_{L-1} sobre {Z, I, O}, w0 = posición menos significativa.
  Z = Kill:    f_Z(q) = 0
  I = Propaga: f_I(q) = q
  O = Genera:  f_O(q) = 1
- Costo C(q0, w) = número de posiciones con acarreo de salida 1,
  con acarreo entrante q0.  Descomposición:
  C(q0, w) = A(w) + B_O(w) + q0 * B_∅(w), donde
    A(w)    = nº de posiciones O,
    B_O(w)  = nº de posiciones I cuyo no-I más cercano por debajo es O,
    B_∅(w)  = longitud de la corrida inicial de I desde abajo.
  K(w) = C(0, w) = A + B_O,  J(w) = C(1, w) - C(0, w) = B_∅.
- R(w) = símbolo no-I más alto (el último absorbente), o ∅ si w = I^L.
  delta(q0, w) = q0 si R=∅, 0 si R=Z, 1 si R=O.
- Terna S(w) = (R(w), K(w), J(w)).

Ley de composición conjeturada (w = u·v, u abajo, v arriba):
  R = R(v) si R(v) != ∅, si no R(u)
  K = K(u) + K(v) + J(v) * [R(u) == O]
  J = J(u) + J(v) * [R(u) == ∅]
Identidad: (∅, 0, 0) = terna de la palabra vacía.
"""
from itertools import product

SYMS = ('Z', 'I', 'O')

def f(s, q):
    return {'Z': 0, 'I': q, 'O': 1}[s]

def carry_out(q0, w):
    q = q0
    for s in w:
        q = f(s, q)
    return q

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
    K = cost(0, w)
    J = cost(1, w) - cost(0, w)
    return (R_of(w), K, J)

def compose(t1, t2):
    R1, K1, J1 = t1
    R2, K2, J2 = t2
    R = R2 if R2 != '∅' else R1
    K = K1 + K2 + (J2 if R1 == 'O' else 0)
    J = J1 + (J2 if R1 == '∅' else 0)
    return (R, K, J)

def words_upto(n):
    for L in range(0, n + 1):
        for w in product(SYMS, repeat=L):
            yield w

def main():
    # 1. Descomposición A + B_O + q0*B_∅ reproduce el costo simulado.
    def AB(w):
        A = sum(1 for s in w if s == 'O')
        BO = 0
        Bv = 0
        for i, s in enumerate(w):
            if s != 'I':
                continue
            below = [t for t in w[:i] if t != 'I']
            if not below:
                Bv += 1
            elif below[-1] == 'O':
                BO += 1
        return A, BO, Bv
    bad = 0
    for w in words_upto(6):
        A, BO, Bv = AB(w)
        for q0 in (0, 1):
            if cost(q0, w) != A + BO + q0 * Bv:
                bad += 1
                print('FALLA descomposición', w, q0)
    print(f'1. Descomposición A+B_O+q0*B_∅: {"OK" if bad == 0 else f"{bad} fallas"} '
          f'({sum(3**L for L in range(7))} palabras, L<=6)')

    # 2. Ley de composición: S(u·v) = S(u) ⊗ S(v) para toda partición.
    bad = 0
    ncheck = 0
    for w in words_upto(6):
        for k in range(len(w) + 1):
            u, v = w[:k], w[k:]
            ncheck += 1
            if triple(w) != compose(triple(u), triple(v)):
                bad += 1
                print('FALLA composición', w, u, v, triple(w), compose(triple(u), triple(v)))
    print(f'2. Ley de composición: {"OK" if bad == 0 else f"{bad} fallas"} ({ncheck} particiones)')

    # 3. Identidad (∅,0,0) y asociatividad sobre las ternas que ocurren.
    occ = {triple(w) for w in words_upto(5)}
    ident = ('∅', 0, 0)
    bad = 0
    for t in occ:
        if compose(ident, t) != t or compose(t, ident) != t:
            bad += 1
    print(f'3a. Identidad: {"OK" if bad == 0 else f"{bad} fallas"} ({len(occ)} ternas distintas, L<=5)')
    occ = sorted(occ)
    bad = 0
    ncheck = 0
    for t1 in occ:
        for t2 in occ:
            for t3 in occ:
                ncheck += 1
                if compose(compose(t1, t2), t3) != compose(t1, compose(t2, t3)):
                    bad += 1
    print(f'3b. Asociatividad de ⊗: {"OK" if bad == 0 else f"{bad} fallas"} ({ncheck} ternas)')

    # 3c. Asociatividad en todo el espacio {∅,Z,O}×[0,6]² (no solo ternas realizables).
    vals = [0, 1, 2, 3, 4, 5, 6]
    box = [(R, K, J) for R in ('∅', 'Z', 'O') for K in vals for J in vals]
    bad = 0
    ncheck = 0
    for t1 in box:
        for t2 in box:
            c12 = compose(t1, t2)
            for t3 in box:
                ncheck += 1
                if compose(c12, t3) != compose(t1, compose(t2, t3)):
                    bad += 1
    print(f'3c. Asociatividad en todo el espacio (147³): {"OK" if bad == 0 else f"{bad} fallas"} ({ncheck} ternas)')

    # 4. Suficiencia: la terna determina C(0), C(1) y delta.
    bad = 0
    seen = {}
    for w in words_upto(6):
        t = triple(w)
        obs = (cost(0, w), cost(1, w), carry_out(0, w), carry_out(1, w))
        if t in seen and seen[t] != obs:
            bad += 1
            print('FALLA suficiencia', w, t)
        seen[t] = obs
    print(f'4. Suficiencia (misma terna -> mismo comportamiento): {"OK" if bad == 0 else f"{bad} fallas"}')

    # 5. Minimalidad: testigos explícitos de que cada componente es necesaria.
    w_R1, w_R2 = ('O', 'Z'), ('Z', 'O')   # misma (K,J), distinto R y distinto delta
    w_K1, w_K2 = ('O',), ('O', 'O')       # mismo (R,J), distinto K
    w_J1, w_J2 = ('I',), ('I', 'I')       # mismo (R,K), distinto J
    print('5. Minimalidad:')
    print(f'   R necesaria: {w_R1} -> {triple(w_R1)}, delta={carry_out(0, w_R1)}; '
          f'{w_R2} -> {triple(w_R2)}, delta={carry_out(0, w_R2)}')
    print(f'   K necesaria: {w_K1} -> {triple(w_K1)}; {w_K2} -> {triple(w_K2)}')
    print(f'   J necesaria: {w_J1} -> {triple(w_J1)}; {w_J2} -> {triple(w_J2)}')

    # 6. Matiz corregido (§6 del documento): R ≡ (delta(0), delta(1)),
    # recodificación, no redundancia; y (K,J) NO determina R.
    ok = True
    m = {}
    for w in words_upto(6):
        pair = (carry_out(0, w), carry_out(1, w))
        if pair in m and m[pair] != R_of(w):
            ok = False
        m[pair] = R_of(w)
    expect = {(0, 1): '∅', (0, 0): 'Z', (1, 1): 'O'}
    ok = ok and m == expect
    # (K,J) no determina R: palabra vacía vs (Z,), (I,) vs (I,Z).
    kj = {}
    collision = False
    for w in words_upto(6):
        t = triple(w)
        if (t[1], t[2]) in kj and kj[(t[1], t[2])] != t[0]:
            collision = True
        kj[(t[1], t[2])] = t[0]
    print(f'6. R ≡ (δ(0),δ(1)) con (1,0) imposible: {ok}; (K,J) no determina R: {collision}')

if __name__ == '__main__':
    main()
