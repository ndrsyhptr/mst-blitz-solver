import os


def solve(path):
    with open(path, "rb") as f:
        data = f.read()
    toks = data.split()
    n = int(toks[0])
    m = int(toks[1])
    if n == 1:
        return 0
    if m == 0:
        return -1
    end = 2 + 3 * m
    us = map(int, toks[2:end:3])
    vs = map(int, toks[3:end:3])
    ws = map(int, toks[4:end:3])
    edges = [(w << 34) | (u << 17) | v for w, u, v in zip(ws, us, vs) if u != v]
    if len(edges) < n - 1:
        return -1
    edges.sort()
    parent = list(range(n))
    rank = [0] * n
    total = 0
    need = n - 1
    for key in edges:
        v = key & 131071
        u = (key >> 17) & 131071
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if rank[u] < rank[v]:
                u, v = v, u
            parent[v] = u
            if rank[u] == rank[v]:
                rank[u] += 1
            total += key >> 34
            need -= 1
            if not need:
                return total
    return -1


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(indir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    answer = solve(os.path.join(indir, name))
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
