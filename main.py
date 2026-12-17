import os
import sys
sys.setrecursionlimit(10000)


def solve_one(n, givens, cons):
    m = n * n
    full = (1 << n) - 1
    succ = [[] for _ in range(m)]  # succ[i]: cells greater than i
    pred = [[] for _ in range(m)]  # pred[i]: cells less than i
    for a, b in cons:
        succ[a].append(b)
        pred[b].append(a)

    # Inequality-chain bounds: longest path through the < graph.
    lo = [1] * m
    hi = [n] * m
    for _ in range(n):
        changed = False
        for a, b in cons:
            if lo[b] < lo[a] + 1:
                lo[b] = lo[a] + 1
                changed = True
            if hi[a] > hi[b] - 1:
                hi[a] = hi[b] - 1
                changed = True
        if not changed:
            break

    peers = []
    for i in range(m):
        r, c = divmod(i, n)
        ps = [r * n + cc for cc in range(n) if cc != c]
        ps += [rr * n + c for rr in range(n) if rr != r]
        peers.append(ps)

    dom = [0] * m
    for i in range(m):
        g = givens[i]
        if g:
            dom[i] = 1 << (g - 1)
        else:
            dom[i] = full & (((1 << hi[i]) - 1) ^ ((1 << (lo[i] - 1)) - 1))

    def propagate(d, stack):
        inq = bytearray(m)
        for i in stack:
            inq[i] = 1
        while stack:
            i = stack.pop()
            inq[i] = 0
            di = d[i]
            if not di:
                return False
            if di & (di - 1) == 0:  # singleton: eliminate from peers
                for p in peers[i]:
                    if d[p] & di:
                        d[p] &= ~di
                        if not d[p]:
                            return False
                        if not inq[p]:
                            inq[p] = 1
                            stack.append(p)
            # Inequality bounds from this cell's min/max.
            mx = di.bit_length()          # largest possible value
            mn = (di & -di).bit_length()  # smallest possible value
            if pred[i]:
                mask = (1 << (mx - 1)) - 1  # values < mx
                for p in pred[i]:
                    if d[p] & ~mask:
                        d[p] &= mask
                        if not d[p]:
                            return False
                        if not inq[p]:
                            inq[p] = 1
                            stack.append(p)
            if succ[i]:
                mask = full ^ ((1 << mn) - 1)  # values > mn
                for s in succ[i]:
                    if d[s] & ~mask:
                        d[s] &= mask
                        if not d[s]:
                            return False
                        if not inq[s]:
                            inq[s] = 1
                            stack.append(s)
        return True

    units = [[r * n + c for c in range(n)] for r in range(n)]
    units += [[r * n + c for r in range(n)] for c in range(n)]

    def hidden_singles(d):
        # Only called when plain propagation left cells unsolved, so easy
        # puzzles never pay for it; on hard ones it prunes whole branches.
        while True:
            forced = []
            for unit in units:
                counts = [0] * n
                last = [-1] * n
                for i in unit:
                    bits = d[i]
                    while bits:
                        bit = bits & -bits
                        bits ^= bit
                        v = bit.bit_length() - 1
                        counts[v] += 1
                        last[v] = i
                for v in range(n):
                    if counts[v] == 1:
                        i = last[v]
                        if d[i] != (1 << v):
                            forced.append((i, 1 << v))
            if not forced:
                return True
            stack = []
            for i, bit in forced:
                if d[i] & bit:
                    if d[i] != bit:
                        d[i] = bit
                        stack.append(i)
                else:
                    return False
            if stack and not propagate(d, stack):
                return False

    def search(d):
        # Hidden singles first (cheap relative to a wrong branch), then
        # MRV branching. Skip the scan entirely once solved.
        for i in range(m):
            if d[i] & (d[i] - 1):
                if not hidden_singles(d):
                    return None
                break
        # MRV branching.
        best = -1
        best_cnt = n + 1
        for i in range(m):
            cnt = d[i].bit_count()
            if 1 < cnt < best_cnt:
                best_cnt = cnt
                best = i
                if cnt == 2:
                    break
        if best < 0:
            return d
        bits = d[best]
        while bits:
            bit = bits & -bits
            bits ^= bit
            nd = d[:]
            nd[best] = bit
            if propagate(nd, [best]):
                res = search(nd)
                if res is not None:
                    return res
        return None

    if not propagate(dom, list(range(m))):
        return givens
    solved = search(dom)
    if solved is None:
        return givens
    return [d.bit_length() for d in solved]


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        m = n * n
        givens = nums[pos:pos + m]
        pos += m
        cons = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos], nums[pos + 1], nums[pos + 2], nums[pos + 3]
            pos += 4
            cons.append((r1 * n + c1, r2 * n + c2))
        sol = solve_one(n, givens, cons)
        for r in range(n):
            out_lines.append(" ".join(map(str, sol[r * n:(r + 1) * n])))
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    if os.path.isdir("/input"):
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    else:
        files = []
    if files:
        os.makedirs("/output", exist_ok=True)
        for f in files:
            with open(os.path.join("/input", f), "rb") as fh:
                data = fh.read()
            result = solve_batch(data)
            with open(os.path.join("/output", f[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_batch(data))


if __name__ == "__main__":
    main()
