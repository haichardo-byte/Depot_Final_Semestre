"""validators.py — Validation pipeline pour ingestion IoT."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

from models import ValidationError


# =========================
# CLASSE DE BASE
# =========================
class Validator(ABC):
    @abstractmethod
    def validate(self, data: dict) -> List[ValidationError]:
        pass


# =========================
# REQUIRED FIELDS
# =========================
class RequiredFieldsValidator(Validator):
    def __init__(self, fields: List[str]):
        self.fields = fields

    def validate(self, data: dict) -> List[ValidationError]:
        errors = []

        for f in self.fields:
            if f not in data or data[f] is None or str(data[f]).strip() == "":
                errors.append(
                    ValidationError(
                        field=f,
                        code="MISSING_FIELD",
                        message=f"Le champ {f} est obligatoire"
                    )
                )

        return errors


# =========================
# RANGE VALIDATOR
# =========================
class RangeValidator(Validator):
    def __init__(self, field: str, min_val: float, max_val: float):
        self.field = field
        self.min_val = min_val
        self.max_val = max_val

    def validate(self, data: dict) -> List[ValidationError]:
        errors = []

        value = data.get(self.field)

        # champ absent → ignoré ici (géré par RequiredFieldsValidator)
        if value is None:
            return errors

        try:
            v = float(value)
        except (TypeError, ValueError):
            errors.append(
                ValidationError(
                    field=self.field,
                    code="TYPE_ERROR",
                    message=f"{self.field} doit être numérique"
                )
            )
            return errors

        if v < self.min_val or v > self.max_val:
            errors.append(
                ValidationError(
                    field=self.field,
                    code="OUT_OF_RANGE",
                    message=f"{self.field} hors plage [{self.min_val}, {self.max_val}]"
                )
            )

        return errors


# =========================
# CONSISTENCY VALIDATOR
# =========================
class ConsistencyValidator(Validator):
    def validate(self, data: dict) -> List[ValidationError]:
        errors = []

        pump_status = data.get("pump_status")
        irrigation = data.get("irrigation_l_min")

        if pump_status == "on":
            try:
                if irrigation is None or float(irrigation) <= 0:
                    errors.append(
                        ValidationError(
                            field="irrigation_l_min",
                            code="CONSISTENCY_ERROR",
                            message="Pump ON mais irrigation <= 0"
                        )
                    )
            except (TypeError, ValueError):
                errors.append(
                    ValidationError(
                        field="irrigation_l_min",
                        code="TYPE_ERROR",
                        message="irrigation_l_min invalide"
                    )
                )

        return errors


# =========================
# PIPELINE DE VALIDATION
# =========================
def run_validators(data: dict, validators: List[Validator]) -> List[ValidationError]:
    errors: List[ValidationError] = []

    for v in validators:
        errors.extend(v.validate(data))

    return errors