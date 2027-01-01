import urllib.error

import pytest

from src import net


# Fixture to record sleep durations without real waiting

@pytest.fixture
def sleeps(monkeypatch):
    recorded: list[float] = []

    monkeypatch.setattr(net.time, "sleep", recorded.append)

    return recorded


# Helper function to simulate network responses

def _failing_then(*results):
    calls = {"n": 0}

    def fake_get(url, timeout=5.0):
        calls["n"] += 1

        outcome = results[calls["n"] - 1]

        if isinstance(outcome, Exception):
            raise outcome

        return outcome

    fake_get.calls = calls

    return fake_get


# Test 1: Successful first attempt

def test_success_on_first_attempt_returns_payload(
    monkeypatch, sleeps
):
    fake = _failing_then(b"payload")

    monkeypatch.setattr(net, "_get", fake)

    assert net.fetch_with_retry(
        "https://example.test/x"
    ) == b"payload"

    assert fake.calls["n"] == 1
    assert sleeps == []


# Test 2: Temporary failure followed by success

def test_transient_failure_then_success(monkeypatch, sleeps):
    fake = _failing_then(
        urllib.error.URLError("reset"),
        b"payload"
    )

    monkeypatch.setattr(net, "_get", fake)

    assert net.fetch_with_retry(
        "https://example.test/x"
    ) == b"payload"

    assert fake.calls["n"] == 2
    assert sleeps == [2.0]


# Test 3: All attempts fail

def test_all_attempts_failing_raises_fetch_failed(
    monkeypatch, sleeps
):
    fake = _failing_then(
        *[urllib.error.URLError("down")] * 3
    )

    monkeypatch.setattr(net, "_get", fake)

    with pytest.raises(
        net.FetchFailed,
        match="after 3 attempts"
    ):
        net.fetch_with_retry("https://example.test/x")

    assert fake.calls["n"] == 3
    assert sleeps == [2.0, 4.0]


# Test 4: Verify exponential backoff

def test_backoff_is_exponential(monkeypatch, sleeps):
    fake = _failing_then(
        *[urllib.error.URLError("down")] * 4
    )

    monkeypatch.setattr(net, "_get", fake)

    with pytest.raises(net.FetchFailed):
        net.fetch_with_retry(
            "https://example.test/x",
            attempts=4,
            backoff=2.0
        )

    assert fake.calls["n"] == 4
    assert sleeps == [2.0, 4.0, 8.0]


# Test 5: No sleeping after the final attempt

def test_no_sleep_is_requested_after_the_final_attempt(
    monkeypatch, sleeps
):
    fake = _failing_then(
        *[urllib.error.URLError("down")] * 2
    )

    monkeypatch.setattr(net, "_get", fake)

    with pytest.raises(net.FetchFailed):
        net.fetch_with_retry(
            "https://example.test/x",
            attempts=2
        )

    assert fake.calls["n"] == 2
    assert sleeps == [2.0]


# Test 6: Verify exception chaining

def test_the_original_error_is_chained(monkeypatch, sleeps):
    fake = _failing_then(
        urllib.error.URLError("dns")
    )

    monkeypatch.setattr(net, "_get", fake)

    with pytest.raises(net.FetchFailed) as excinfo:
        net.fetch_with_retry(
            "https://example.test/x",
            attempts=1
        )

    assert isinstance(
        excinfo.value.__cause__,
        urllib.error.URLError
    )

    assert fake.calls["n"] == 1
    assert sleeps == []