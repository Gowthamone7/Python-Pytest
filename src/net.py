import time
import urllib.error
import urllib.request


class FetchFailed(Exception):
    pass


def _get(url: str, timeout: float = 5.0) -> bytes:
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return resp.read()


def fetch_with_retry(
    url: str,
    attempts: int = 3,
    backoff: float = 2.0
) -> bytes:
    """Fetch url, retrying on URLError with exponential backoff.

    Sleeps backoff * (2 ** (n - 1)) seconds before retry n.
    Raises FetchFailed after the final attempt fails.
    """

    last: Exception | None = None

    for n in range(1, attempts + 1):
        try:
            return _get(url)

        except urllib.error.URLError as exc:
            last = exc

            if n < attempts:
                time.sleep(backoff * (2 ** (n - 1)))

    raise FetchFailed(
        f"giving up on {url} after {attempts} attempts"
    ) from last