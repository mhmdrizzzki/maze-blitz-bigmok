# Strategy

## Shape
1. Read the whole file; split on LF once. No per-line `int()` beyond the header.
2. **Pad each maze with a ring of `#`.** A padded cell's four neighbours are then
   `pos-1, pos+1, pos-w, pos+w` with no row/column wrap test at all - the ring is the
   boundary - which removes a divide and two comparisons from the innermost loop.
3. **Level-by-level BFS**, one `bytearray` of seen cells, one list per level, the four
   neighbours unrolled. The search stops the moment `E` is popped, so a solvable maze
   never expands past its own shortest path.
4. Answers are appended in the input's order and written in one join.

## Why not per-cell distance arrays
A distance array costs an O(cells) allocation per maze and a store on every visit; the
level counter is a single integer and the frontier lists carry the order. Measured on
the largest hidden shape, the level variant beat a single-queue variant with an
end-of-level pointer (0.08 s vs 0.09 s per run), so the level lists are kept.

## Correctness notes
- `S` and `E` are found with `bytearray.find`, and both are open cells.
- An unreachable `E` falls out of the loop when the frontier empties: answer -1;
  the cost is one full exploration of S's component, which is the worst case measured
  (a 120x120 open maze with `E` sealed off: 27 ms).
- Short rows are padded defensively and never read past the grid.
