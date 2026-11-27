# A+ hardware and mobile field notes

This page expands the Core 1 headings. Always check the vendor service manual and current objectives; specifications differ by model.

## 1. Displays

### LCD families
- **TN:** low cost/fast response in some panels, often narrower viewing angles/color.
- **IPS:** broad viewing angles and consistent color; response, contrast, and cost vary.
- **VA:** often higher native contrast; motion performance varies by panel.
- **OLED:** self-emissive pixels and deep blacks; burn-in/brightness behavior depends on model.
- **Mini-LED:** many small backlight zones behind an LCD; local dimming can improve contrast but may bloom.

Compare resolution (pixel grid), pixel density (pixels per physical length), refresh rate (updates per second), response time, color gamut, brightness, and scaling. Troubleshoot no image in order: power/status → selected input → known-good cable/port → supported resolution/refresh → adapter/dock → driver/GPU → panel.

## 2. Cables, connectors, and media

### Copper Ethernet
UTP lacks overall metallic shielding; STP/FTP variants add shielding and need correct grounding practices. T568A/B define pair order; consistent termination matters. Plenum cable is rated for air-handling spaces under local code. Coax appears in broadband/RF uses. Crimpers, strippers, punchdown tools, toner/probe, cable certifier/tester and loopback plugs answer different questions: wire map, length, tone, performance, or interface behavior.

### Fiber
Single-mode uses a narrow optical path suited to longer links; multimode supports shorter campus/data-center paths and commonly uses different optics. Connectors include LC, SC, ST. Keep end faces clean, protect eyes, respect bend radius, and match fiber type, wavelength, transceiver, and link budget. Never look into an active fiber.

### Peripheral/video/storage
USB generations and connectors have varying data/power capabilities. Thunderbolt may carry data, displays, and power. HDMI/DisplayPort/DVI/VGA differ in digital/analog support, audio, resolution, and adapters. SATA/eSATA serve storage; USB-C shape does not guarantee USB4/Thunderbolt/display support. RJ11 commonly telephony, RJ45 Ethernet, F-type coax, DB9 serial, Molex legacy power, Lightning proprietary mobile connector.

## 3. Motherboard, CPU, RAM

### Motherboard fit
Check form factor, CPU socket/chipset, firmware support, memory generation, DIMM slots, PCIe lanes/slots, M.2 key/length, SATA ports, front-panel headers, PSU connectors, fan headers, and I/O. An M.2 slot can support SATA, PCIe/NVMe, or both—verify manual.

### CPU and cooling
Compare socket, supported generation, core/thread count, cache, clock behavior, integrated graphics, TDP/thermal design, and workload. Heat sink contact, thermal compound, fan/pump connection, airflow, dust, and firmware fan profile all affect temperature. Thermal throttling is a protective behavior and a clue, not automatically a failed CPU.

### Memory
DIMM is desktop-sized; SO-DIMM is compact. DDR generations have different pinning/notches and electrical specs. ECC detects/corrects certain memory errors where platform supports it. Dual-channel operation depends on slot population and CPU/board support. Diagnose compatibility and seating before replacement; avoid mixing modules without checking capacity, speed, rank, and platform rules.

## 4. Storage, power, and peripherals

HDD failure symptoms may include noise, latency, SMART warnings; SSD failure may be silent or controller-related. Back up first and preserve evidence. Partition table (GPT/MBR), filesystem, encryption state, controller mode, and OS driver all matter. A “not initialized” prompt can destroy access to existing data if accepted carelessly.

PSU selection: capacity margin, connector compatibility, efficiency rating, rail/load needs, form factor, noise, and protection features. Do not open PSU due hazardous stored energy. UPS types differ in transfer behavior and conditioning. Printers: laser uses toner/drum/fuser; inkjet uses liquid ink/print head; thermal uses heat-sensitive media. Trace paper, consumable, connection, queue, driver, and firmware separately.

## 5. Mobile device case study

For a phone that will not sync photos: ask whether local capture works, check storage, account state, app permission, clock, network path, battery/data saver, MDM policy, and cloud quota. Test one variable at a time. Before reset or remote wipe, establish ownership, backup state, and authorization.

## 6. Troubleshooting worksheet

| Symptom | Evidence | Competing hypotheses | Safe distinguishing test | Fix/rollback | Verification |
|---|---|---|---|---|---|
| No display | power LED, fan, POST, input | monitor, cable, GPU, RAM, boot | known-good display/cable | record change | BIOS + OS display |
| No network | link, address, route, DNS | cable, VLAN, DHCP, gateway | compare peer/config | restore prior setting | app + name lookup |
| Slow disk | queue, SMART, free space | media, workload, malware | inspect health/logs | backup before work | repeat workload |
