from src.utils import format_log

def test_format_log():
    assert format_log("tes") == "[AUDIT] tes"