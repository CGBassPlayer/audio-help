from junit_summary import summarize

REPORT = """<testsuites><testsuite tests="4" failures="1" errors="1" skipped="1" time="12.34">
<testcase classname="tests.e2e.test_a" name="test_ok"/>
<testcase classname="tests.e2e.test_a" name="test_bad[x|y]"><failure message="assert &lt;b&gt; == 2">trace</failure></testcase>
<testcase classname="tests.e2e.test_b" name="test_broken"><error message="fixture died">trace</error></testcase>
<testcase classname="tests.e2e.test_b" name="test_later"><skipped message="no"/></testcase>
</testsuite></testsuites>"""


def test_summary_counts_files_and_failures(tmp_path):
    (tmp_path / "chromium.xml").write_text(REPORT)
    text = summarize([tmp_path / "chromium.xml"])
    assert "| ❌ chromium | 1 | 2 | 1 | 12.3s |" in text
    assert "| test_a | 1 | 1 | 0 |" in text
    assert "| test_b | 0 | 1 | 1 |" in text
    assert "test_a::test_bad[x|y]" in text
    assert "assert &lt;b&gt; == 2" in text and "fixture died" in text
    assert "test_a::test_ok" not in text


def test_summary_reports_a_run_with_no_results(tmp_path):
    text = summarize([tmp_path / "webkit.xml"])
    assert "| ❌ webkit | no results |" in text


def test_summary_marks_a_clean_run(tmp_path):
    (tmp_path / "webkit.xml").write_text('<testsuite tests="1" failures="0" errors="0" skipped="0" time="1"><testcase classname="test_a" name="test_ok"/></testsuite>')
    text = summarize([tmp_path / "webkit.xml"])
    assert "| ✅ webkit | 1 | 0 | 0 | 1.0s |" in text
    assert "Failures" not in text
