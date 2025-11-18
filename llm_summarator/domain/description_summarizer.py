from dataclasses import dataclass

@dataclass
class SummarizeResponse:
    summary_text: str

@dataclass
class SummarizeRequest:
    text: str
