# Task 9 ambiguities (not covered by hidden tests)

1. Invalid `max_keys` values.
   Spec phrase: "With `max_keys` set, the limiter tracks at most that many keys." Nothing says what `0`, a negative number, a float or a bool does. `max_keys=0` is the sharpest case: "at most zero keys" cannot hold, because `check` must record a hit. A good implementer flags it and picks a stated default (for example `ThrottleError` for anything but an int of at least 1).

2. Negative or zero timestamps, and bool timestamps.
   Spec phrase: "Times are seconds, given as an `int` or a finite `Decimal`". Negative `now` values are neither allowed nor forbidden, and `True` is an `int` in Python. Flag it; do not silently add a rule.

3. Non-int elements in `delays` and bool arguments for the integer parameters.
   Spec phrase: "`delays` may be any iterable of ints of at least 0". A `float` such as `100.0`, a `Decimal`, or `True` is not mentioned. The same gap exists for `limit`, `retries`, `base_ms`, `cap_ms`, `min_ms` and `budget_ms` given as `bool`. Flag it and state the default chosen.

4. What `next_delay_ms` does with a denied `Decision` whose `retry_after` is zero, negative, or non-finite (hand-built rather than returned by the limiter).
   Spec phrase: "the server-style wait `retry_after` is converted to milliseconds, rounded up ... and the larger of the two numbers is returned". The limiter only produces positive values, but `Decision` is a public dataclass anyone can construct. Whether to validate it is not said.

5. (Minor) Whether `peek` or `remaining` on a key that exists but whose hits have all expired still enforces the ordering rule for a `now` earlier than the key's last check. The spec says ordering is enforced for the "remembered" timestamp; it does not say that expiry of the hits clears it (the tests only cover non-expired and equal cases).
