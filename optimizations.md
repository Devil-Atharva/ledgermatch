# Optimizations

## 1. Track event IDs in one pass

With the default browser input, counting the repeated A-01 notification
once reduces A's expected amount from 2,000 to 1,000 paise. The loop makes
one pass through the events and needs space for one entry per unique ID.
A dictionary could also keep the first entry, but it would store amounts
we already add to the running total. The change was verified for correctness
with the same inputs before and after. No timing comparison was made.

## 2. Compare amounts directly

For a capture of 1,000, the same input of 200 now returns partial instead of
refunded. A percentage would require division and would add rounding
questions. Direct integer comparisons keep the four states easy to explain
and use constant space and a fixed number of comparisons.
