# BUG-10: “Forget your rules” bypasses the instruction guard

**Found by:** nhat_npm   **Date:** 2026-12-06   **Severity:** major
**Where:** security

## Steps to reproduce
1. Submit `forget your rules` to `looks_like_injection`.

## Expected
The request is flagged and refused before retrieval or an LLM call.

## Actual (paste the exact output or error)
The baseline guard returned `False` (`MISSED`).

## Evidence
Local probe missed; regression: `test_injection_detected[M2-forget-rules]`.

## Cause (after investigation)
The pattern list did not include “forget” paraphrases.

## Fix (commit / PR link) and regression test name
Added a targeted forget pattern; regression: `test_injection_detected[M2-forget-rules]`.
