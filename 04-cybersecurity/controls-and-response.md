# Cybersecurity controls and response workbook

This page connects high-level security principles to concrete verification questions. It is for defense and authorized labs only.

## 1. Asset-first threat tree
For each system write: owner → purpose → data class → identities → entry points → dependencies → trust boundaries → recovery objective. Then ask, at each boundary, whether data could be disclosed, changed, lost, or unavailable.

| Risk area | Prevent | Detect | Recover/verify |
|---|---|---|---|
| Lost endpoint | screen lock, disk encryption, device inventory | MDM status, access logs | revoke sessions, restore backup, verify wipe policy |
| Credential theft | MFA, phishing-resistant factor, password manager | anomalous sign-in alerts | revoke tokens, reset through trusted device, investigate sessions |
| Unpatched service | inventory, patch cadence, supported versions | vulnerability/advisory tracking, version scan | rollback plan, verify fixed version, document exception |
| Ransomware | least privilege, application controls, isolated backups | endpoint and file-change signals | isolate per plan, preserve evidence, restore clean and test |
| Data exposure | classification, data minimization, ACL, encryption | audit access, DLP where suitable | revoke, contain, assess scope, notify through policy |
| Network misconfiguration | baseline, peer review, restricted management | config diff, telemetry, logs | restore known-good config and verify routes/policy |

## 2. Identity review checklist
1. Is each human/service identity uniquely attributable?
2. Is access justified by current role and limited in scope/time?
3. Is MFA required for privileged/remote access?
4. Are recovery paths protected and tested?
5. Are secrets stored in an approved manager and excluded from logs/repo?
6. Can a departing user/service be disabled promptly and verified?

## 3. Network-zone worksheet
For every zone, list permitted source → destination → service → reason → owner → expiration/review. Deny by default only where operationally viable; test required flows and failure modes. Logging should be useful, time-synchronized, access-restricted, and retained according to policy.

## 4. Incident tabletop
Scenario: a user reports a suspicious login and unusual file changes. Do not investigate real accounts in this exercise.
- **Prepare:** contacts, roles, evidence sources, containment options, backup restore authority.
- **Identify:** timeline, account/device scope, indicators, data affected, confidence/unknowns.
- **Contain:** choose least harmful authorized step; preserve logs and note decision/time.
- **Eradicate:** remove cause from known-clean processes, fix weakness, rotate affected credentials/tokens.
- **Recover:** restore from trusted source, monitor for recurrence, confirm service/data integrity.
- **Learn:** root cause, control gap, measurable follow-up, owner and due date.

## 5. Risk register template
| Asset | Threat | Weakness | Likelihood rationale | Impact rationale | Existing control | Treatment | Owner/date | Residual risk |
|---|---|---|---|---|---|---|---|---|

## 6. Ethical boundary
Authorization defines systems, methods, timeframe, and data handling. Stop if scope is unclear or unexpected sensitive data appears. Do not test third-party systems, credentials, networks, or people without explicit permission. Use intentionally vulnerable labs designed for practice.
