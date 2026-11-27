# 01 · CompTIA A+ study map

This map follows A+ **V15: Core 1 (220-1201) and Core 2 (220-1202)**. Open the official [A+ certification page](https://www.comptia.org/certifications/a) for current objective downloads and policies. This chapter is an original study outline, not copied questions.

## Core 1 · 220-1201

### 1. Mobile devices
- **Components:** touchscreen, digitizer, cameras, microphones, radios, storage, sensors, battery, system board.
- **Interfaces:** USB-C can support different data rates, charging, and display modes; check the device spec. Bluetooth is short-range pairing; Wi-Fi joins a WLAN; cellular uses carrier networks.
- **Synchronization:** reconcile accounts, permissions, network, time, storage, policy, and application state before assuming an app is broken.
- **Management:** MDM/UEM may inventory, configure, lock, or wipe enrolled devices. Distinguish organizational from personal data and follow the owner's policy.
- **Troubleshooting loop:** confirm feature/scope → check power/airplane mode → inspect connection/account → compare known-good endpoint → make reversible change → verify → document.

### 2. Networking
- **Models:** TCP/IP link, internet, transport, application. OSI vocabulary helps localize faults; implementations need not map to seven physical boxes.
- **IPv4:** 32 bits; address and mask/prefix identify an interface/network. `/24` means 24 network bits. Private ranges: `10/8`, `172.16/12`, `192.168/16`.
- **IPv6:** 128 bits; practice compression, prefix, link-local `fe80::/10`, global unicast, unique-local, multicast, loopback `::1`.
- **Services:** DNS 53; DHCPv4 UDP 67/68; HTTP 80; HTTPS 443; SSH 22; NTP UDP 123; SMB 445. Port numbers are conventions, not proof of application identity.
- **Wireless:** SSID is a network name; BSSID identifies an AP radio. Coverage, interference, channel use, authentication, security mode, client capability, and DHCP can each fail.
- **SOHO:** understand modem/ONT, router, switch, firewall, AP, guest network, NAT, DHCP, DNS, and ISP handoff. NAT is not a complete security policy.

### 3. Hardware
- **System boards/CPU:** match socket, chipset, firmware support, memory generation, thermal design, and form factor. Confirm cooler installation and fan behavior before assuming CPU failure.
- **Memory:** match supported generation/capacity/configuration. Use system tools and a supported test; document errors and configuration.
- **Storage:** HDD is magnetic/mechanical; SSD uses flash. SATA and NVMe differ in interface/protocol. Back up before destructive work. A detected drive may still contain valuable partitions; do not initialize it casually.
- **Power:** evaluate wattage, connectors, rails, device load, cooling, and airflow. Never open a PSU.
- **Display/peripherals:** isolate input selection, cable, refresh/resolution, adapter, GPU, driver, and panel.
- **Printer path:** app/job queue → OS spooler → driver → connection → firmware/consumables → paper path. Change one layer at a time.
- **Ports/cables:** USB, Thunderbolt, HDMI, DisplayPort, Ethernet, fiber, audio. Verify speed, length, pinout, transceiver, and supported modes rather than relying on connector shape.

### 4. Virtualization and cloud
- Hypervisor allocates physical resources to VMs; each VM has an OS boundary. Containers isolate processes while sharing the host kernel.
- SaaS: use provider-hosted application. PaaS: deploy to provider-managed platform. IaaS: rent compute, storage, network primitives.
- Public/private/hybrid/multicloud describe deployment/ownership patterns, not a security rating. Evaluate availability, latency, cost, identity, data location, backup/restore, and exit path.

### 5. Hardware/network troubleshooting
For power/no boot, POST, overheating, no display, slow performance, storage, printing, wireless, or IP symptoms:
1. Ask what changed and whether the failure is constant/intermittent.
2. Scope it: one app, user, endpoint, subnet, or many?
3. Gather logs, firmware notices, link lights, address/route/DNS evidence.
4. Select a discriminating test; avoid replacing several parts at once.
5. Fix, verify the original workflow and adjacent functions, record the change.

## Core 2 · 220-1202

### 1. Operating systems
- **Install/upgrade:** requirements, license, backup, boot media, partition choices, drivers, updates, rollback.
- **Windows:** Settings/Control Panel, Device Manager, Task Manager, Event Viewer, Services, Disk Management, Windows Update, recovery.
- **Commands:** `ipconfig`, `ping`, `tracert`, `nslookup`, `sfc`, `DISM`, `chkdsk`, `tasklist`, `Get-ComputerInfo`. Elevate only when needed.
- **Linux/macOS:** shells, package managers, permissions, process and log concepts; map equivalent tasks across systems.
- **Filesystems:** NTFS, FAT32, exFAT, ext4, APFS; match OS, file-size needs, permissions, encryption, and recovery plan.

### 2. Security
- Least privilege, defense in depth, secure defaults, patching, MFA, screen locks, backups, data minimization.
- Malware families include ransomware, trojan, worm, spyware, rootkit, bot. Distinguish family, delivery vector, and observable behavior.
- Suspected malware: follow incident process, isolate appropriately, preserve evidence, protect credentials from a clean device, restore only from trusted backups after containment.
- Use unique passphrases and a reputable password manager; MFA and phishing-resistant authenticators where available; protect recovery codes.
- Data security uses classification, access control, transport/storage encryption, retention, secure disposal, and tested restores.
- Physical protections: inventory, locks, visitor controls, secure media, clean desk, equipment handling.

### 3. Software troubleshooting
- App crash/slow: reproduce, note scope/version, inspect logs/resources/dependencies, compare clean profile, update or safely roll back.
- OS startup/performance: startup items, disk/RAM pressure, driver/patch change, services, logs, recovery.
- Mobile: permissions, storage, network, MDM policy, app version, battery, synchronization.
- Browser: extension, cache, DNS, certificate, time, proxy, policy. Do not disable certificate validation as a workaround.
- Preserve data before destructive reset/reinstall; state recovery plan.

### 4. Operational procedures
- Safety: ESD, battery, electrical, lifting, ventilation, chemical, fire, manufacturer procedures.
- Change control: reason, scope, risk, backup, approval, window, implementation, verification, rollback, record.
- Ticket: asset, symptom, evidence, hypothesis, change, outcome, user communication, follow-up.
- Backups: multiple copies/media and an isolated or offsite copy are useful; protection is only proven by restore tests.
- Practice privacy, consent, chain of custody where required, clear language, and accurate status.

## A+ applied project
Write a support ticket for a laptop that cannot print. Include intake questions, path diagram, ranked hypotheses, three low-risk tests, fix and rollback, verification checklist, and a short user summary. Do not reinstall drivers before identifying which layer failed.

## Official domain weights

A+ Core 1: Mobile Devices 13%, Networking 23%, Hardware 25%, Virtualization and Cloud Computing 11%, Hardware and Network Troubleshooting 28%. Core 2: Operating Systems 28%, Security 28%, Software Troubleshooting 23%, Operational Procedures 21%. Use weights to plan review; do not omit low-weight topics.
