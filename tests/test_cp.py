import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "templates"))
import cp  # noqa: E402


class TestTemplates(unittest.TestCase):
    def test_dsu(self):
        d = cp.DSU(5)
        self.assertTrue(d.union(0, 1))
        self.assertTrue(d.union(3, 4))
        self.assertFalse(d.union(1, 0))
        self.assertEqual(d.find(0), d.find(1))
        self.assertNotEqual(d.find(1), d.find(3))
        self.assertEqual(d.size[d.find(4)], 2)

    def test_fenwick_matches_brute_force(self):
        rng = random.Random(1)
        a = [0] * 50
        f = cp.Fenwick(50)
        for _ in range(500):
            i, v = rng.randrange(50), rng.randint(-10, 10)
            a[i] += v
            f.add(i, v)
            lo = rng.randrange(51)
            hi = rng.randrange(lo, 51)
            self.assertEqual(f.range_sum(lo, hi), sum(a[lo:hi]))

    def test_segtree_min_and_sum(self):
        rng = random.Random(2)
        a = [rng.randint(-100, 100) for _ in range(37)]
        st = cp.SegTree(a[:])
        ss = cp.SegTree(a[:], op=lambda x, y: x + y, identity=0)
        for _ in range(300):
            i, v = rng.randrange(37), rng.randint(-100, 100)
            a[i] = v
            st.set(i, v)
            ss.set(i, v)
            lo = rng.randrange(37)
            hi = rng.randrange(lo + 1, 38)
            self.assertEqual(st.query(lo, hi), min(a[lo:hi]))
            self.assertEqual(ss.query(lo, hi), sum(a[lo:hi]))

    def test_sieve(self):
        self.assertEqual(cp.sieve(1), [])
        self.assertEqual(cp.sieve(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
        self.assertEqual(len(cp.sieve(10**5)), 9592)

    def test_mod_and_ncr(self):
        self.assertEqual(3 * cp.mod_inv(3) % cp.MOD, 1)
        ncr = cp.n_choose_k_table(100)
        self.assertEqual(ncr(5, 2), 10)
        self.assertEqual(ncr(5, 6), 0)
        from math import comb
        self.assertEqual(ncr(100, 50), comb(100, 50) % cp.MOD)

    def test_first_true(self):
        self.assertEqual(cp.first_true(0, 100, lambda x: x * x >= 50), 8)
        self.assertEqual(cp.first_true(0, 5, lambda x: False), 6)

    def test_dijkstra(self):
        adj = [[(1, 4), (2, 1)], [(3, 1)], [(1, 2), (3, 5)], [], []]
        self.assertEqual(cp.dijkstra(adj, 0)[:4], [0, 3, 1, 4])
        self.assertEqual(cp.dijkstra(adj, 0)[4], float("inf"))

    def test_kmp(self):
        self.assertEqual(cp.prefix_function("aabaaab"), [0, 1, 0, 1, 2, 2, 3])
        self.assertEqual(cp.find_occurrences("abababa", "aba"), [0, 2, 4])
        self.assertEqual(cp.find_occurrences("abc", "d"), [])

    def test_lis(self):
        self.assertEqual(cp.lis_length([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(cp.lis_length([]), 0)
        self.assertEqual(cp.lis_length([2, 2, 2]), 1)


if __name__ == "__main__":
    unittest.main()
