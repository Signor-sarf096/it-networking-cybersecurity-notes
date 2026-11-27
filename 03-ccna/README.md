# 03 · Cisco CCNA 200-301 learning map

This is an original study guide for IOS-style configuration and verification. Cisco's [official exam topics](https://learningnetwork.cisco.com/s/ccna-exam-topics) currently identify **200-301 v1.1** and state v2.0 begins **2027-02-03**. Recheck before scheduling. Commands vary by platform/release; use device help and verify actual behavior.

## 1. Network fundamentals

### Components and architectures
Routers forward between IP networks; L2 switches forward frames in a VLAN; L3 switches can route; firewalls enforce policy; IPS can detect/block inline; APs connect WLAN clients; controllers coordinate WLANs; endpoints and servers source/consume services; PoE carries power over Ethernet. Compare two-tier/collapsed core, three-tier campus, spine-leaf, WAN, SOHO, on-prem and cloud. Explain scaling, failure domains, convergence, traffic direction.

### Media, Ethernet, and transport
Understand copper/fiber, duplex/speed, errors, collisions, MAC learning/aging, forwarding/flooding, TCP vs UDP, MTU, SSID/RF/security. Use `show interfaces` counters to distinguish link faults from upper-layer faults.

### IPv4 subnet example
For `/p`, the mask has `p` ones. Block size in the interesting octet is `256 - mask`. `192.0.2.77/26` belongs to `192.0.2.64/26`, broadcast `.127`, conventional hosts `.65–.126`. `192.0.2.0/24` is documentation space.

### IPv6
Use `2001:db8::/32` in examples. Learn global unicast, unique local, link-local, multicast, anycast, prefix, EUI-64 concept, SLAAC, NDP. IPv6 has no broadcast.

## 2. Network access

### VLAN/trunk example (lab only)
```text
vlan 10
 name USERS
vlan 20
 name SERVERS
interface GigabitEthernet0/1
 description User workstation
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
interface GigabitEthernet0/24
 description Trunk to lab switch
 switchport mode trunk
 switchport trunk allowed vlan 10,20
```
Verify with `show vlan brief`, `show interfaces trunk`, `show interfaces switchport`. Do not enable edge-port behavior on switch-to-switch links.

### STP, discovery, aggregation
STP elects a root bridge and selects roles/states that prevent Layer 2 loops. Verify root, root/designated/alternate roles, forwarding/blocking. PortFast is for end-device edges; BPDU Guard protects against unexpected BPDUs. Guard, filter, and loop-protection features differ. CDP/LLDP reveal neighbors; LACP requires compatible settings and members at both ends. Check bundle and link state.

## 3. IP connectivity

### Routing decisions
Read source/code, prefix, mask, next hop, interface, administrative distance, metric, default route. Forwarding uses longest-prefix match; preference/metric selects among same-prefix candidates per platform/protocol.

### Static route examples
```text
ip route 0.0.0.0 0.0.0.0 192.0.2.1
ipv6 route ::/0 2001:db8:1::1
show ip route
show ipv6 route
```
A floating static route uses a less preferred administrative distance. Verify next-hop reachability and recursive resolution.

### Single-area OSPFv2 example
```text
router ospf 10
 router-id 1.1.1.1
 network 192.0.2.0 0.0.0.255 area 0
show ip ospf neighbor
show ip route ospf
show ip protocols
```
Neighbors need compatible area, timers, network type, authentication, and subnet. Broadcast networks elect DR/BDR. Check router ID and interface state before debugging advertised routes.

## 4. IP services
NAT inside-source static/pool: distinguish inside/outside roles; verify translation and route. DHCP relay forwards client requests across a router; inspect scope, options, helper, return path. DNS maps names; NTP synchronizes time; SNMP monitors; Syslog centralizes events. QoS sequence: classify → mark → queue → schedule → police or shape. SSH is secure management; avoid Telnet. TFTP is simple/unauthenticated in common deployments; classic FTP is not encrypted. Protect config transfer paths.

## 5. Security fundamentals
Define threat, vulnerability, exploit, impact, likelihood, mitigation, residual risk. Harden devices with least privilege, secure management, AAA, unused-port restrictions, logging, encrypted backups, ACLs, WLAN security. Learn DHCP snooping, Dynamic ARP Inspection, port security and VLAN protections, including prerequisites and failure modes. Never place real passwords, keys, public addresses, or production configs in this repo.

## 6. Automation and programmability
Controller-based networking models intent and shared state; distinguish control/data planes, underlay/overlay, northbound/southbound APIs. REST uses HTTP methods, resource paths, status codes, headers, JSON. GET is read-oriented; POST/PUT/PATCH/DELETE mutate and need change control. JSON objects are key/value pairs; arrays are ordered. Reviewed configuration management applies repeatable state; protect secrets, review diffs, test and retain rollback. AI/ML can classify/forecast telemetry but requires validated inputs, drift review, explanation, human control.

## Verification routine
In a lab, inspect interface state, VLAN/trunk, MAC table, STP, routes, ARP/ND, protocol neighbors, logs, then perform an end-to-end application test. Predict output before each command. Sanitize configs before sharing.

## Official domain weights

Cisco's current v1.1 page assigns Network Fundamentals 20%, Network Access 20%, IP Connectivity 25%, IP Services 10%, Security Fundamentals 15%, and Automation/Programmability 10%. Recheck before your exam because the page announces a 2027 v2.0 transition.
