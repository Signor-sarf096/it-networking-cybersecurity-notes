# 04 · Cybersecurity foundations (defensive)

Cybersecurity protects systems and information while preserving their intended use. Practice only on systems you own or have explicit permission to assess; these notes are defensive.

## 1. Security language and risk
- **Asset:** valuable data, service, device, identity, or capability.
- **Threat:** circumstance/actor that could cause harm.
- **Vulnerability:** weakness that could be triggered or used.
- **Exploit:** method of taking advantage of a weakness.
- **Risk:** uncertain likelihood and impact, given controls and assumptions.
- **Control:** safeguard that prevents, detects, responds, or recovers.
- **Residual risk:** risk remaining after controls.

A risk score is a prioritization aid, not objective truth. Record assumptions, owner, treatment, due date, evidence, and accepted residual risk.

### Threat-model loop
1. What are we building, what assets/data matter, and where are trust boundaries?
2. What can go wrong and who/what could cause it?
3. Which controls reduce likelihood or impact?
4. How can we tell the controls work; what risk remains?

STRIDE is a brainstorming lens: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. It is not a complete risk method.

## 2. Security objectives
Confidentiality limits information to authorized identities. Integrity preserves accurate state and attributable changes. Availability keeps services usable when needed. Identity, authentication (prove identity), authorization (decide allowed action), audit (record evidence), and non-repudiation (evidence supporting accountability) are related but distinct.

## 3. Identity and access
- Unique accounts support accountability; remove dormant access and manage roles through an approved lifecycle.
- MFA uses independent factors: know, have, or are. Two passwords are not two factors. Phishing-resistant authenticators reduce credential-relay risk.
- Least privilege limits access to task and duration. Separate standard and admin work; time-bound elevation where supported.
- RBAC grants permissions by role; ABAC evaluates attributes such as department, device state, resource label, or time.
- Service identities/API tokens need an owner, scoped permissions, secure storage, expiry/rotation, monitoring, and revocation path.

## 4. Defensive architecture

### Endpoint
Supported OS, patching, secure boot where appropriate, disk encryption, endpoint protection, application control, host firewall, standard user, logging, screen lock, verified backup.

### Network
Segmentation, secure configuration, isolated management plane, firewall policy, secure DNS, WLAN authentication, monitoring, time sync, protected administration.

### Application and data
Input validation, output encoding, authentication/authorization checks, secure sessions, dependency updates, secret management, TLS, data minimization, retention and disposal.

### Cloud and physical
Understand shared responsibility, identity boundaries, keys, logs, network policy, configuration drift, physical access, visitor controls, inventory and media handling.

## 5. Common threat patterns
Phishing/social engineering; credential theft/reuse; malware/ransomware; unpatched software; misconfiguration/excess privilege; denial of service; spoofing/interception; insecure Wi-Fi; compromised dependency; insider error or abuse. For each, record asset, precondition, evidence, blast radius, preventive control, detection signal, containment, recovery.

## 6. Vulnerability and patch lifecycle
Inventory assets/owners → identify supported versions → receive advisories → prioritize by exploitability and impact → test → deploy with rollback → verify versions → track exceptions and end-of-life systems. Scanning without ownership/remediation does not reduce risk by itself.

## 7. Logging and incident response
Log time with zone, identity, action, source, target, outcome, correlation ID where useful. Protect logs against alteration and overbroad access; never record passwords or tokens. Incident cycle: prepare → detect/analyze → contain → eradicate → recover → lessons learned. Preserve evidence and use the correct internal contacts. Document decisions, timing, evidence, and changes; do not casually wipe a suspected system.

## 8. Backups, continuity, recovery
Define critical services/dependencies, RPO (acceptable data loss), RTO (acceptable outage), backup scope, encryption, separated access, retention, restore authority. Copies should survive the same failure that harms production. Test restore and failover; a green backup job alone is not proof.

## 9. Framework
[NIST CSF 2.0](https://www.nist.gov/cyberframework) organizes outcomes into Govern, Identify, Protect, Detect, Respond, Recover. It supports risk management; it is not a guarantee. See [NIST SP 800-57](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) for key management.

## Safe home lab
Use a private VM network with snapshots and dummy accounts. Patch, enable host firewall, use MFA, reduce a test account's permissions, create sample logs, test a restore. Do not scan public IPs or test real people/services without explicit authorization.
