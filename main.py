import os
import sys


def solve_one(n, grid, ineq):
    # Domains are bitmasks: bit v set means value v is still possible.
    full = (1 << (n + 1)) - 2
    cells = n * n
    dom0 = [full] * cells
    for i, v in enumerate(grid):
        if v:
            dom0[i] = 1 << v

    # Peers share a row or a column.
    peers = []
    for r in range(n):
        for c in range(n):
            ps = []
            base = r * n
            for k in range(n):
                if k != c:
                    ps.append(base + k)
                if k != r:
                    ps.append(k * n + c)
            peers.append(ps)

    # Inequality adjacency: (other, True) means this cell < other.
    adj = [[] for _ in range(cells)]
    for a, b in ineq:
        adj[a].append((b, True))
        adj[b].append((a, False))

    # Bound masks: values strictly below / above a bound.
    below = [0] * (n + 2)
    above = [0] * (n + 2)
    for v in range(n + 2):
        below[v] = (1 << v) - 2 if v > 1 else 0
        above[v] = full & ~((1 << (v + 1)) - 1)

    degree = [len(adj[i]) for i in range(cells)]

    # Rows and columns, for hidden-single sweeps.
    units = []
    for r in range(n):
        units.append([r * n + c for c in range(n)])
        units.append([k * n + r for k in range(n)])
    row_of = [i // n for i in range(cells)]
    col_of = [i % n for i in range(cells)]

    def propagate(dom, stack):
        # Queue-driven arc consistency: singleton elimination in rows and
        # columns, plus inequality bound trimming through empty cells.
        # Units touched since the last sweep get a hidden-single pass:
        # a value with only one home left in its row/column is forced.
        dirty = bytearray(2 * n)
        while True:
         while stack:
            c = stack.pop()
            dirty[2 * row_of[c]] = 1
            dirty[2 * col_of[c] + 1] = 1
            d = dom[c]
            if not d:
                return False
            if d & (d - 1) == 0:
                # Singleton: remove its value from every peer.
                nd = ~d
                for p in peers[c]:
                    pd = dom[p]
                    if pd & d:
                        if pd == d:
                            return False
                        dom[p] = pd & nd
                        stack.append(p)
            for o, less in adj[c]:
                od = dom[o]
                if less:
                    # c < o: o must exceed min(c), c below max(o).
                    lo = (d & -d).bit_length() - 1
                    new_o = od & above[lo]
                    if not new_o:
                        return False
                    if new_o != od:
                        dom[o] = new_o
                        stack.append(o)
                        od = new_o
                    hi = od.bit_length() - 1
                    new_c = d & below[hi]
                    if not new_c:
                        return False
                    if new_c != d:
                        dom[c] = new_c
                        d = new_c
                        stack.append(c)
                else:
                    # o < c: symmetric.
                    hi = d.bit_length() - 1
                    new_o = od & below[hi]
                    if not new_o:
                        return False
                    if new_o != od:
                        dom[o] = new_o
                        stack.append(o)
                        od = new_o
                    lo = (od & -od).bit_length() - 1
                    new_c = d & above[lo]
                    if not new_c:
                        return False
                    if new_c != d:
                        dom[c] = new_c
                        d = new_c
                        stack.append(c)
         changed = False
         for ui in range(2 * n):
            if not dirty[ui]:
                continue
            dirty[ui] = 0
            seen_once = 0
            seen_more = 0
            for i in units[ui]:
                d = dom[i]
                seen_more |= seen_once & d
                seen_once |= d
            if seen_once != full:
                return False
            singles = seen_once & ~seen_more
            while singles:
                bit = singles & -singles
                singles ^= bit
                for i in units[ui]:
                    if dom[i] & bit:
                        if dom[i] != bit:
                            dom[i] = bit
                            stack.append(i)
                            changed = True
                        break
         if not changed:
            return True

    def search(dom):
        # Branch on the open cell with fewest candidates (MRV),
        # breaking ties towards the most constrained cell.
        best = -1
        best_cnt = 99
        best_deg = -1
        for i in range(cells):
            d = dom[i]
            if d & (d - 1):
                cnt = d.bit_count()
                if cnt < best_cnt or (cnt == best_cnt and degree[i] > best_deg):
                    best = i
                    best_cnt = cnt
                    best_deg = degree[i]
                    if cnt == 2 and degree[i] >= 4:
                        pass
        if best < 0:
            return dom
        d = dom[best]
        while d:
            bit = d & -d
            d ^= bit
            child = dom[:]
            child[best] = bit
            if propagate(child, [best]):
                got = search(child)
                if got is not None:
                    return got
        return None

    if not propagate(dom0, list(range(cells))):
        return grid
    solved = search(dom0)
    return [d.bit_length() - 1 for d in solved]


def run(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out_lines = []
    for _ in range(nums[0]):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = nums[pos:pos + n * n]
        pos += n * n
        ineq = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            ineq.append((r1 * n + c1, r2 * n + c2))
        sol = solve_one(n, grid, ineq)
        for r in range(n):
            out_lines.append(" ".join(map(str, sol[r * n:(r + 1) * n])))
    return ("\n".join(out_lines) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in os.listdir(in_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = run(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(run(data))


if __name__ == "__main__":
    main()
