def net(events):
    seen_ids = set()
    total = 0
    for event_id, amount in events:
        if event_id in seen_ids:
            continue
        seen_ids.add(event_id)
        total += amount
    return total

def state(capture, refund):
    if refund < 0 or refund > capture:
        return "invalid"
    if refund == 0:
        return "captured"
    if refund == capture:
        return "refunded"
    return "partial"

def normalized(reference):
    return reference.replace("-", "").strip().upper()


def match(ref, expected, rows):
    target = normalized(ref)
    found = False
    settled = 0
    for row_ref, amount in rows:
        if normalized(row_ref) == target:
            found = True
            settled += amount
    if not found:
        return "missing"
    if settled == expected:
        return "matched"
    if settled < expected:
        return "short"
    return "excess"
