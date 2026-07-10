import pytest
from py.xml import html

REPORT_SUMMARY = []


def pytest_collection_modifyitems(session, config, items):
    for idx, item in enumerate(items, start=1):
        item.case_number = idx


def pytest_report_teststatus(report, config):
    if report.when == "call":
        report.description = getattr(report, "description", "")
        report.case_number = getattr(report, "case_number", "")
        report.test_verdict = report.outcome.capitalize()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        doc = item.function.__doc__ if hasattr(item, "function") else None
        rep.description = doc.strip() if doc else ""
        rep.case_number = getattr(item, "case_number", "")
        rep.test_verdict = rep.outcome.capitalize()
        REPORT_SUMMARY.append(
            {
                "case_number": rep.case_number,
                "name": item.name,
                "nodeid": item.nodeid,
                "verdict": rep.outcome.capitalize(),
            }
        )


def pytest_html_results_table_header(cells):
    cells.insert(0, html.th("Case ID"))
    cells.insert(2, html.th("Description"))
    cells.insert(3, html.th("Verdict"))


def pytest_html_results_table_row(report, cells):
    case_id = getattr(report, "case_number", "")
    case_cell = html.td(
        html.a(f"TC-{case_id}", id=f"case-{case_id}", href=f"#case-{case_id}")
    ) if case_id else html.td("")
    cells.insert(0, case_cell)

    description = getattr(report, "description", "")
    cells.insert(2, html.td(description or ""))

    verdict = getattr(report, "test_verdict", "")
    cells.insert(3, html.td(verdict or ""))


def pytest_html_results_summary(prefix, summary, postfix):
    if REPORT_SUMMARY:
        summary.append(html.h2("Test Case Summary"))
        table_header = html.tr(
            html.th("Case ID"),
            html.th("Test Name"),
            html.th("Verdict"),
        )
        table_rows = [
            html.tr(
                html.td(html.a(f"TC-{entry['case_number']}", href=f"#case-{entry['case_number']}")),
                html.td(entry["name"]),
                html.td(entry["verdict"]),
            )
            for entry in REPORT_SUMMARY
        ]
        summary.append(html.table(table_header, *table_rows, border="1", cellpadding="4"))
