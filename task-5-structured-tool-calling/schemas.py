"""Strict input validation for every tool."""
from pydantic import BaseModel, ConfigDict, Field


class StrictInput(BaseModel):
    # strict: "5" or "five" is rejected for numbers. forbid: unknown fields are rejected.
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False,
                              str_strip_whitespace=True)


class DowntimeInput(StrictInput):
    hours: float = Field(ge=0, le=8760, description="Hours of equipment downtime")
    cost_per_hour: float = Field(ge=0, description="Cost per hour in rupees")


class RepairCostInput(StrictInput):
    parts_cost: float = Field(ge=0, description="Cost of parts in rupees")
    labor_cost: float = Field(ge=0, description="Labour cost in rupees")


class SummaryInput(StrictInput):
    report_text: str = Field(min_length=20, max_length=5000, description="Maintenance report text")
    max_sentences: int = Field(default=3, ge=1, le=5, description="Optional summary length")
