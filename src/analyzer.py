"""Feedback analyzer using GPT-4."""
import json
import openai

SYSTEM_PROMPT = """You are a product feedback analyst for a reading app with global users.

Analyze user feedback and extract structured insights. The feedback can be in ANY language - analyze it directly without translation.

For each feedback, output a JSON object with:
- detected_language: ISO 639-1 code (e.g., "en", "zh", "ja", "ko", "es")
- category: one of "feature_request", "pain_point", "bug", "praise", "other"
- severity: "high", "medium", "low" (high = app crash/data loss/unusable, medium = annoying but usable, low = minor)
- sentiment: "positive", "negative", "neutral"
- feature_mentioned: list of app features mentioned (in English, e.g., ["reading mode", "bookshelf", "sync"])
- user_intent: what the user wants (in English, one sentence)
- english_summary: brief summary in English for aggregation

Be especially attentive to:
- Slang and informal expressions in each language
- Implicit complaints (e.g., "I wish..." often means a pain point)
- Technical issues that indicate bugs vs. feature gaps"""

USER_PROMPT_TEMPLATE = """Analyze this user feedback:

"{feedback}"

Source: {source}

Respond with ONLY valid JSON, no markdown."""


class FeedbackAnalyzer:
    def __init__(self, model_id: str = None, api_key: str = None):
        import os
        import httpx
        self.model_id = model_id or os.getenv("OPENAI_MODEL", "gpt-4")
        api_key = api_key or os.getenv("OPENAI_API_KEY")
        
        proxy = os.getenv("HTTP_PROXY")
        if proxy:
            http_client = httpx.Client(proxy=proxy)
            self.client = openai.OpenAI(api_key=api_key, http_client=http_client)
        else:
            self.client = openai.OpenAI(api_key=api_key)
    
    def analyze(self, feedback: str, source: str = "unknown") -> dict:
        """Analyze a single feedback and return structured result."""
        response = self.client.chat.completions.create(
            model=self.model_id,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": USER_PROMPT_TEMPLATE.format(feedback=feedback, source=source)}
            ],
            max_tokens=1024
        )
        result_text = response.choices[0].message.content
        return json.loads(result_text)
    
    def analyze_batch(self, feedbacks: list[dict]) -> list[dict]:
        """Analyze multiple feedbacks. Each item: {"text": "...", "source": "..."}"""
        results = []
        for item in feedbacks:
            result = self.analyze(item["text"], item.get("source", "unknown"))
            result["original_text"] = item["text"]
            result["source"] = item.get("source", "unknown")
            results.append(result)
        return results
