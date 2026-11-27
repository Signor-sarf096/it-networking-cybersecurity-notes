# Cryptography field notes and exercises

## 1. Pick the primitive by the needed property

| Need | Typical primitive | Does not automatically provide |
|---|---|---|
| Detect accidental/change-only mismatch | cryptographic hash | identity or authenticity |
| Authenticate a message under shared secret | HMAC | public verifiability |
| Confidentiality + integrity for data | AEAD | safe key storage/distribution |
| Publicly verifiable author/integrity | digital signature | confidentiality |
| Password storage | password KDF with salt/work factor | recovery of forgotten passwords |
| Secure channel | TLS/SSH/VPN protocol | trustworthy endpoint or safe app logic |

## 2. Entropy and random values
Security depends on unpredictability when a protocol requires secrets/nonces. Use operating-system CSPRNG or vetted library routines. A timestamp, username, MAC address, or ordinary pseudorandom generator is not a cryptographic secret. Do not create key material from a small human-selected password without a proper KDF and protocol design.

## 3. Modes, nonces, and authentication
A block cipher transforms fixed-size blocks; a mode safely handles messages. AEAD modes authenticate ciphertext and optionally AAD. Nonce uniqueness requirements depend on the chosen algorithm and key. Never copy a nonce recipe across algorithms; follow the library's documented API. Authentication should be checked before plaintext is trusted or used.

## 4. Public-key trust and certificates
A signature proves a key signed bytes under assumptions about key custody and validation. A certificate authority asserts an identity/key binding. The client still validates trust chain, requested hostname, usage, time, and policy. Revocation/status mechanisms and trust stores have operational limits; record which policy your application relies on.

## 5. TLS debugging flow
Check DNS result → destination/route → system clock → SNI/hostname → chain/issuer → expiry → proxy inspection → supported protocol/cipher → server configuration. Capture metadata where authorized; application records are encrypted. Do not turn off verification to make a demo “work.”

## 6. Key inventory
| Key ID (not key) | Owner | Purpose/algorithm | Storage boundary | Created/expires | Rotation/revoke contact | Backup/recovery |
|---|---|---|---|---|---|---|

Never put private keys, API tokens, recovery codes, or production certificates with private material in this table or repository.

## 7. Exercises
- Compare hash of two sample files; explain what a match suggests and cannot prove.
- Change message content and observe HMAC verification fail.
- Draw how a browser validates a certificate chain; mark which key is private and which is public.
- Review a mock deployment checklist and flag hard-coded secret, missing rotation, disabled TLS check, and nonce reuse.
- Explain why encryption without authorization can still expose data to the wrong logged-in account.
