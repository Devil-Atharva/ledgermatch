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
    return "refunded" if refund else "captured"

def match(ref, expected, rows):
    return "matched" if (ref,expected) in map(tuple,rows) else "missing"
