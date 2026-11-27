# Network+ protocol and addressing reference

The port numbers below are conventional defaults; services can be configured on other ports. A port match does not prove the application identity.

## 1. Addressing workflow

### IPv4
Given `198.51.100.77/27`: prefix is 27, host bits are 5, addresses per block are 32. The last octet network boundary is 64; network `.64`, broadcast `.95`, usual usable host range `.65–.94`. Always calculate by masking bits, not by memorizing only a “class.” `/31` is useful for point-to-point under RFC 3021; `/32` identifies one host/route.

### IPv6
Compress one contiguous run of zero groups once (`2001:0db8:0000:0000:0000:0000:0000:0001` → `2001:db8::1`). `/64` is common for LAN SLAAC but allocation depends on design. Link-local addresses are scoped to a link; routers do not forward them. IPv6 multicast replaces broadcast use; `::1` is loopback. A default route `::/0` matches any IPv6 destination unless a longer prefix wins.

### Subnet plan
For each segment, document purpose, VLAN, prefix, gateway, DHCP scope, reserved infrastructure, DNS, security zone, owner, growth. Summarize adjacent prefixes to reduce route count without merging security boundaries accidentally.

## 2. Protocol layers and behavior

| Protocol | Transport/port | Key learning point | Troubleshooting clue |
|---|---|---|---|
| ARP | Ethernet type | IPv4-to-link neighbor on local segment | gateway MAC missing/wrong |
| ICMP | IP protocol | errors/diagnostic echo | blocked echo does not prove no path |
| DNS | UDP/TCP 53 | records, cache, TTL, recursive resolver | compare name lookup and direct IP carefully |
| DHCPv4 | UDP 67/68 | discover/offer/request/ack lease | APIPA often means lease path failed |
| TCP | IP protocol 6 | handshake, sequence, retransmit, flow control | SYN without reply points toward path/filter/service |
| UDP | IP protocol 17 | datagrams without transport handshake | app timeout needs app-level test |
| HTTP | TCP 80 | request/response methods and status | inspect proxy, Host, status, app logs |
| TLS/HTTPS | usually TCP 443 | authentication, negotiation, protected records | check name, trust chain, time, proxy |
| SSH | TCP 22 | encrypted remote administration | reachability, host-key change, auth method |
| NTP | UDP 123 | clock sync | time drift affects logs and certificates |
| SNMP | UDP 161/162 | monitoring queries/traps; version/security matters | ACL, credentials, community/USM, counters |
| Syslog | often UDP 514 | event transport; UDP delivery may be lost | time, facility/severity, transport, collector |
| LDAP/LDAPS | TCP 389/636 | directory access; protect credentials | DNS, bind identity, certificate, permissions |
| SMB | TCP 445 | Windows file/print sharing | route, firewall, name, share and NTFS ACLs |
| RDP | TCP/UDP 3389 | remote desktop access | secure exposure, NLA, identity, policy |

## 3. Service dependency chains

### Web by hostname
Client config → DNS resolver → route to address → TCP connection → TLS certificate/name/time validation → HTTP request/proxy → server application → database/dependency. “Website down” is a symptom spanning this chain. Record the exact failing step.

### DHCPv4
Client broadcast cannot normally cross a router. Relay/helper forwards request to server; server chooses scope, returns offer/ack with address, mask, gateway, DNS, lease. Check VLAN, relay, scope exhaustion, reservation, options, return route.

### DNS
Stub resolver asks configured recursive resolver. Resolver may answer cache or query hierarchy. A, AAAA, CNAME, MX, TXT, PTR have distinct use. Check authoritative vs cached response, split-horizon, stale TTL, search suffix, DNSSEC validation where enabled.

## 4. Encapsulation and capture exercise

For an HTTPS request, identify Ethernet source/destination on current hop, source/destination IP end-to-end, ephemeral client port and server port, TCP handshake, TLS handshake, HTTP request metadata (often encrypted after TLS), server response. A packet capture visibility point changes what is observable; encrypted payload should remain opaque without appropriate session keys. Capture only with authorization and minimize retained data.

## 5. Standards entry points

Use IETF RFC Editor for protocol standards; use vendor configuration guides for device commands. Standards describe protocol behavior, while a vendor CLI guide describes one implementation. Record both when troubleshooting interoperability.
