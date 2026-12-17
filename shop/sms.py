"""SMS client.

Rules:
- The API key comes from the SMS_API_KEY environment variable.
- Marketing messages must NOT be sent to customers with sms_opt_out = 1.
- Use send_bulk() for many messages. The provider allows up to 100 numbers per call.
"""
import logging
import os

import requests

logger = logging.getLogger(__name__)

API_URL = "https://api.sms-provider.example/v1/send"


class SmsClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ["SMS_API_KEY"]

    def send(self, phone, text):
        return self.send_bulk([(phone, text)])

    def send_bulk(self, messages):
        """messages: list of (phone, text). Max 100 per call."""
        if len(messages) > 100:
            raise ValueError("max 100 messages per call")
        payload = [{"to": phone, "text": text} for phone, text in messages]
        resp = requests.post(
            API_URL,
            json={"messages": payload},
            headers={"Authorization": f"Bearer {self.api_key}"},
            timeout=10,
        )
        resp.raise_for_status()
        logger.info("sent %d sms", len(messages))
        return resp.json()
