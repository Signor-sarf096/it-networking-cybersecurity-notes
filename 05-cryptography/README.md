# 05 · Cryptography and trust

Cryptography is a set of analyzed tools. Secure systems also need correct protocols, implementations, identities, and key handling. Use reviewed libraries and standard protocols; never invent a cipher or reuse a nonce because an example appears to work.

![Simplified TLS connection setup](../assets/tls-handshake.svg)

## 1. Goals and vocabulary
- **Encryption/decryption:** keyed transformation to conceal/recover plaintext.
- **Hash:** maps practical-length input to fixed digest; secure designs resist preimages/collisions. Hashing is not reversible encryption.
- **MAC:** secret-key authentication of message integrity.
- **Digital signature:** private-key signing and public-key verification; signatures do not automatically encrypt data.
- **Encoding:** Base64/UTF-8/hex changes representation; it does not provide secrecy.
- **Salt:** unique random value used with password hashing to prevent equal passwords producing equal stored outputs.
- **KDF/password hash:** deliberately costly derivation for password storage; do not store passwords as raw or fast SHA-256 alone.

## 2. Hashes and integrity
A digest helps compare files and forms constructions. Matching strong digests is strong evidence files match, but a hash alone does not identify who supplied it. An attacker able to replace both file and checksum defeats unauthenticated checksum distribution.

Password storage needs a dedicated scheme with per-record salts and reviewed work factors (e.g., Argon2id, scrypt, bcrypt, PBKDF2 under policy). Never log raw passwords.

## 3. Symmetric encryption
Same secret key or related key material protects bulk data efficiently. Endpoints need a secure key-establishment and storage plan. Authenticated encryption (AEAD) combines confidentiality and integrity; nonces/IVs must meet exact algorithm requirements. Reuse can catastrophically expose data in some modes. AAD authenticates metadata without encrypting it. Prefer reviewed AEAD APIs with safe defaults.

## 4. Public-key cryptography
A key pair has a secret private key and shareable public key. Public-key techniques support signatures, authentication, key agreement. Protocols typically combine authenticated key agreement with fast symmetric encryption for bulk data.
- Encrypt to recipient public key → confidentiality for its private-key holder.
- Sign with sender private key → verify using sender public key.
- Key agreement → derive shared secret without sending that secret.

## 5. TLS and certificates
A client connects to a hostname. TLS negotiates parameters, validates certificate chain and hostname against trust roots, proves key possession, derives traffic keys, then protects application bytes. Exact handshake messages vary by version and cipher suite.

A certificate binds identity (such as DNS name) to a public key for a period/use under a CA signature. Validate chain, name, time, constraints, usage, revocation/status per policy. A valid certificate does not prove the website is honest; it validates identity/key under a trust model. Never fix certificate errors by disabling validation; check hostname, clock, chain, proxy, expiry, server configuration.

## 6. PKI and key lifecycle
1. Generate with cryptographically secure randomness.
2. Register/distribute public key or certificate with identity checks.
3. Store private keys with controls and backup/recovery design.
4. Use keys only for intended purpose; separate signing/encryption/service keys.
5. Rotate or revoke on schedule/incident.
6. Destroy when retired; account for backups and replicas.

Track owner, inventory, roles, compromise response, audit, algorithm migration, and availability. See [NIST SP 800-57](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final).

## 7. Frequent mistakes
Homemade encryption; obsolete algorithms; nonce reuse; weak randomness; hard-coded secrets; hash mistaken for encryption; Base64 mistaken for protection; fast general hash used for passwords; certificate validated without hostname/chain; keys never rotated; encryption used without access control, backups, endpoint security.

## Local integrity lab
Run `python code/integrity_demo.py`. Change one input and observe digest change. Explain why HMAC needs the key. The sample key is public and must never be used for real security.

## Recall
What does a plain hash not prove? Why sign with private but verify with public? How is certificate trust different from trusting site content? Why does key lifecycle matter if algorithms are strong?
