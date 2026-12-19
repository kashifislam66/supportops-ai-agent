import functools
import logging
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar

logger = logging.getLogger(__name__)

P = ParamSpec("P")
R = TypeVar("R")


def timed(func: Callable[P, R]) -> Callable[P, R]:
    """Function ke execution time ko milliseconds mein log karta hai."""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            logger.debug("%s took %.2f ms", func.__qualname__, elapsed_ms)

    return wrapper


def retry(
    times: int,
    delay: float = 1.0,
    backoff: float = 2.0,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Function ko nakam hone par 'times' baar tak dobara chalata hai."""
    if times < 1:
        raise ValueError("times kam az kam 1 hona chahiye")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            current_delay = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    logger.warning(
                        "Attempt %d/%d failed for %s",
                        attempt,
                        times,
                        func.__qualname__,
                    )
                    if attempt < times:
                        logger.info("Retrying in %.2f seconds...", current_delay)
                        time.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error("All %d attempts failed for %s", times, func.__qualname__)
                        raise
                    if attempt == times:
                        raise
            raise RuntimeError("Unreachable")  # Type checker ke liye

        return wrapper

    return decorator