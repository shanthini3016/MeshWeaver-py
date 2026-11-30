
import hmac
import hashlib
import logging

class TaskSecurityManager:
    """Signs and verifies P2P task payloads using HMAC-SHA256."""
    def __init__(self, secret_key: str = "meshweaver-secret-key"):
        self.secret_key = secret_key.encode("utf-8")

    def sign_payload(self, payload: bytes) -> str:
        signature = hmac.new(self.secret_key, payload, hashlib.sha256).hexdigest()
        return signature

    def verify_payload(self, payload: bytes, received_signature: str) -> bool:
        expected_signature = self.sign_payload(payload)
        is_valid = hmac.compare_digest(expected_signature, received_signature)
        if not is_valid:
            logging.warning("Security Alert: Invalid task signature detected!")
        return is_valid
