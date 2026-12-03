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

from unittest.mock import Mock, patch

import pytest

from zscaler.zia.audit_logs import AuditLogsAPI

BASE = "/zia/api/v1/auditlogEntryReport"


@pytest.fixture(autouse=True)
def _no_sleep():
    """create() sleeps for 2s after a successful POST; never do that in a unit test."""
    with patch("zscaler.zia.audit_logs.time.sleep"):
        yield


def _executor(create_error=None, execute_error=None, body=None):
    """Mock RequestExecutor matching the shape used by tests/unit/test_apiresult_tuples.py."""
    executor = Mock()
    executor.create_request.return_value = (None if create_error else {}, create_error)
    response = Mock()
    response.get_body.return_value = body
    response.get_status.return_value = 200
    executor.execute.return_value = (response, execute_error)
    return executor, response


def _requested_url(executor):
    """The api_url positional argument the service handed to create_request."""
    return executor.create_request.call_args[0][1]


def _requested_method(executor):
    return executor.create_request.call_args[0][0]


class TestAuditLogsURL:
    """
    The endpoint each method builds.

    create() and cancel() used to build their URL from an f-string that ended
    with a stray double quote (`/auditlogEntryReport"`). format_url() only
    joins and strips lines, so the quote survived into the path and requests
    percent-encoded it, sending POST and DELETE to
    `/zia/api/v1/auditlogEntryReport%22`.
    """

    @pytest.mark.parametrize(
        "method, args, expected_http_method, expected_url",
        [
            ("get_status", (), "GET", BASE),
            ("create", ("1627221600000", "1627271676622"), "POST", BASE),
            ("cancel", (), "DELETE", BASE),
            ("get_report", (), "GET", f"{BASE}/download"),
        ],
        ids=["get_status", "create", "cancel", "get_report"],
    )
    def test_builds_clean_url(self, method, args, expected_http_method, expected_url):
        executor, _ = _executor(body={})

        getattr(AuditLogsAPI(executor), method)(*args)

        assert _requested_url(executor) == expected_url
        assert _requested_method(executor) == expected_http_method

    @pytest.mark.parametrize(
        "method, args",
        [
            ("get_status", ()),
            ("create", ("1627221600000", "1627271676622")),
            ("cancel", ()),
            ("get_report", ()),
        ],
        ids=["get_status", "create", "cancel", "get_report"],
    )
    def test_url_has_no_stray_quote(self, method, args):
        executor, _ = _executor(body={})

        getattr(AuditLogsAPI(executor), method)(*args)

        url = _requested_url(executor)
        assert '"' not in url
        assert "%22" not in url
        assert url.rstrip("/") == url


class TestAuditLogsPayload:
    """create() must send the time range the caller asked for."""

    def test_create_sends_start_and_end_time(self):
        executor, _ = _executor(body={})

        AuditLogsAPI(executor).create(start_time="1627221600000", end_time="1627271676622")

        payload = executor.create_request.call_args[0][2]
        assert payload == {"startTime": "1627221600000", "endTime": "1627271676622"}

    @pytest.mark.parametrize(
        "method, args",
        [("get_status", ()), ("cancel", ()), ("get_report", ())],
        ids=["get_status", "cancel", "get_report"],
    )
    def test_read_and_cancel_send_no_payload(self, method, args):
        executor, _ = _executor(body={})

        getattr(AuditLogsAPI(executor), method)(*args)

        assert executor.create_request.call_args[0][2] == {}


# (method, args, expected success result factory)
METHODS = [
    ("get_status", (), lambda body: body),
    ("create", ("1627221600000", "1627271676622"), lambda body: body),
    ("cancel", (), lambda body: None),
    ("get_report", (), lambda body: body),
]
IDS = [method for method, _, _ in METHODS]


class TestAuditLogsAPIResultTuple:
    """
    Every method is annotated `-> APIResult[dict]`, i.e.
    `(result, response, error)`. All four used to return a bare value on
    success and a bare `None` on failure, so a failing call could not be told
    apart from a successful empty one and unpacking raised
    `TypeError: cannot unpack non-sequence NoneType object`.
    """

    @pytest.mark.parametrize("method, args, expected", METHODS, ids=IDS)
    def test_success_returns_result_response_none(self, method, args, expected):
        body = {"status": "EXECUTING", "statusId": "7e3a108d"}
        executor, response = _executor(body=body)

        assert getattr(AuditLogsAPI(executor), method)(*args) == (expected(body), response, None)

    @pytest.mark.parametrize("method, args, expected", METHODS, ids=IDS)
    def test_create_request_error_returns_none_none_error(self, method, args, expected):
        error = Exception("create failed")
        executor, _ = _executor(create_error=error)

        assert getattr(AuditLogsAPI(executor), method)(*args) == (None, None, error)

    @pytest.mark.parametrize("method, args, expected", METHODS, ids=IDS)
    def test_execute_error_returns_none_response_error(self, method, args, expected):
        error = Exception("execute failed")
        executor, response = _executor(execute_error=error)

        assert getattr(AuditLogsAPI(executor), method)(*args) == (None, response, error)

    @pytest.mark.parametrize("method, args, expected", METHODS, ids=IDS)
    def test_every_path_returns_a_three_tuple(self, method, args, expected):
        for executor, _ in (
            _executor(body={}),
            _executor(create_error=Exception("create")),
            _executor(execute_error=Exception("execute")),
        ):
            result = getattr(AuditLogsAPI(executor), method)(*args)

            assert isinstance(result, tuple)
            assert len(result) == 3


class TestAuditLogsCancel:
    """
    cancel() returned `response.status_code`, but ZscalerAPIResponse exposes
    `get_status()` and has no `status_code` attribute, so a successful cancel
    raised AttributeError even once the URL was corrected.
    """

    def test_cancel_does_not_touch_status_code(self):
        executor = Mock()
        executor.create_request.return_value = ({}, None)
        # spec= makes any access to an undeclared attribute raise AttributeError.
        response = Mock(spec=["get_body", "get_status", "get_headers"])
        response.get_status.return_value = 204
        executor.execute.return_value = (response, None)

        result, resp, error = AuditLogsAPI(executor).cancel()

        assert (result, error) == (None, None)
        assert resp is response
        assert resp.get_status() == 204
