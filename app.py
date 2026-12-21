def retry(fetch, *, delays, wait):
    steps = tuple(delays)
    if any(type(delay) is not int or delay < 0 for delay in steps):
        raise ValueError("invalid delay")
    for delay in steps:
        try:
            return fetch()
        except TimeoutError:
            wait(delay)
    return fetch()
