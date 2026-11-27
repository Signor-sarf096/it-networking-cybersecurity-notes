# 02 · CompTIA Network+ study map (N10-009)

This map follows Networking Concepts, Network Implementation, Network Operations, Network Security, and Network Troubleshooting. Confirm the current exam and download official objectives at [CompTIA Network+](https://www.comptia.org/certifications/network).

## 1. Networking concepts

### 1.1 Models, frames, packets, encapsulation
Ethernet/Wi-Fi frames carry network packets; IP packets carry TCP/UDP segments; applications define payload meaning. At a router, incoming link framing is removed and new framing is created for the next link. Source/destination IPs usually persist end-to-end, while link-layer addresses change each hop. MTU limits packet size at a link; Path MTU problems can make small requests succeed while larger transfers stall.

### 1.2 Addressing and subnetting
- IPv4 is 32 bits. A `/p` prefix allocates `p` network bits; host bits = `32-p`. A common subnet has `2^(host bits)-2` usable hosts, with exceptions `/31` point-to-point and `/32` host routes.
- VLSM uses different prefix sizes to fit segments. Reserve infrastructure addresses and growth capacity.
- IPv6 is 128 bits; learn aggregation, link-local, global unicast, unique local, multicast, anycast, SLAAC, DHCPv6, and Neighbor Discovery.
- ARP resolves IPv4 neighbors on a local link; NDP performs related IPv6 discovery. A router is needed for off-subnet traffic.

### 1.3 Protocols and ports
DNS 53; DHCPv4 67/68 UDP; HTTP 80; HTTPS 443; SSH 22; Telnet 23 (plaintext; avoid for administration); SMTP 25/587; IMAP 143/993; POP3 110/995; NTP 123 UDP; SNMP 161/162; Syslog 514; LDAP 389/636; SMB 445; RDP 3389; SIP 5060/5061. Ports are conventions, not proof of application identity.

For each service record purpose, transport, client/server role, encryption/authentication, logs, dependencies, and safe verification method.

### 1.4 Media and wireless
- Twisted-pair copper, coax, single-/multimode fiber vary in reach, bandwidth, cost, EMI tolerance, transceiver, connector, and bend/cleanliness requirements.
- RF: frequency, channel width, modulation, attenuation, multipath, interference, signal-to-noise ratio, roaming, antennas, 2.4/5/6 GHz characteristics.
- WLAN design: coverage and capacity, co-channel interference, channel reuse, power, roaming, density, authentication, segmentation, monitoring.

## 2. Network implementation

### 2.1 Switching
A switch learns source MAC on ingress and forwards known unicast to a learned port. Unknown unicast and broadcast are flooded within their VLAN. MAC aging removes stale entries. Layer 2 loops multiply broadcasts; STP creates a loop-free forwarding tree.

### 2.2 VLAN, trunks, inter-VLAN routing
- VLAN = logical Layer 2 broadcast domain. Access port associates an endpoint with a data VLAN; voice VLAN may be separate.
- 802.1Q trunk carries tagged traffic for multiple VLANs; native VLAN treatment should match at both ends.
- VLANs do not route themselves. Router-on-a-stick or Layer 3 switching provides inter-VLAN routing. Apply ACL/firewall policy at trust boundaries.

### 2.3 Routing, NAT, ACLs
Routers select by longest-prefix match, then platform/protocol preference and metric. Static routes are explicit; dynamic protocols exchange reachability. NAT translates addresses/ports; ACLs permit/deny matching traffic. Keep routing, translation, and filtering separate during diagnosis.

### 2.4 WAN, cloud, remote access
Know leased lines, broadband, cellular, MPLS concepts, SD-WAN, site-to-site and client VPN, tunnels, identity, encryption, split/full tunneling. Cloud mapping: virtual network/subnets, route tables, security groups/ACLs, gateways, private endpoints, DNS, shared-responsibility boundary.

## 3. Network operations

### 3.1 Documentation and configuration lifecycle
Maintain physical/logical diagrams, address plans, rack/cable maps, inventory, circuit/vendor details, approved baseline, backup copies, and change history. Restrict access to secrets and sensitive topology details.

Change sequence: request → impact/risk → approval → backup/rollback → maintenance window → implement → test → monitor → close with evidence.

### 3.2 Monitoring and telemetry
- Availability: reachability, service checks, synthetic transactions.
- Performance: latency, loss, jitter, throughput, retransmits, queue drops, CPU/memory, interface errors.
- Telemetry: SNMP polling/traps, Syslog, flow records, packet captures, APIs, dashboards.
- Baseline by time/workload; one counter rarely proves root cause.

### 3.3 Resilience and recovery
Redundancy spans links, power, devices, paths, sites. Understand failover time, state sync, failure domains, backup cadence, RPO (acceptable data loss) and RTO (recovery duration). Test failover and restore; “HA” labels are not proof.

## 4. Network security
Secure management with SSH/HTTPS, AAA, unique admin identities, MFA where supported, restricted management path, encrypted backups, and disabled unused services. Segment guest, users, servers, management, IoT, and critical systems by risk. Firewalls enforce policy; IDS detects; IPS can block inline. Consider false positives, rule ownership, logs, and reviews. Secure WLAN with modern supported authentication, protected management, guest isolation, identity lifecycle, and rogue-AP detection.

Threats include spoofing, rogue DHCP, ARP manipulation, VLAN mistakes, DoS, credential attacks, misrouting. Learn mitigations and evidence rather than exploit recipes.

## 5. Network troubleshooting

### 5.1 Evidence order
1. Scope/timeline: who/what/when; one endpoint or many?
2. Physical: power, cable/optic, link, errors, speed/duplex.
3. Link: VLAN, association, authentication, MAC learning, STP.
4. Network: address/prefix, gateway, ARP/ND, route, ACL/NAT.
5. Transport: handshake, UDP service, firewall, MTU.
6. Application: DNS, certificate/time, service logs, proxy, auth.
7. Change one variable; repeat from a known-good point; verify and document.

### 5.2 Tools and limits
- `ping`: reachability/latency evidence, not proof application works; ICMP may be filtered.
- `tracert`/`traceroute`: hop evidence; timeouts may be filtering.
- `ipconfig`, `ip address`, `route print`, `ip route`: local config and route selection.
- `nslookup`/`dig`: DNS questions; compare configured resolver to an approved alternative.
- `arp -a`/`ip neigh`: neighbor cache; stale/missing entries guide Layer 2 work.
- `netstat`/`ss`: local sockets; listening does not prove remote reachability.
- Wireshark: capture only where authorized; interpret timestamps, headers, retransmits; minimize sensitive payload collection.

## Capstone
Build two VLANs, DHCP, DNS, a remote web service, and ACL in a simulator. Capture a client request. Break one item (wrong gateway, DNS record, VLAN, ACL), predict evidence, troubleshoot packet by packet, restore baseline, record the cause.

## Official domain weights

Network+ N10-009: Networking Concepts 23%, Network Implementation 20%, Network Operations 19%, Network Security 14%, Network Troubleshooting 24%. The official objective PDF states example lists are not exhaustive; use it as the final checklist.
