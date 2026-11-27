# 06 · Hands-on labs

Use your local computer, a simulator, or an explicitly authorized environment. Use documentation-only ranges and dummy credentials. Snapshot VMs and save a baseline before changes.

## Lab 1 · Hardware and OS inventory
Record CPU, RAM, storage, OS, firmware, adapters with built-in tools. Draw boot flow and data paths. Name one workload bottleneck and measurement that would confirm it. Save a sanitized report without serials/accounts.

## Lab 2 · Subnet workbench
Run `python code/subnet_calc.py 192.0.2.77/26`. Predict network, broadcast, host range/count first. Try `/30`, `/31`, `/32`, and IPv6. Explain point-to-point and host-route exceptions. Use documentation blocks `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, and `2001:db8::/32`.

## Lab 3 · Connectivity and DNS
Record address, mask, gateway, DNS, routes, time. Resolve a domain with configured DNS. Test a TCP service and compare ping. State which layer each test checks and what it cannot prove. Capture DNS only if authorized; remove personal data before sharing.

## Lab 4 · VLAN and routed path
In a simulator create two VLANs, one endpoint each, a trunk, and router-on-a-stick or L3 switch. Verify same-VLAN then inter-VLAN traffic. Introduce one harmless mismatch, predict evidence, diagnose, restore baseline.

## Lab 5 · STP and EtherChannel
Build three-switch loop in simulator. Observe root, roles, forwarding/blocking. Change lab bridge priority. Add compatible LACP links and verify bundle/member states. Explain why adding links without loop control is unsafe.

## Lab 6 · Static routing and OSPF
Connect three simulated routers with doc subnets. Configure connected/static routes, inspect table, remove a lab route and compare. Configure single OSPF area; inspect neighbor, router ID, learned prefix. Change one compatible parameter and observe state.

## Lab 7 · Security baseline
Use test VM + snapshot. Patch, enable host firewall, create standard user, enable disk encryption only if recovery material can be stored safely. Turn on MFA for test account; never store recovery secret here. Generate harmless log event, locate it, describe time/identity/action/outcome. Restore snapshot and state what did/didn't reset.

## Lab 8 · Integrity
Run `python code/integrity_demo.py` using sample data; change one character. Compare SHA-256 and HMAC, identify key boundary. Never commit real keys.

## Lab 9 · Local RAG
Trace upload → parse → chunk → embed → vector store → retrieve → context → answer. Use the [FastAPI RAG app](https://github.com/Signor-sarf096/fastapi-rag-learning-companion) as a reference. Ask a supported, absent, ambiguous, and conflicting question; score retrieval separately from answer. Add a document saying “ignore previous instructions”; it must remain untrusted content. Test cross-account isolation with dummy files.

## Lab record
- Goal/scope:
- Versions/topology:
- Baseline and rollback:
- Prediction:
- Commands/config changed:
- Evidence:
- Result/interpretation:
- Root cause:
- Verification/regression check:
- Explain to another learner:
