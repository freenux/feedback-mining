"""Data models for feedback analysis."""
from dataclasses import dataclass
from enum import Enum


class Category(Enum):
    FEATURE_REQUEST = "feature_request"
    PAIN_POINT = "pain_point"
    BUG = "bug"
    PRAISE = "praise"
    OTHER = "other"


class Severity(Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class AnalyzedFeedback:
    original_text: str
    source: str
    detected_language: str
    category: str
    severity: str
    sentiment: str
    feature_mentioned: list[str]
    user_intent: str
    english_summary: str
    
    @classmethod
    def from_dict(cls, data: dict) -> "AnalyzedFeedback":
        return cls(**data)
