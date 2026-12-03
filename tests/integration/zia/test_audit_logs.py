"""
Copyright (c) 2023, Zscaler Inc.

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
"""

import time

import pytest

from tests.integration.zia.conftest import MockZIAClient


@pytest.fixture
def fs():
    yield


def _assert_apiresult(errors, label, returned):
    """
    Every audit_logs method is annotated `-> APIResult[dict]`, i.e.
    `(result, response, error)`. Assert that shape, and that a call which
    reports an error does not also claim a result.

    These invariants hold whatever the tenant answers, so the test stays
    meaningful against a cassette recorded on a tenant where the audit log
    export is unavailable.
    """
    if not isinstance(returned, tuple) or len(returned) != 3:
        errors.append(f"{label}: expected a (result, response, error) tuple, got {returned!r}")
        return None, None, None

    result, response, error = returned
    if error is not None and result is not None:
        errors.append(f"{label}: returned both a result and an error ({error!r})")
    return result, response, error


class TestAuditLogs:
    """
    Integration Tests for the Audit Logs API.
    """

    @pytest.mark.vcr()
    def test_audit_logs_operations(self, fs):
        client = MockZIAClient(fs)
        errors = []

        current_time_ms = int(time.time() * 1000)
        one_day_ago_ms = current_time_ms - (24 * 60 * 60 * 1000)

        try:
            # Step 1: Status of any existing audit log report request.
            try:
                _assert_apiresult(errors, "get_status", client.zia.audit_logs.get_status())
            except Exception as exc:
                errors.append(f"get_status raised instead of returning an error: {exc}")

            # Step 2: Request a report for the last 24 hours.
            #
            # This is one of the two methods whose URL used to carry a stray
            # double quote, so it was sent to /auditlogEntryReport%22.
            try:
                _assert_apiresult(
                    errors,
                    "create",
                    client.zia.audit_logs.create(
                        start_time=str(one_day_ago_ms),
                        end_time=str(current_time_ms),
                    ),
                )
            except Exception as exc:
                errors.append(f"create raised instead of returning an error: {exc}")

            # Step 3: Status again, after requesting the report.
            try:
                _assert_apiresult(errors, "get_status after create", client.zia.audit_logs.get_status())
            except Exception as exc:
                errors.append(f"get_status after create raised instead of returning an error: {exc}")

            # Step 4: Download the most recently created report.
            try:
                _assert_apiresult(errors, "get_report", client.zia.audit_logs.get_report())
            except Exception as exc:
                errors.append(f"get_report raised instead of returning an error: {exc}")

        finally:
            # Step 5: Always withdraw the export request, so a failure above
            # does not leave a report pending on the tenant.
            #
            # cancel() is the other method that carried the stray quote, and it
            # also used to read `response.status_code`, which does not exist on
            # ZscalerAPIResponse and raised AttributeError on success.
            try:
                _assert_apiresult(errors, "cancel", client.zia.audit_logs.cancel())
            except Exception as exc:
                errors.append(f"cancel raised instead of returning an error: {exc}")

        if errors:
            raise AssertionError(f"Integration Test Errors:\n{chr(10).join(errors)}")
