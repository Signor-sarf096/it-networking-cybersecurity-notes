# IT, Networking & Cybersecurity Learning Library

A practical, linked study system for understanding computers from components through routed networks, security controls, cryptography, and local AI/RAG. These original notes and labs are a learning companion; certification objectives are linked, not copied. Vendor objectives are the authoritative exam checklist.

> **Study loop:** read a small concept → draw it → configure or calculate it → observe a failure → troubleshoot from evidence → explain it without notes → revisit it later.

![A packet's path through a small network](assets/network-path.svg)

## Start here

1. [Learning map](ROADMAP.md) — nested route through the subjects.
2. [Progress tracker](PROGRESS.md) — record topics, labs, and reviews.
3. [Foundations](00-foundations/README.md) — binary, units, electricity, components, operating systems, troubleshooting.
4. [A+](01-a-plus/README.md) — hardware, mobile devices, networking, operating systems, security, support procedures.
5. [Network+](02-network-plus/README.md) — protocols, addressing, switching, routing, operations, security, troubleshooting.
6. [CCNA](03-ccna/README.md) — IOS configuration mapped to the 200-301 outline.
7. [Cybersecurity](04-cybersecurity/README.md) — defensive security from assets and threats to incident recovery.
8. [Cryptography](05-cryptography/README.md) — hashes, encryption, signatures, TLS, PKI, key lifecycle.
9. [Local AI and RAG](08-local-ai-rag/README.md) — local models, embeddings, retrieval, evaluation, privacy.
10. [Labs](06-labs/README.md), [resources](07-resources/README.md), and [glossary](GLOSSARY.md).

## How to study

- First pass: follow foundations and A+. Learn why a command is useful before memorizing output.
- Network pass: for every protocol record purpose, identifiers, default behavior, failure symptoms, and verification method.
- Cisco pass: build a topology in Packet Tracer or an authorized lab; configure, verify, introduce one harmless fault, troubleshoot, restore baseline.
- Security pass: practice only on systems and accounts you own or have explicit permission to test.
- Spaced review: make a question from each heading, answer from memory, then check the notes. Revisit after a day, a week, and a month.

## Exam-version note

The maps were checked against official vendor pages on **2026-11-27**. Cisco currently lists CCNA 200-301 v1.1 and a v2.0 transition in 2027. CompTIA updates exam versions too. Before an exam, open the official objectives linked in each chapter and confirm the active code, domains, and policies.

## Code and diagrams

- [`code/subnet_calc.py`](code/subnet_calc.py): IPv4/IPv6 network calculator using Python's standard library.
- [`code/integrity_demo.py`](code/integrity_demo.py): local SHA-256 and HMAC demonstration with sample data.
- [`assets/network-path.svg`](assets/network-path.svg), [`assets/tls-handshake.svg`](assets/tls-handshake.svg), and [`assets/rag-pipeline.svg`](assets/rag-pipeline.svg): original editable diagrams, rendered inline on GitHub.
- IOS examples use documentation-only address ranges. Never commit real credentials, keys, private IP plans, or device configs.

## Scope and reuse

The prose, labs, and diagrams are original study materials. External links point to vendor, standards-body, or educational references. Follow source terms before reusing media. This repository is not sponsored by CompTIA, Cisco, NIST, or other linked organizations; it contains no exam questions or dumps.
### Additional chapter links

- [A+ hardware and mobile deep dive](01-a-plus/hardware-and-mobile.md)
- [Network+ protocol and addressing reference](02-network-plus/protocol-reference.md)
- [CCNA configuration workbook](03-ccna/lab-workbook.md)
- [Cybersecurity controls and response](04-cybersecurity/controls-and-response.md)
- [Cryptography field notes](05-cryptography/field-notes.md)
