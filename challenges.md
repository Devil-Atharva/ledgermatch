# Challenges

## 1. Event identity and keeping the baseline clean

Equal amounts can come from different events. The regression uses two
separate 15-paise refunds and repeats only one ID. The starter returned
55 paise. The fixed result is 70. An empty event list still returns zero.

The evaluation checkout already had a working set-based draft and a refund
parameter rename. Baseline checks used a separate worktree at `main` so
they ran against the original code. The first commit carries forward the
event draft and preserves the starter refund signature for the next issue.
