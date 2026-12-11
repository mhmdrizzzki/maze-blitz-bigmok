#!/usr/bin/env python3
"""64-Maze Blitz: exact shortest path in a grid, per maze.

Reads /input/<id>.in, writes /output/<id>.out. Each maze is padded with a '#' ring
so a neighbour is always pos-1, pos+1, pos-w, pos+w with no wrap test, then a
level-by-level BFS over one bytearray of seen cells stops the moment E is reached.
"""
import os


def main() -> None:
    src = os.environ.get("INPUT_DIR") or "/input"
    dst = os.environ.get("OUTPUT_DIR") or "/output"
    name = sorted(os.listdir(src))[0]
    cid = name[:-3] if name.endswith(".in") else name
    lines = open(os.path.join(src, name), "rb").read().split(b"\n")
    nl = len(lines)
    p = 0
    while p < nl and not lines[p].strip():
        p += 1
    t = int(lines[p])
    p += 1
    WALL = 35  # '#'
    DOT = 46
    out = []
    for _ in range(t):
        while p < nl and not lines[p].strip():
            p += 1
        r_, c_ = lines[p].split()
        rows = int(r_)
        cols = int(c_)
        p += 1
        w = cols + 2
        grid = bytearray(b"#" * (w * (rows + 2)))
        for r in range(rows):
            row = lines[p].rstrip()
            p += 1
            base = (r + 1) * w + 1
            n = len(row)
            if n > cols:
                n = cols
            grid[base:base + n] = row[:n]
        s = grid.find(b"S")
        e = grid.find(b"E")
        if s < 0 or e < 0:
            out.append(-1)
            continue
        seen = bytearray(len(grid))
        seen[s] = 1
        cur = [s]
        d = 0
        ans = -1
        while cur:
            nxt = []
            ap = nxt.append
            for pos in cur:
                if pos == e:
                    ans = d
                    break
                np = pos - 1
                if grid[np] != WALL and not seen[np]:
                    seen[np] = 1
                    ap(np)
                np = pos + 1
                if grid[np] != WALL and not seen[np]:
                    seen[np] = 1
                    ap(np)
                np = pos - w
                if grid[np] != WALL and not seen[np]:
                    seen[np] = 1
                    ap(np)
                np = pos + w
                if grid[np] != WALL and not seen[np]:
                    seen[np] = 1
                    ap(np)
            if ans >= 0:
                break
            cur = nxt
            d += 1
        out.append(ans)
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, cid + ".out"), "w") as fh:
        fh.write("".join("%d\n" % x for x in out))


if __name__ == "__main__":
    main()
