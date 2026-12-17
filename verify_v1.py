#!/usr/bin/env python3
"""Exact-integer verification of the published Sidon v1 arrays.

Run: python verify_v1.py research-data.zip
Python standard library only. No network, no file writes, no floating point.
The optional --witness-only mode verifies the c upper bound alone.
The NTT is modulo a proven prime larger than the Cauchy-Schwarz bound on
every convolution coefficient, so its residues are the exact integers.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from zipfile import ZipFile

MOD = 1429799528435062500000000000000000001  # 2^20 * 3^28 * 5^24 + 1
GENERATOR = 14
PINS = {
    'base.txt': 'b6a12fb4bda9dc1bf01ac5ea15e7682ee3b6965d810c2e3620f3b8c85ceb2e34',
    'witness.txt': '1a95b6b204ae61634c749944ced10ccb40c1238b0737e5a3df26c1811727b815',
}
N = 524288
S = 91795866939857498164
PEAKS = {'base.txt': (470256, 12075591168421646314612272329391620),
         'witness.txt': (402606, 12075591165117175014653223584509726)}
BOUND_NUM = 791385942597119181760313660834429403136
BOUND_DEN = 526655074202501425277981056443328960681


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_prime():
    # Lucas primality criterion: the completely factored modulus minus one
    # has factors 2, 3 and 5. Generator 14 has full multiplicative order.
    require(MOD - 1 == 2**20 * 3**28 * 5**24, 'modulus factorization')
    require(pow(GENERATOR, MOD - 1, MOD) == 1, 'Fermat condition')
    for q in (2, 3, 5):
        require(gcd(pow(GENERATOR, (MOD-1)//q, MOD)-1, MOD) == 1,
                'Lucas primality/order condition')


def transform(values, inverse=False):
    size = len(values)
    require(size > 0 and size & (size - 1) == 0 and (MOD-1) % size == 0,
            'unsupported transform size')
    j = 0
    for i in range(1, size):
        bit = size >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            values[i], values[j] = values[j], values[i]
    length = 2
    root = pow(GENERATOR, MOD-2, MOD) if inverse else GENERATOR
    while length <= size:
        omega = pow(root, (MOD-1)//length, MOD)
        half = length >> 1
        for start in range(0, size, length):
            w = 1
            for i in range(start, start + half):
                a = values[i]
                b = values[i+half] * w % MOD
                v = a + b
                values[i] = v - MOD if v >= MOD else v
                v = a - b
                values[i+half] = v + MOD if v < 0 else v
                w = w * omega % MOD
        length <<= 1
    if inverse:
        inv = pow(size, MOD-2, MOD)
        for i, value in enumerate(values):
            values[i] = value * inv % MOD
    return values


def convolve(left, right):
    require(left and right and min(left) >= 0 and min(right) >= 0, 'nonnegative input')
    a2 = sum(x*x for x in left)
    b2 = sum(x*x for x in right)
    # Each coefficient has square <= a2*b2 by Cauchy-Schwarz.
    require(isqrt(a2*b2) < MOD, 'modulus insufficient for exact reconstruction')
    count = len(left) + len(right) - 1
    size = 1 << (count-1).bit_length()
    x = list(left) + [0]*(size-len(left))
    transform(x)
    if left is right:
        for i, value in enumerate(x):
            x[i] = value * value % MOD
    else:
        y = list(right) + [0]*(size-len(right))
        transform(y)
        for i, value in enumerate(y):
            x[i] = x[i] * value % MOD
    transform(x, True)
    require(not any(x[count:]), 'nonzero zero-padding rows')
    x = x[:count]
    require(sum(x) == sum(left)*sum(right), 'convolution mass')
    return x


def read_input(package, filename):
    raw = package.read(filename).replace(b'\r\n', b'\n')
    digest = sha256(raw).hexdigest()
    require(digest == PINS[filename], filename + ': SHA-256 mismatch')
    lines = raw.splitlines()
    require(len(lines) == N+1 and lines[0].startswith(b'# '), filename + ': format')
    vector = [int(line) for line in lines[1:]]
    require(min(vector) >= 0 and sum(vector) == S, filename + ': mass/nonnegativity')
    return vector


def direct_dot(vector, k):
    n = len(vector)
    return sum(vector[i] * vector[k-i]
               for i in range(max(0, k-n+1), min(n, k+1)))


def rounded_up(numerator, denominator, places):
    scale = 10**places
    q = (numerator*scale + denominator-1)//denominator
    return f'{q//scale}.{q%scale:0{places}d}'


def verify_vector(name, vector):
    rows = convolve(vector, vector)
    maximum = max(rows)
    index = rows.index(maximum)
    ties = rows.count(maximum)
    require((index, maximum) == PEAKS[name] and ties == 1, name + ': peak')
    require(direct_dot(vector, index) == maximum, name + ': peak dot product')
    q = Fraction(2*N*maximum, S*S)
    print(f'{name}: SHA-256 {PINS[name]}')
    print(f'  length={len(vector)} mass={sum(vector)} peak_index={index} ties={ties}')
    print(f'  peak={maximum}')
    print(f'  exact_Q={q.numerator}/{q.denominator}')
    print(f'  upward_18={rounded_up(q.numerator, q.denominator, 18)}')
    return q


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data_zip', type=Path)
    parser.add_argument('--witness-only', action='store_true')
    options = parser.parse_args()
    validate_prime()
    require(convolve([0, 3, 1, 0], [0, 3, 1, 0]) == [0, 0, 9, 6, 1, 0, 0], 'toy')
    with ZipFile(options.data_zip) as archive:
        if not options.witness_only:
            verify_vector('base.txt', read_input(archive, 'base.txt'))
        q = verify_vector('witness.txt', read_input(archive, 'witness.txt'))
    require(q == Fraction(BOUND_NUM, BOUND_DEN), 'published rational')
    require(q < Fraction(1502664611739461674, 10**18), 'published strict bound')
    print('PASS: every coefficient reconstructed exactly; no floating point used.')
    print('Scope: upper-bound arrays only; two-window cut proofs require separate checks.')


if __name__ == '__main__':
    main()
