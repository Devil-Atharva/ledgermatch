# AI Tool Use

## 1. Prevent duplicate postings

An AI coding assistant helped review the assignment and verify the local
set-based `net()` draft. It added tests for equal-valued refunds with different
IDs, a retried refund, and an empty event list. The original failure was
reproduced on `main`, and the browser and tests were run again after the fix.
The evidence records the observed results.

## 2. Classify refunds and reversals

An AI coding assistant helped implement the refund boundaries and verify
the original function signature. It ran the failing starter cases, the new
boundary checks, and the browser example with zero, partial, full,
negative and excessive refunds.
