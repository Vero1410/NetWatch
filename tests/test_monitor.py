from monitor import check_target


def test_unsupported_target_type():
    result = check_target("unknown", "example.com")
    assert result["is_up"] is False
    assert result["message"] == "Unsupported target type"


def test_website_check_returns_expected_shape():
    # Invalid local URL should fail gracefully instead of crashing.
    result = check_target("website", "http://127.0.0.1:1", timeout=1)
    assert set(result) == {"is_up", "latency_ms", "message"}
    assert isinstance(result["is_up"], bool)
    assert isinstance(result["message"], str)
