# Master learning map

Treat each branch as a dependency tree: learn the parent concept, continue down its children, then demonstrate the observable outcome at the bottom.

## 0. Computing foundations
- 0.1 Learning method: question → sketch → prediction → one-variable test → evidence → explanation → spaced review
- 0.2 Data: bits, bytes, binary, hex, encodings, units, signed numbers, endianness
- 0.3 Electricity: voltage, current, resistance, power, AC/DC, grounding, ESD, UPS, battery safety
- 0.4 Architecture: CPU/cache, RAM, firmware, buses, storage, I/O, boot sequence
- 0.5 Operating systems: kernel/user space, processes, filesystems, permissions, services, logs
- 0.6 Troubleshooting: scope, baseline, hypothesis, safe test, rollback, verification, documentation

## 1. A+ (V15 objective map)
### 1.1 Core 1 · 220-1201
- Mobile devices: components, connectivity, synchronization, accessories, MDM
- Networking: TCP/IP, ports, services, wireless, SOHO, addressing, tools
- Hardware: boards, processors, memory, storage, power, peripherals, printers, displays
- Virtualization/cloud: VMs, hypervisors, containers (conceptual), service and deployment models
- Hardware/network troubleshooting: symptom → evidence → safe repair → verification
### 1.2 Core 2 · 220-1202
- Operating systems: install/upgrade, tools, settings, filesystems, apps, macOS/Linux basics
- Security: least privilege, authentication, hardening, malware response, backups
- Software troubleshooting: OS, application, mobile, malware, network symptoms
- Operational procedures: safety, ESD, backup, change control, documentation, communication

## 2. Network+ (N10-009 map)
- 2.1 Networking concepts: OSI/TCP-IP, encapsulation, Ethernet, MTU, IPv4/IPv6, CIDR, ARP/ND, TCP/UDP, DNS/DHCP, common ports, copper/fiber/RF
- 2.2 Network implementation: switching, VLANs, trunks, STP, aggregation, routing, NAT, ACLs, wireless, WAN/cloud, physical design
- 2.3 Network operations: diagrams, IPAM, inventory, baselines, backups, change process, monitoring, logs, capacity, continuity, recovery
- 2.4 Network security: management plane, AAA, segmentation, firewall, IDS/IPS, VPN, WLAN controls, threat mitigation
- 2.5 Troubleshooting: physical → link → network → transport → application → policy; test and record evidence

## 3. CCNA (200-301)
1. Network fundamentals: components, architecture, cabling, TCP/UDP, IPv4/IPv6, wireless, virtualization, switching
2. Network access: VLAN, access/trunk, 802.1Q, CDP/LLDP, LACP, Rapid PVST+, WLAN
3. IP connectivity: routing table, longest-prefix match, static routes, single-area OSPFv2, first-hop redundancy
4. IP services: NAT, NTP, DHCP/relay, DNS, SNMP, Syslog, QoS, SSH, TFTP/FTP
5. Security fundamentals: threats/controls, hardening, ACLs, Layer 2 and wireless security, VPN concepts
6. Automation/programming: controller networks, APIs, JSON, REST, config management, AI/ML concepts

## 4. Cybersecurity
- 4.1 Vocabulary: asset, threat, vulnerability, exploit, likelihood, impact, risk, control, residual risk
- 4.2 Goals: confidentiality, integrity, availability; identity, authentication, authorization, accountability
- 4.3 Governance: inventory, ownership, policy, risk treatment, supplier risk, exceptions
- 4.4 Identity: MFA, least privilege, RBAC/ABAC, lifecycle, privileged and service identities
- 4.5 Defense: secure configuration, patching, segmentation, endpoint, network, application, data, physical
- 4.6 Detection: logs, baselines, alerts, endpoint/network signals, triage
- 4.7 Response: prepare, identify, contain, eradicate, recover, learn

## 5. Cryptography
- 5.1 Concepts: randomness, entropy, one-way functions (intuition), modular arithmetic
- 5.2 Hash/MAC: digest, collision resistance, integrity, HMAC, password hashing distinction
- 5.3 Symmetric: shared secret, AEAD, nonce/IV, AAD, key distribution
- 5.4 Public key: key pair, signature, verification, key agreement, certificate
- 5.5 Protocols: TLS, SSH, VPN; what each endpoint validates
- 5.6 PKI: CA, chain, identity, trust store, expiry/revocation
- 5.7 Key lifecycle: generate, distribute, store, rotate, revoke, back up, destroy

## 6. Local AI and RAG
- Model: tokens, context, inference, quantization, CPU/GPU/RAM trade-offs
- Ingestion: validation, parsing, normalization, provenance, secure storage
- Chunking: boundaries, overlap, metadata, token budgets
- Retrieval: embeddings, lexical/hybrid search, vector index, filters, top-k, reranking
- Generation: context construction, citations, grounding, uncertainty, abstention
- Evaluation: recall, relevance, groundedness, citation accuracy, latency, privacy
- Security: prompt injection, authorization per document, secrets, backups, model provenance

## 7. Repeatable learning loop
1. **Orient:** what enters, changes, and leaves the system?
2. **Model:** draw components and trust/protocol boundaries.
3. **Predict:** write expected behavior before running a command.
4. **Build:** make a small reversible lab.
5. **Break safely:** change one isolated setting.
6. **Observe:** collect logs, counters, packets, or calculated values.
7. **Explain:** describe cause and effect plainly.
8. **Review:** make a recall question and revisit it later.
