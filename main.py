import sys, os

# Fast exact shortest-path solver for batches of grid mazes.
# Bidirectional BFS, layer by layer, expanding the smaller frontier.
# Flat padded grid (border of walls), bytearray walls, plain int lists
# for distances, list frontiers with index pointers (no deque/dict/set).

_TR = bytes([1 if i == 35 else 0 for i in range(256)])  # '#' -> 1, else 0


def _solve_maze(wall, W, n, s, e, manhattan):
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    is_ = 0
    ie = 0
    d_s = 0
    d_e = 0
    best = -1
    while is_ < len(fs) and ie < len(fe):
        if best == manhattan:
            break
        if best >= 0 and d_s + d_e > best:
            break
        if len(fs) - is_ <= len(fe) - ie:
            # Expand one S layer (nodes at distance d_s -> d_s + 1).
            end = len(fs)
            nd = d_s + 1
            while is_ < end:
                u = fs[is_]
                is_ += 1
                v = u - W
                if not wall[v] and ds[v] < 0:
                    ds[v] = nd
                    fs.append(v)
                    dv = de[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u + W
                if not wall[v] and ds[v] < 0:
                    ds[v] = nd
                    fs.append(v)
                    dv = de[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u - 1
                if not wall[v] and ds[v] < 0:
                    ds[v] = nd
                    fs.append(v)
                    dv = de[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u + 1
                if not wall[v] and ds[v] < 0:
                    ds[v] = nd
                    fs.append(v)
                    dv = de[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
            d_s = nd
        else:
            # Expand one E layer.
            end = len(fe)
            nd = d_e + 1
            while ie < end:
                u = fe[ie]
                ie += 1
                v = u - W
                if not wall[v] and de[v] < 0:
                    de[v] = nd
                    fe.append(v)
                    dv = ds[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u + W
                if not wall[v] and de[v] < 0:
                    de[v] = nd
                    fe.append(v)
                    dv = ds[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u - 1
                if not wall[v] and de[v] < 0:
                    de[v] = nd
                    fe.append(v)
                    dv = ds[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
                v = u + 1
                if not wall[v] and de[v] < 0:
                    de[v] = nd
                    fe.append(v)
                    dv = ds[v]
                    if dv >= 0:
                        c = nd + dv
                        if best < 0 or c < best:
                            best = c
            d_e = nd
    return best


def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        inpath = '/input/' + names[0]
        with open(inpath, 'rb') as f:
            data = f.read()
        nm = names[0]
        outname = nm[:-3] + '.out' if nm.endswith('.in') else nm + '.out'
        outpath = '/output/' + outname
        to_stdout = False
    else:
        data = sys.stdin.buffer.read()
        outpath = None
        to_stdout = True

    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        # "R C" line.
        sp = lines[idx].find(b' ')
        R = int(lines[idx][:sp])
        C = int(lines[idx][sp + 1:])
        idx += 1
        W = C + 2
        n = (R + 2) * W
        wall = bytearray(b'\x01') * n
        s = -1
        e = -1
        base = W + 1
        for r in range(R):
            row = lines[idx]
            idx += 1
            off = base + r * W
            wall[off:off + C] = row.translate(_TR)
            j = row.find(b'S')
            if j >= 0:
                s = off + j
            j = row.find(b'E')
            if j >= 0:
                e = off + j
        out.append(str(_solve_maze(wall, W, n, s, e,
                                   abs(s // W - e // W) + abs(s % W - e % W))))
    res = ('\n'.join(out) + '\n').encode()
    if to_stdout:
        sys.stdout.buffer.write(res)
    else:
        try:
            os.makedirs('/output', exist_ok=True)
        except OSError:
            pass
        with open(outpath, 'wb') as f:
            f.write(res)


main()
