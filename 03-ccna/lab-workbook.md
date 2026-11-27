# CCNA configuration and verification workbook

Use Cisco Packet Tracer or an authorized, isolated lab. Examples use documentation-only prefixes and placeholders. Command support varies across IOS/IOS XE releases. Save a known-good config and use console access/rollback before modifying a remote device.

## 1. Baseline and device access

Before configuration, draw the topology, list interface/VLAN/IP plan, note software version, and define rollback. Use a unique lab identity and SSH; never copy credentials into notes.

```text
enable
show version
show ip interface brief
show ipv6 interface brief
show running-config
show logging
```

Predict what each command should reveal before executing it. Sanitize serials, hostnames, public IPs, usernames, and secrets before sharing output.

## 2. VLAN and trunk checklist

1. Create VLANs with purpose-based names.
2. Set endpoint ports to access mode and intended VLAN.
3. Configure trunk only where multiple VLANs must cross.
4. Restrict allowed VLANs to the minimum required.
5. Verify both ends, native VLAN agreement, and STP.
6. Test same-VLAN then inter-VLAN separately.

```text
show vlan brief
show interfaces trunk
show interfaces switchport
show mac address-table dynamic
show spanning-tree vlan 10
```

## 3. Router-on-a-stick lab

Configure a trunk from switch to router; add router subinterfaces with `encapsulation dot1q <vlan-id>` and one gateway address per VLAN. Verify trunk tags, subinterface state, connected routes, client gateway, DHCP, and ACL. If local VLAN traffic works but inter-VLAN fails, inspect the trunk, subinterface tags, gateway, routing, then policy.

## 4. STP and loop prevention

- Inspect bridge ID, root ID, root port, designated/alternate roles, timers, and port state.
- Adjust priority only in simulator to make intended root explicit; document previous value.
- Use edge protection only on true endpoint ports. Never blindly enable filtering/guard features across infrastructure links.
- A blocked port can be correct loop prevention, not a fault. Trace forwarding tree before changing state.

## 5. EtherChannel/LACP

Configure matching mode, member interfaces, speed/duplex, trunk/access role, VLAN list, and native VLAN. Verify port-channel plus member state. A bundled logical link should have consistent configuration; individual forwarding or suspended members indicate mismatch or negotiation issue.

## 6. Routing decision exercises

Create overlapping routes, then explain which prefix wins. Compare two routes for the same prefix and observe preference/metric. Test static, default, host, and floating static routes. Verify control-plane route and actual data-plane path independently.

```text
show ip route
show ip route 203.0.113.10
show ipv6 route
show arp
show ipv6 neighbors
traceroute 203.0.113.10
```

## 7. OSPF single area

Plan unique router IDs and area. Check interface IP/mask, passive interfaces, network type, timers, MTU, authentication if configured, and routing policy. Verify neighbor reaches FULL where expected, routes are installed, and failover converges within the lab design. Do not solve adjacency issues by weakening security or indiscriminately resetting all neighbors.

## 8. Services and management

DHCP relay: verify client VLAN, helper, route to server, scope/options, response route. NAT: verify inside/outside, translation table and routing. SSH: key material, allowed identities, management source restriction. NTP: configured source and offset. Syslog: source interface, severity, timestamp, collector reachability. QoS: classify/mark/queue and measure drops/latency under a simulated bottleneck.

## 9. Change and rollback record

- Intended state and business/lab reason:
- Devices/interfaces affected:
- Pre-change evidence and backup:
- Exact change / commands:
- Verification criteria:
- Rollback trigger and commands:
- Result, observed evidence, and lesson:
