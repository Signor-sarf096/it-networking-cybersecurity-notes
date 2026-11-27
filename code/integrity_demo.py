#!/usr/bin/env python3
"""Demonstrate integrity digests and HMAC with non-secret sample values."""
import hashlib
import hmac


def main() -> None:
    message = b"Learning labs should use sample data, never real credentials."
    sample_key = b"PUBLIC-DEMO-KEY-DO-NOT-REUSE"
    digest = hashlib.sha256(message).hexdigest()
    tag = hmac.new(sample_key, message, hashlib.sha256).hexdigest()
    print("Message:", message.decode("utf-8"))
    print("SHA-256:", digest)
    print("HMAC-SHA-256:", tag)
    expected = hmac.new(sample_key, message, hashlib.sha256).hexdigest()
    print("HMAC verifies:", hmac.compare_digest(tag, expected))
    print("The sample key is public and deliberately insecure; use reviewed key management in real systems.")


if __name__ == "__main__":
    main()
