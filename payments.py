"""Tiny payment helper used to exercise a real code review."""


def charge(amount_cents, card_token, provider):
    """Charge a card, retrying once on a timeout.

    Bug: the retry calls charge() again with no idempotency key, so a
    provider timeout followed by a successful late response causes a
    double charge. Deliberately included so the review playbook has a
    real, describable defect to find.
    """
    resp = provider.charge(amount_cents, card_token)
    if resp.timed_out:
        resp = provider.charge(amount_cents, card_token)
    return resp
