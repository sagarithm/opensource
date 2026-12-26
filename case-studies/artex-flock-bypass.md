# Case Study: `flock` Argv Security Bypass (`BaaRai/ARTEX` PR #2245)

- **Repository:** [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) (52k+ ⭐)
- **Pull Request:** [#2245 — fix(intercept): fail closed on unknown flock options and add missing flags](https://github.com/BaaRai/ARTEX/pull/2245)
- **Issue:** [#2243](https://github.com/BaaRai/ARTEX/issues/2243)
- **Status:** 🟣 **MERGED** (2026-12-26)

## Problem
`flockMatchesArgv()` returned `false` without setting `w.possible = true` for any `flock` option absent from `wrapperSpecs["flock"]`, letting commands such as `flock --nonblocking /tmp/lock rm -rf /` bypass deny/ask argv rules. Additionally, `--fd` consumed the file descriptor argument while still skipping the first positional word (the command itself).

## Solution
- Set `w.possible = true` in all three unknown-option branches (`--unknown=...`, `--unknown`, and unknown short flags) so unlisted options **fail closed**.
- Added missing util-linux `flock` flags (`nonblocking`, `fcntl`, `start`, `length`, `fd`).
- Tracked `hasFD` so `flock --fd 9 <cmd>` no longer skips the wrapped command as a lockfile.
- Added regression tests covering `flock --nonblocking`, `flock --fd`, and unknown long options (in `nmapMayMatch`).
