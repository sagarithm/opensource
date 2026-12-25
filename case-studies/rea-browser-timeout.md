# Case Study: Reject Overflowing Scenario Timers (`morluto/rea` PR #3515)

- **Repository:** [morluto/rea](https://github.com/morluto/rea)
- **Pull Request:** [#3515 — fix(browser): reject overflowing scenario timers](https://github.com/morluto/rea/pull/3515)
- **Issue:** [#3392](https://github.com/morluto/rea/issues/3392)
- **Status:** 🟣 **MERGED** (2026-10-20)

## Problem
Browser scenario waits and deadlines accepted values larger than Node.js's signed 32-bit timer limit (`2_147_483_647 ms`), causing silent integer overflow into unintended millisecond timers.

## Solution
Exported `MAX_BROWSER_SCENARIO_TIMEOUT_MS = 2_147_483_647`, enforced `.max(...)` validation in Zod schemas, and added boundary tests.
