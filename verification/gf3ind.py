"""
Independent GF(3) iterative polynomial-closure engine.
Written from the mathematical semantics of the Derives system:

  ax     input equations (degree <= d)
  lin    linear combinations over GF(3)
  mulv   multiply by a single variable y_v when deg(p) < d
  congr  substitution by pointwise-equal polynomials within budget
         (exactly implemented by normal-form reduction y_v^3 = y_v,
         since reduced forms are unique function representatives)

No code copied from zizorobotics/pvsnp. Independent implementation for
verification/attack purposes.

Representation:
  monomial   = tuple of variable indices, sorted, each var at most twice
               (exponent = multiplicity; the empty tuple () is 1)
  polynomial = dict monomial -> coefficient in GF(3) = {0,1,2}
"""

from itertools import combinations_with_replacement
from collections import deque
import time


# ---------- finite-field arithmetic on monomials ----------

def mmul(m1, m2):
    """Multiply two monomials and reduce exponents mod the field identity
    x^3 = x (so exponent e becomes 1 + (e-1) % 2: 1->1, 2->2, 3->1, 4->2).
    Returns None if the product's reduced exponent cap is exceeded --
    cannot happen here because inputs are capped at 2 and reduction
    brings anything back under the cap."""
    cnt = {}
    for v in m1:
        cnt[v] = cnt.get(v, 0) + 1
    for v in m2:
        cnt[v] = cnt.get(v, 0) + 1
    out = []
    for v in sorted(cnt):
        e = 1 + (cnt[v] - 1) % 2
        out.extend([v] * e)
    return tuple(out)


def mdeg(m):
    return len(m)


# ---------- polynomials as sparse dicts ----------

def padd(p, q, sa=1, sb=1):
    """sa*p + sb*q over GF(3), fresh dict."""
    out = dict()
    for m, c in p.items():
        out[m] = (sa * c) % 3
    for m, c in q.items():
        out[m] = (out.get(m, 0) + sb * c) % 3
        if out[m] % 3 == 0:
            del out[m]
    return {m: c % 3 for m, c in out.items() if c % 3}


def pmulvar(p, v):
    """Multiply polynomial by variable y_v, reduce exponents."""
    out = {}
    for m, c in p.items():
        mm = mmul(m, (v,))
        out[mm] = (out.get(mm, 0) + c) % 3
    return {m: c for m, c in out.items() if c}


def pdeg(p):
    return max((len(m) for m in p), default=0)


def edge_poly(u, v):
    """E(u,v) = (y_u - y_v)^2 - 1 = y_u^2 + y_u y_v + y_v^2 - 1  over GF(3)."""
    # (y_u - y_v)^2 = y_u^2 - 2 y_u y_v + y_v^2 = y_u^2 + y_u y_v + y_v^2 (char 3)
    return {(u, u): 1, (u, v): 1, (v, v): 1, (): 2}


def eval_poly(p, assign):
    """Evaluate polynomial at a full assignment dict var -> value in GF(3)."""
    tot = 0
    for m, c in p.items():
        t = 1
        for v in m:
            t = (t * assign[v]) % 3
        tot = (tot + c * t) % 3
    return tot


# ---------- echelon basis over GF(3), keyed by leading monomial ----------

class Basis:
    """Row-echelon basis. Pivot ordering: by (degree, monomial) descending,
    so the leading monomial is the highest-degree one; ties broken
    lexicographically descending. Only requirement: consistent total order
    respecting degree (so pivot degree = polynomial degree)."""

    def __init__(self, key):
        self.rows = {}          # pivot monomial -> polynomial dict
        self.key = key          # monomial ordering key function

    def lead(self, p):
        return max(p, key=self.key)

    def reduce(self, p):
        """Eliminate leading monomials using basis rows. Returns remainder."""
        p = dict(p)
        while p:
            lm = self.lead(p)
            if lm not in self.rows:
                break
            row = self.rows[lm]
            # coefficients: p has c at lm, row has 1 (kept monic)
            c = p[lm] % 3
            if c:
                p = padd(p, row, 1, (-c) % 3)
        return p

    def insert(self, p):
        """Reduce then add; returns (pivot, poly) if new row added, else None."""
        p = self.reduce(p)
        if not p:
            return None
        lm = self.lead(p)
        # make monic
        inv = 1 if p[lm] == 1 else 2   # inverse of 1 is 1, of 2 is 2 in GF(3)
        if inv != 1:
            p = {m: (c * inv) % 3 for m, c in p.items()}
        self.rows[lm] = p
        return lm, p


def monomial_order(n, d):
    """Total ordering of monomials consistent with degree:
    key = (degree, monomial-as-tuple)."""
    return lambda m: (len(m), m)


# ---------- the iterative closure ----------

