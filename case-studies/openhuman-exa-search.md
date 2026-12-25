# Case Study: Exa Search Silent Failure (`tinyhumansai/openhuman` PR #5977)

- **Repository:** [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman)
- **Pull Request:** [#5977](https://github.com/tinyhumansai/openhuman/pull/5977)
- **Issue:** [#5750](https://github.com/tinyhumansai/openhuman/issues/5750)
- **Status:** 🟣 **MERGED**

## Problem
When Exa API credits were exhausted, the search tool failed silently instead of surfacing an actionable error to the agent and user.

## Solution
Propagated structured error information from `reqwest`/HTTP handling in Rust so exhausted-credit failures fail loudly and clearly, allowing fallback or user notification.

## Stack
Rust, Axum, `reqwest`, `tokio`.
