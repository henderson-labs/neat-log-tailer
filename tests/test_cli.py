from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_40ea0d():
    raw = [" pulse ", "orbit\n", "  ", "delta"]
    assert process_data(raw) == ["pulse", "orbit", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
