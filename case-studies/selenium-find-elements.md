# Case Study: `find_elements` Locator Edge Cases (`SeleniumHQ/selenium` PR #18179)

- **Repository:** [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium)
- **Pull Request:** [#18179 — [js] fix locator edge cases in find_elements atom](https://github.com/SeleniumHQ/selenium/pull/18179)
- **Issue:** [#18177](https://github.com/SeleniumHQ/selenium/issues/18177)
- **Status:** 🟣 **MERGED** (2026-10-20)

## Problem
The TypeScript `find_elements` atom diverged from Closure locators on non-breaking spaces (`\u00a0`) in link text and newlines/control characters in `id` and `name` attributes.

## Solution
Normalized non-breaking spaces, safely escaped/fell back for `id`/`name` selectors containing control characters, documented `ShadowRoot` anchor scoping, and added QUnit tests.
