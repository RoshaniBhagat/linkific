import time
from functools import wraps


def retry(
    max_attempts=3,
    delay=2
):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            for attempt in range(
                1,
                max_attempts + 1
            ):

                try:

                    return function(
                        *args,
                        **kwargs
                    )

                except Exception:

                    if (
                        attempt ==
                        max_attempts
                    ):
                        raise

                    time.sleep(delay)

        return wrapper

    return decorator