# Futoshiki Blitz

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/meviusorg5799/futoshiki-blitz-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/meviusorg5799/futoshiki-blitz-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Fast Futoshiki solver for the make.fun Futoshiki Blitz bounty.

## Approach

- Lean integer bitmask domains for every cell.
- Inequality-chain longest-path bounds give each cell a min/max value
  before search starts.
- Queue propagation: singleton elimination across row/column peers plus
  inequality-bound tightening from each cell's current min/max.
- Hidden singles in rows and columns, applied only when propagation alone
  leaves the grid unsolved (so easy puzzles pay nothing for it).
- MRV (minimum remaining values) branching with cheap domain-list copies.
- Fast batch parsing via `map(int, data.split())` and joined output.

Deterministic, Python standard library only.

## Usage

Reads batch files from `/input/<id>.in` and writes `/output/<id>.out`;
with no `/input` files it reads stdin and writes stdout.

Input: `T`, then per puzzle `N K`, the `N x N` givens (0 = blank), and
`K` constraints `r1 c1 r2 c2` meaning `grid[r1][c1] < grid[r2][c2]`.
Output: per puzzle, `N` lines of space-separated values; puzzles are
consecutive with no blank line.

## License

MIT — see [LICENSE](LICENSE).
