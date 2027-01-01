"""Exact certificates for Hardin's horizontal-antidiagonal strips."""
from collections import Counter
from itertools import product
from pathlib import Path


def check(ok):
    if not ok:
        raise ArithmeticError("certificate mismatch")


def mul(*factors):
    result = [1]
    for p in factors:
        out = [0] * (len(result) + len(p) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(p):
                out[i+j] += a*b
        result = out
    return result


# Coefficients in ascending order. Each entry gives B, E and N.
R = [
    (mul([1,0,-1], [1,-16,65,-92,48,-8]), [1], 28),
    (mul([1,0,-8], [1,-30,291,-1278,2901,-3519,2152,-516]), [1,-3,2], 40),
    (mul([1,-5,-9,16,9,-11,-2,2], [1,5,-9,-16,9,11,-2,-2],
         [1,-55,1109,-11330,67206,-247404,582440,-881876,846764,
          -499200,172400,-33152,3264,-128]),
     mul([1,-2], [1,-8,20,-16,2]), 95),
]

def pattern(w):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in w)


def transfer(k):
    words = list(product(range(3), repeat=k))
    counts = Counter(map(pattern, words))
    labels = {p: i for i, p in enumerate(counts)}
    targets = [(w, labels[pattern(w)]) for w in words]
    size = len(counts)
    matrix = [Counter() for _ in range(3*size)]
    initial = []
    for p, i in labels.items():
        initial.append((2*size+i, counts[p]))
        for w, j in targets:
            b = sum(x == y for x, y in zip(p[1:], w))
            b += sum(x == y for x, y in zip(p, w))
            for d in range(b, 3):
                matrix[d*size+i][(d-b)*size+j] += 1
    return [list(t.items()) for t in matrix], initial, [1]*size + [0]*(2*size)


def coprime(a, b, p=1009):
    def trim(f):
        while f and f[-1] == 0:
            f.pop()
        return f
    a = trim([x % p for x in a])
    b = trim([x % p for x in b])
    while b:
        while len(a) >= len(b):
            shift = len(a) - len(b)
            c = a[-1] * pow(b[-1], -1, p)
            for j, x in enumerate(b):
                a[j+shift] = (a[j+shift] - c*x) % p
            trim(a)
        a, b = b, a
    return len(a) == 1


def certify(k, entry):
    B, E, N = entry
    D = mul(B, B, B, E)
    Q = mul(D, E)
    M = N + len(E) - 1
    matrix, initial, v = transfer(k)
    powers, values, projected = [], [0], [0]
    for n in range(1, (210 if k == 5 else M)+1):
        powers.append(v)
        total = sum(c*v[i] for i, c in initial)
        check(total % 6 == 0)
        values.append(total//6)
        projected.append(sum((j+1)*a for j, a in enumerate(v)))
        v = [sum(c*v[i] for i, c in t) for t in matrix]
    check(M >= len(Q))
    for j in range(len(v)):
        check(sum(c*powers[M-i-1][j] for i, c in enumerate(Q)) == 0)
    prod = mul(D, values)
    check(all(x == 0 for x in prod[N:len(values)]))
    P = prod[:N]
    S = mul(Q, projected)[:M]
    check(P[-1] and D[-1] % 1009 and coprime(P, D))
    check(S[-1] and Q[-1] % 1009 and coprime(S, Q))
    print(f"h={k}  states={len(v)}  vector order={len(Q)-1}  M={M}"
          f"  scalar order={len(D)-1}  N={N}")
    print("Vector residual zero. Both gcds modulo 1009 are 1.")
    print("P[N-1] =", P[-1], " S[M-1] =", S[-1])
    print("P =", P)
    print("D =", D)
    return values


def main():
    rows = [certify(i, t) for i, t in enumerate(R, 5)]
    table = Path(__file__).with_name("b229698.txt").read_text().splitlines()
    check([tuple(map(int, t.split())) for t in table if t.strip()]
          == list(enumerate(rows[0][1:], 1)))
    print("All 210 terms of A229698 agree.")


if __name__ == "__main__":
    main()
