"""
Ensures list_* functions pass their model as ``response_type`` to ``execute()``
so that ``response.next()`` returns model instances on every page, not only
the first (reported against ``zia.locations.list_locations``).
"""

import ast
import importlib
import json
import pathlib
from unittest.mock import Mock

import pytest

from zscaler.oneapi_response import ZscalerAPIResponse

ZSCALER_PKG = pathlib.Path(__file__).resolve().parents[2] / "zscaler"

# Products whose list endpoints paginate through ZscalerAPIResponse.next()
# and build page 1 one item at a time.
PAGINATED_PRODUCTS = ("zia", "zpa", "zcc", "zcell", "ztb", "zid")


class _FakeExecutor:
    """Minimal RequestExecutor stand-in that serves two pages."""

    def __init__(self, service_type, first_page, second_page):
        self._service_type = service_type
        self._first_page = first_page
        self._second_page = second_page
        self.response_types = []

    def create_request(self, method, url, body=None, headers=None, params=None, **kwargs):
        return {
            "method": method,
            "url": url,
            "headers": headers or {},
            "params": dict(params or {}),
            "service_type": self._service_type,
        }, None

    def execute(self, request, response_type=None, return_raw_response=False):
        self.response_types.append(response_type)
        res_details = Mock()
        res_details.headers = {"Content-Type": "application/json"}
        res_details.status_code = 200
        return (
            ZscalerAPIResponse(
                request_executor=self,
                req=request,
                service_type=request["service_type"],
                res_details=res_details,
                response_body=json.dumps(self._first_page),
                data_type=response_type,
            ),
            None,
        )

    def fire_request(self, req):
        return None, None, json.dumps(self._second_page), None


ZPA_CONFIG = {"client": {"customerId": "123"}}
ZCELL_CONFIG = {"client": {"zcellCustomerId": "456"}}

CASES = [
    pytest.param(
        "zscaler.zia.locations",
        "LocationsAPI",
        None,
        "list_locations",
        {"query_params": {"page": 1, "page_size": 2}},
        "zia",
        [{"id": 1, "name": "loc-1"}, {"id": 2, "name": "loc-2"}],
        [{"id": 3, "name": "loc-3"}],
        "LocationManagement",
        id="zia-list_locations",
    ),
    pytest.param(
        "zscaler.zpa.cbi_banner",
        "CBIBannerAPI",
        ZPA_CONFIG,
        "list_cbi_banners",
        {},
        "zpa",
        {"list": [{"id": "1", "name": "banner-1"}], "totalPages": 2, "totalCount": 2},
        {"list": [{"id": "2", "name": "banner-2"}], "totalPages": 2, "totalCount": 2},
        "CBIBanner",
        id="zpa-list_cbi_banners",
    ),
    pytest.param(
        "zscaler.zcc.forwarding_profile",
        "ForwardingProfileAPI",
        None,
        "list_by_company",
        {"query_params": {"page": 1, "page_size": 1}},
        "zcc",
        [{"id": "1", "name": "profile-1"}],
        [{"id": "2", "name": "profile-2"}],
        "ForwardingProfile",
        id="zcc-forwarding_profile-list_by_company",
    ),
    pytest.param(
        "zscaler.ztb.alarms",
        "AlarmsAPI",
        None,
        "list_alarms",
        {},
        "ztb",
        {"result": [{"id": "1"}]},
        {"result": [{"id": "2"}]},
        "Alarms",
        id="ztb-list_alarms",
    ),
    pytest.param(
        "zscaler.zcell.anomaly_policy",
        "AnomalyPolicyAPI",
        ZCELL_CONFIG,
        "list_anomaly_policy",
        {},
        "zcell",
        {"content": [{"id": "1", "name": "policy-1"}], "totalPages": 2, "totalElements": 2},
        {"content": [{"id": "2", "name": "policy-2"}], "totalPages": 2, "totalElements": 2},
        "AnomalyPolicy",
        id="zcell-list_anomaly_policy",
    ),
]


@pytest.mark.parametrize(
    "module_path, class_name, config, method, kwargs, service_type, first_page, second_page, model_name",
    CASES,
)
def test_next_returns_model_instances(
    module_path, class_name, config, method, kwargs, service_type, first_page, second_page, model_name
):
    module = importlib.import_module(module_path)
    model = getattr(module, model_name)
    executor = _FakeExecutor(service_type, first_page, second_page)
    api_cls = getattr(module, class_name)
    api = api_cls(executor, config) if config is not None else api_cls(executor)

    results, response, error = getattr(api, method)(**kwargs)

    assert error is None
    assert executor.response_types == [model]
    assert results and all(isinstance(item, model) for item in results)

    assert response.has_next() is True
    next_results, _, next_error = response.next()

    assert next_error is None
    assert next_results and all(isinstance(item, model) for item in next_results)


def _per_item_models(func_node, response_accessor):
    """Model names built as ``Model(self.form_response_body(<loop var>))`` over ``response.<accessor>()``."""
    loop_vars = set()
    for node in ast.walk(func_node):
        iters = []
        if isinstance(node, ast.For):
            iters.append((node.target, node.iter))
        elif isinstance(node, (ast.ListComp, ast.GeneratorExp)):
            iters.extend((gen.target, gen.iter) for gen in node.generators)
        for target, it in iters:
            if (
                isinstance(target, ast.Name)
                and isinstance(it, ast.Call)
                and isinstance(it.func, ast.Attribute)
                and it.func.attr == response_accessor
                and isinstance(it.func.value, ast.Name)
                and it.func.value.id == "response"
            ):
                loop_vars.add(target.id)

    models = set()
    for node in ast.walk(func_node):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.args):
            continue
        arg = node.args[0]
        if (
            isinstance(arg, ast.Call)
            and isinstance(arg.func, ast.Attribute)
            and arg.func.attr == "form_response_body"
            and arg.args
            and isinstance(arg.args[0], ast.Name)
            and arg.args[0].id in loop_vars
        ):
            models.add(node.func.id)
    return models


def _execute_calls(func_node):
    calls = []
    for node in ast.walk(func_node):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "execute"
            and isinstance(node.func.value, ast.Attribute)
            and node.func.value.attr == "_request_executor"
        ):
            calls.append(node)
    return calls


def _untyped_per_item_list_functions():
    offenders = []
    for product in PAGINATED_PRODUCTS:
        for path in sorted((ZSCALER_PKG / product).glob("*.py")):
            tree = ast.parse(path.read_text())
            for node in ast.walk(tree):
                if not (isinstance(node, ast.FunctionDef) and node.name.startswith("list_")):
                    continue
                if not _per_item_models(node, "get_results"):
                    continue
                for call in _execute_calls(node):
                    typed = len(call.args) > 1 or any(kw.arg == "response_type" for kw in call.keywords)
                    raw = any(kw.arg == "return_raw_response" for kw in call.keywords)
                    if not typed and not raw:
                        offenders.append(f"{path.relative_to(ZSCALER_PKG.parent)}:{node.lineno} {node.name}")
    return offenders


def test_paginated_list_functions_pass_response_type():
    offenders = _untyped_per_item_list_functions()
    assert not offenders, (
        "These list_* functions wrap page 1 in a model but call execute() without "
        "response_type, so response.next() returns raw dicts on later pages:\n  " + "\n  ".join(offenders)
    )
