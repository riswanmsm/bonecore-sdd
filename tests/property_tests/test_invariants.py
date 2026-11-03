from hypothesis import given, strategies as st
import pytest

# Property 1: Reversible encoding invariant
@given(st.text(min_size=1, max_size=200))
def test_identity_roundtrip_invariant(payload):
    encoded = payload.encode("utf-8")
    assert encoded.decode("utf-8") == payload

# Property 2: Positive integer boundedness
@given(st.integers(min_value=0, max_value=1_000_000))
def test_bounded_positive_values(val):
    assert val >= 0
