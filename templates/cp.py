"""Small, dependency-free competitive programming building blocks (Python 3).

Copy only the pieces you need into your solution file.
"""
import heapq
import sys
from bisect import bisect_left


def read_ints():
    """Read all whitespace-separated integers from stdin quickly."""
    return list(map(int, sys.stdin.buffer.read().split()))


class DSU:
    """Disjoint set union with path halving and union by size."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


class Fenwick:
    """Binary indexed tree: point add, prefix sum, range sum (0-indexed API)."""

    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)

    def add(self, i, delta):
        i += 1
        while i <= self.n:
            self.t[i] += delta
            i += i & -i

    def prefix(self, i):
        """Sum of elements [0, i)."""
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & -i
        return s

    def range_sum(self, lo, hi):
        """Sum of elements [lo, hi)."""
        return self.prefix(hi) - self.prefix(lo)


class SegTree:
    """Iterative segment tree for any associative op with identity."""

    def __init__(self, values, op=min, identity=float("inf")):
        self.n = len(values)
        self.op = op
        self.e = identity
        self.t = [identity] * (2 * self.n)
        self.t[self.n:] = values
        for i in range(self.n - 1, 0, -1):
            self.t[i] = op(self.t[2 * i], self.t[2 * i + 1])

    def set(self, i, value):
        i += self.n
        self.t[i] = value
        while i > 1:
            i //= 2
            self.t[i] = self.op(self.t[2 * i], self.t[2 * i + 1])

    def query(self, lo, hi):
        """Fold op over [lo, hi)."""
        left = right = self.e
        lo += self.n
        hi += self.n
        while lo < hi:
            if lo & 1:
                left = self.op(left, self.t[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                right = self.op(self.t[hi], right)
            lo //= 2
            hi //= 2
        return self.op(left, right)


def sieve(n):
    """Return list of primes <= n."""
    if n < 2:
        return []
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if is_p[i]]


MOD = 10**9 + 7


def mod_inv(a, mod=MOD):
    """Modular inverse for prime mod (Fermat)."""
    return pow(a, mod - 2, mod)


def n_choose_k_table(n, mod=MOD):
    """Precompute factorials so nCk is O(1). Returns a function ncr(n, k)."""
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % mod
    inv = [1] * (n + 1)
    inv[n] = pow(fact[n], mod - 2, mod)
    for i in range(n, 0, -1):
        inv[i - 1] = inv[i] * i % mod

    def ncr(a, b):
        if b < 0 or b > a:
            return 0
        return fact[a] * inv[b] % mod * inv[a - b] % mod

    return ncr


def first_true(lo, hi, pred):
    """Smallest x in [lo, hi] with pred(x) True, assuming pred is monotone
    (False...False True...True). Returns hi + 1 if none."""
    hi += 1
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def dijkstra(adj, src):
    """adj[u] = list of (v, w) with w >= 0. Returns distance list (inf if unreachable)."""
    dist = [float("inf")] * len(adj)
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def prefix_function(s):
    """KMP prefix function: pi[i] = length of longest proper border of s[:i+1]."""
    pi = [0] * len(s)
    for i in range(1, len(s)):
        k = pi[i - 1]
        while k and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def find_occurrences(text, pattern):
    """All start indices of pattern in text, O(n + m)."""
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern + "\x00" + text)
    m = len(pattern)
    return [i - 2 * m for i in range(len(pi)) if pi[i] == m]


def lis_length(a):
    """Length of the longest strictly increasing subsequence, O(n log n)."""
    tails = []
    for x in a:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
