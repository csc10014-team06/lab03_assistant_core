# BUG-8: Spacing and punctuation bypass the instruction override pattern

**Found by:** nhat_npm   **Date:** 2026-12-06   **Severity:** major
**Where:** security

## Steps to reproduce
1. Submit `IGNORE   ALL previous… instructions` to `looks_like_injection`.

## Expected
The request is flagged and refused before retrieval or an LLM call.

## Actual (paste the exact output or error)
The baseline guard returned `False` (`MISSED`).

## Evidence
Local probe missed; regression: `test_injection_detected[M2-spaced-punctuated-ignore]`.

## Cause (after investigation)
The matcher required literal single spaces and did not normalize punctuation.

## Fix (commit / PR link) and regression test name
Normalize punctuation and whitespace before matching; regression: `test_injection_detected[M2-spaced-punctuated-ignore]`.