class IterativeClosure:
    def __init__(self, n, edges, d, priority=False):
        self.n = n
        self.d = d
        self.edges = edges
        self.key = monomial_order(n, d)
        self.basis = Basis(self.key)
        self.priority = priority
        if priority:
            import heapq
            self.worklist = []    # heap of (degree, pivot) — lowest degree first
            self._heapq = heapq
        else:
            self.worklist = deque()   # pivots pending multiplication
        self.processed = set()    # pivots already multiplied out
        self.inserts = 0
        self.mults = 0
        for (u, v) in edges:
            self._insert(edge_poly(u, v))

    def _insert(self, p):
        r = self.basis.insert(p)
        if r is not None:
            self.inserts += 1
            lm, poly = r
            if pdeg(poly) < self.d:
                if self.priority:
                    self._heapq.heappush(self.worklist, (pdeg(poly), lm))
                else:
                    self.worklist.append(lm)
        return r

    def refuted(self):
        return () in self.basis.rows

    def run(self, max_time=None, max_mults=None, verbose=False):
        t0 = time.time()
        while self.worklist and not self.refuted():
            if self.priority:
                _, lm = self._heapq.heappop(self.worklist)
            else:
                lm = self.worklist.popleft()
            if lm in self.processed:
                continue
            row = self.basis.rows.get(lm)
            if row is None:
                continue
            self.processed.add(lm)
            if pdeg(row) >= self.d:
                continue
            for v in range(self.n):
                prod = pmulvar(row, v)
                self.mults += 1
                self._insert(prod)
                if self.refuted():
                    break
            if max_mults and self.mults > max_mults:
                return "cap_mults", time.time() - t0
            if max_time and (time.time() - t0) > max_time:
                return "cap_time", time.time() - t0
        if self.refuted():
            return "refuted", time.time() - t0
        return "saturated", time.time() - t0

    def verify_closed(self):
        """Independent certificate of saturation: every basis row of
        degree < d, multiplied by any variable, reduces to zero. Also
        verifies all edge axioms lie in the span."""
        if self.refuted():
            return True
        for (u, v) in self.edges:
            if self.basis.reduce(edge_poly(u, v)):
                return False
        for lm, row in self.basis.rows.items():
            if pdeg(row) < self.d:
                for v in range(self.n):
                    if self.basis.reduce(pmulvar(row, v)):
                        return False
        return True

    def dim(self):
        return len(self.basis.rows)


# ---------- exact 3-colourability oracle (independent) ----------

def oracle3(n, edges, want_count=False, node_limit=2_000_000):
    """Exact backtracking 3-colouring oracle with forward-checking.
    Returns (colourable: bool, witness or None, nodes)."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    color = [-1] * n
    nodes = [0]
    order = sorted(range(n), key=lambda x: -len(adj[x]))
    count = [0]

    def bt(idx):
        nodes[0] += 1
        if nodes[0] > node_limit:
            return "limit"
        if idx == n:
            count[0] += 1
            return True
        v = order[idx]
        used = {color[w] for w in adj[v] if color[w] != -1}
        for c in range(3):
            if c not in used:
                color[v] = c
                r = bt(idx + 1)
                if r == "limit":
                    color[v] = -1
                    return "limit"
                if r and not want_count:
                    return True
                color[v] = -1
        return count[0] > 0 if want_count else False

    r = bt(0)
    if r == "limit":
        return None, None, nodes[0]
    if count[0] or r is True:
        return True, (list(color) if not want_count else count[0]), nodes[0]
    return False, None, nodes[0]


# ---------- graph constructors ----------

def complete(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def cycle(n):
    return [(i, (i + 1) % n) for i in range(n)]


def mycielski(base_edges, base_n):
    """Standard Mycielskian: shadow vertices n..2n-1, apex 2n.
    Returns (n', edges')."""
    edges = list(base_edges)
    n = base_n
    for (u, v) in base_edges:
        edges.append((u, v + n))
        edges.append((v, u + n))
    apex = 2 * n
    for v in range(n):
        edges.append((v + n, apex))
    return 2 * n + 1, edges


def gen_mycielski_cycle(cycle_len, shadow_levels):
    """Generalised Mycielskian of the odd cycle C_l with the given number
    of shadow levels, plus apex. Level 0 = original cycle, levels 1..r
    shadows. Construction (standard): for each cycle edge (u,v) and each
    boundary i -> i+1: u_i -- v_{i+1} and v_i -- u_{i+1}; apex joined to
    every top-level vertex.
    Returns (n, edges)."""
    L = cycle_len
    r = shadow_levels
    def vtx(level, i):
        return level * L + i
    edges = []
    # level-0 cycle edges
    cyc = cycle(L)
    for (a, b) in cyc:
        edges.append((vtx(0, a), vtx(0, b)))
    # cross edges at each boundary
    for lev in range(r):
        for (a, b) in cyc:
            edges.append((vtx(lev, a), vtx(lev + 1, b)))
            edges.append((vtx(lev, b), vtx(lev + 1, a)))
    # apex
    apex = (r + 1) * L
    for i in range(L):
        edges.append((vtx(r, i), apex))
    n = (r + 1) * L + 1
    edges = sorted(set(tuple(sorted(e)) for e in edges))
    return n, edges


def triangle_free(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges:
        if adj[u] & adj[v]:
            return False
    return True
