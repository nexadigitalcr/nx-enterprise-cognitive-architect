from __future__ import annotations

import hashlib
import json
import re
from copy import deepcopy
from typing import Any


class ModelValidationError(ValueError):
    """Raised when canonical input violates the company-model contract."""


_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_REQUIRED_TOP_LEVEL = {
    "schema_version",
    "company",
    "stakeholders",
    "documents",
    "processes",
    "capabilities",
    "governance",
}


def _require_mapping(value: Any, path: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ModelValidationError(f"{path} must be an object")
    return value


def _require_list(value: Any, path: str) -> list[Any]:
    if not isinstance(value, list):
        raise ModelValidationError(f"{path} must be an array")
    return value


def _require_text(mapping: dict[str, Any], key: str, path: str) -> str:
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ModelValidationError(f"{path}.{key} is required")
    return value.strip()


def validate_company_model(data: dict[str, Any]) -> dict[str, Any]:
    model = deepcopy(_require_mapping(data, "$"))
    missing = sorted(_REQUIRED_TOP_LEVEL - model.keys())
    if missing:
        raise ModelValidationError(f"missing top-level fields: {', '.join(missing)}")
    if model["schema_version"] != "1.0":
        raise ModelValidationError("schema_version must be 1.0")

    company = _require_mapping(model["company"], "$.company")
    company_id = _require_text(company, "id", "$.company")
    if not _ID_PATTERN.fullmatch(company_id):
        raise ModelValidationError("$.company.id must use lowercase kebab-case")
    _require_text(company, "official_name", "$.company")
    _require_text(company, "industry", "$.company")
    _require_list(company.get("markets"), "$.company.markets")

    for field in ("stakeholders", "documents", "processes", "capabilities"):
        _require_list(model[field], f"$.{field}")
    _require_mapping(model["governance"], "$.governance")

    seen: set[str] = set()
    for collection in ("stakeholders", "documents", "processes", "capabilities"):
        for index, item in enumerate(model[collection]):
            obj = _require_mapping(item, f"$.{collection}[{index}]")
            item_id = _require_text(obj, "id", f"$.{collection}[{index}]")
            if item_id in seen:
                raise ModelValidationError(f"duplicate id: {item_id}")
            seen.add(item_id)
    return model


def canonical_json(data: dict[str, Any]) -> str:
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def canonical_digest(data: dict[str, Any]) -> str:
    validated = validate_company_model(data)
    return hashlib.sha256(canonical_json(validated).encode("utf-8")).hexdigest()
