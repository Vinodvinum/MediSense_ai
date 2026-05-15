"""
Optional DeepSeek chat-completion client for the chatbot triage response.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

import requests

from src.config import (
    DEEPSEEK_API_KEY,
    DEEPSEEK_BASE_URL,
    DEEPSEEK_MODEL,
    DEEPSEEK_TIMEOUT,
)


class DeepSeekClient:
    """Small wrapper around DeepSeek's OpenAI-compatible chat endpoint."""

    def __init__(
        self,
        api_key: str = DEEPSEEK_API_KEY,
        base_url: str = DEEPSEEK_BASE_URL,
        model: str = DEEPSEEK_MODEL,
        timeout: int = DEEPSEEK_TIMEOUT,
    ):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    @property
    def is_configured(self) -> bool:
        """Return whether a DeepSeek API key is available."""
        return bool(self.api_key)

    def generate_triage_response(
        self,
        symptoms: List[str],
        predictions: List[Dict[str, Any]],
        emergency_level: str,
        severity: str,
        duration: str,
        extra_context: str,
    ) -> Dict[str, Optional[str]]:
        """Generate a concise, safety-first triage response."""
        if not self.is_configured:
            return {
                "content": None,
                "error": "DeepSeek API key is not configured.",
                "model": self.model,
            }

        top_predictions = [
            {
                "condition": item.get("disease"),
                "confidence": item.get("confidence"),
                "severity": item.get("severity"),
                "matched_terms": item.get("matched_terms", []),
            }
            for item in predictions[:5]
        ]

        messages = [
            {
                "role": "system",
                "content": (
                    "You are MediSense AI, a cautious medical triage assistant. "
                    "Do not provide a final diagnosis or medication dosage. "
                    "Use clear bullet points with these sections: Symptom summary, "
                    "Possible patterns, Red flags, What to do next, Questions to ask a doctor. "
                    "If emergency_level is moderate or severe, prioritize immediate care guidance."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Symptoms: {', '.join(symptoms) or 'none'}\n"
                    f"Duration: {duration}\n"
                    f"Patient-rated severity: {severity}\n"
                    f"Emergency level: {emergency_level}\n"
                    f"App predictions: {top_predictions}\n"
                    f"Other context from user: {extra_context or 'none'}"
                ),
            },
        ]

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.2,
            "max_tokens": 650,
            "stream": False,
        }

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            return {"content": content, "error": None, "model": self.model}
        except (KeyError, IndexError, ValueError) as exc:
            return {
                "content": None,
                "error": f"Unexpected DeepSeek response format: {exc}",
                "model": self.model,
            }
        except requests.RequestException as exc:
            return {
                "content": None,
                "error": f"DeepSeek request failed: {exc}",
                "model": self.model,
            }
