# Approach

LedgerMatch helps a reviewer find payments whose expected and settled
amounts differ. The browser sends comma-separated rows to `app.py`.
`product.py` prepares the inputs and calls `workflows.py`. The offline
demo reads the sample dataset and calls the same calculations.

The unchanged `main` checkout at `0fc2a4f` ran on Windows with Python 3.14.4.
The demo processed 2,000 records per workflow. Discovery found 56 passes and
244 assertion failures across 300 supplied tests.

## 1. Prevent duplicate postings

`net()` added every delivery. A repeated payment or refund therefore changed
the expected total twice. The existing local draft used a set of event IDs.
The fix keeps that loop and adds an amount only on the first sight of its ID.
Different IDs may still carry equal signed amounts.

With the default browser inputs, A's expected amount changed from 2,000 to
1,000 paise. A's status still said `missing` at this stage because settlement
matching was pending. The supplied `test_net_01` changed from failing
(2,000 versus 1,000) to passing. Both new tests passed. Discovery found
143 passes and 159 failures (302 tests total). The remaining failures
belonged to refund classification and settlement matching.

Reproduce with `py -3 app.py`, `py -3 -m unittest -v -k test_net` and
`py -3 -m unittest discover -v`. See [issue 1 evidence](evidence/01-event-postings/).
