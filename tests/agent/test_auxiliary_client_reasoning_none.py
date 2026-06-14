"""Regression test for #invalid_request_error — string 'none' in extra_body.reasoning."""
import pytest

from agent.auxiliary_client import _build_call_kwargs


class TestExtraBodyReasoningSanitization:
    """YAML parses `reasoning: none` to the string "none".  The LLM API
    expects a dict or null, so the string value triggers a 400 with
    ``json: cannot unmarshal string into Go struct field ...reasoning``.
    _build_call_kwargs must strip string ``none`` / ``null`` / ``""``
    before the request reaches the wire.
    """

    @pytest.mark.parametrize("bad_value", ["none", "NONE", "Null", "null", ""])
    def test_strips_string_none_variants(self, bad_value):
        kwargs = _build_call_kwargs(
            provider="ollama-cloud",
            model="kimi-k2.6:latest",
            messages=[{"role": "user", "content": "hi"}],
            extra_body={"reasoning": bad_value, "foo": "bar"},
        )
        extra = kwargs.get("extra_body", {})
        assert "reasoning" not in extra, f"string {bad_value!r} should be stripped"
        assert extra.get("foo") == "bar", "other keys must survive"

    def test_preserves_dict_reasoning(self):
        kwargs = _build_call_kwargs(
            provider="ollama-cloud",
            model="kimi-k2.6:latest",
            messages=[{"role": "user", "content": "hi"}],
            extra_body={"reasoning": {"enabled": True, "effort": "medium"}, "foo": "bar"},
        )
        extra = kwargs.get("extra_body", {})
        assert extra.get("reasoning") == {"enabled": True, "effort": "medium"}
        assert extra.get("foo") == "bar"

    def test_preserves_missing_reasoning(self):
        kwargs = _build_call_kwargs(
            provider="ollama-cloud",
            model="kimi-k2.6:latest",
            messages=[{"role": "user", "content": "hi"}],
            extra_body={"foo": "bar"},
        )
        extra = kwargs.get("extra_body", {})
        assert "reasoning" not in extra
        assert extra.get("foo") == "bar"
