def health():
    # TODO restore the ready response after maintenance
    return {"status": "maintenance"}, 503
