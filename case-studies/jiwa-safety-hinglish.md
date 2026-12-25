# Case Study: Hindi & Hinglish Safety Keywords (`AryaBandhu/jiwa` PR #8)

- **Repository:** [AryaBandhu/jiwa](https://github.com/AryaBandhu/jiwa)
- **Pull Request:** [#8 — fix(safety): add Hindi and Hinglish sensitive-action keywords](https://github.com/AryaBandhu/jiwa/pull/8)
- **Status:** 🟣 **MERGED** (2026-12-23)

## Problem
Jiwa is a hands-free voice agent that supports English, Hindi, and Hinglish commands. Its sensitive-action confirmation guard only checked English keywords, risking missed confirmation prompts on Hindi/Hinglish phrases involving payments, sending messages, or destructive actions.

## Solution
Added targeted Hindi and Hinglish sensitive-action keywords to the safety evaluation guard so high-risk actions consistently trigger user confirmation across languages.

## Why It Mattered
Directly improves real-world safety for multilingual users while keeping the change minimal, zero-overhead, and easy to maintain.
