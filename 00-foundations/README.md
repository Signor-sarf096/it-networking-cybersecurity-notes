# 00 · Foundations: representing and moving information

## 1. Data, bits, and units

### 1.1 Binary and hexadecimal
A bit is 0 or 1. Binary positions are powers of two. `101101₂` equals `32 + 8 + 4 + 1 = 45`. Hex is compact binary notation: four bits map to one hex digit (`1111₂ = F₁₆`). MAC addresses and IPv6 use hexadecimal notation.

### 1.2 Bits versus bytes
- 1 byte = 8 bits. File sizes are normally bytes; link speeds are bits per second.
- A 100 Mb/s link has a theoretical transfer ceiling of 12.5 MB/s before protocol, storage, and workload limits.
- Decimal kB = 1,000 bytes; binary KiB = 1,024 bytes. MiB/GiB are binary. Check the unit before comparing measurements.

### 1.3 Encoding, encryption, hashing
UTF-8 encodes characters into bytes; anyone can decode a known encoding. Encryption uses keys to hide content. A hash creates a fixed-size digest and is not generally reversible. A checksum alone does not prove who supplied a file.

## 2. Electricity and handling
Voltage is electrical potential difference, current is charge flow, resistance opposes it; power `P = V × I`. Ohm's law is `V = I × R` for simple resistive circuits. Work on de-energized equipment where possible. Unplug AC before opening a desktop and never open a power-supply enclosure. Use ESD-safe handling; hold boards by their edges. Never puncture, crush, bend, or heat lithium batteries; follow manufacturer and local recycling directions.

## 3. Computer architecture

### 3.1 CPU, memory, storage
CPU cores execute instructions; caches hold frequently used data close to the processor. RAM is volatile working memory. HDDs are magnetic/mechanical; SSDs use flash. SATA is an interface; NVMe is a storage protocol commonly carried on PCIe. More RAM helps when active workloads exceed available memory but does not directly accelerate every CPU-bound task.

### 3.2 Firmware and boot
`power → UEFI/POST → boot device → bootloader → kernel → drivers/services → user session`
UEFI initializes devices, checks configuration, selects a boot entry, then hands control to a bootloader. At each boundary ask: what was the last successful stage, what evidence shows it, and what changed?

### 3.3 Buses and I/O
PCIe connects expansion devices and NVMe; USB connects peripherals; HDMI/DisplayPort carry display/audio; Ethernet carries framed network traffic. Connector shape alone does not guarantee supported speed, power, display mode, or cable capability.

## 4. Operating-system concepts
The kernel manages hardware and core services. User processes request services through interfaces. A process is a running program with resources; threads are execution paths inside it. Filesystems organize data; permissions determine who may read, modify, or execute it. Services run background tasks; logs record events. Drivers let the OS communicate with devices.

## 5. Troubleshooting as a scientific loop
1. Identify symptom, scope, impact, and recent changes.
2. Establish baseline and collect evidence before changing state.
3. Form one testable hypothesis.
4. Choose the least disruptive test that can disprove it.
5. Plan fix and rollback.
6. Change one thing, verify the reported issue and adjacent functions.
7. Document evidence, cause, fix, verification, and follow-up.

A symptom is observed; a root cause is the mechanism that produced it. Rebooting may temporarily clear a symptom without correcting its cause.

## 6. Starter command practice
Use only your own computer or an authorized lab. Record OS, command, expected output, actual result, and interpretation.

| Goal | Windows PowerShell | Linux/macOS |
|---|---|---|
| Addresses | `ipconfig /all` | `ip address` |
| Routes | `route print` | `ip route` / `netstat -rn` |
| DNS | `Resolve-DnsName example.com` | `dig example.com` |
| TCP service check | `Test-NetConnection example.com -Port 443` | `curl -I https://example.com` |
| Sockets | `Get-NetTCPConnection` | `ss -tupn` |
| Logs | Event Viewer | `journalctl` / Console |

## Mini-lab
1. Record device model, CPU, RAM, storage, OS, and network adapter names from built-in settings.
2. Draw the boot path and mark firmware/OS handoff.
3. Run an address and route command; explain the default route.
4. Read one current system log event and identify timestamp, source, severity, and message.

## Recall
Why isn't 1 GB transferred in one second over a 1 Gb/s link? Where investigate if firmware cannot see the SSD? Why is “slow laptop” not a root-cause statement?
