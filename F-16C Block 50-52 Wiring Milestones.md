> 🌐 **Language / Język:** **English** | [[F-16C Block 50-52 Kamienie Milowe Okablowania|Polski]]
> ⬅️ **Back to Master Index:** [[F-16C Block 50-52 Cockpit]]

# F-16C Block 50/52 — Wiring Check Milestones & Tasks

Prioritized wiring inspection, continuity verification, and I/O mapping milestones covering all **43 cockpit modules** from [[F-16C Block 50-52 Cockpit]].

> [!tip] How to use this checklist
> Work through milestones in order (**M0 → M1 → M2 → M3**). As you trace each wire or verify a board/pin, open the linked `.excalidraw` module diagram (**Ctrl+Click**), draw the connection to its controller block, and check off the task below.
>
> **Fastest path to first flight:** Complete **M0 + M1** for hot-start flight, then **M2** for full cold-start & navigation, and **M3** for combat. **M5** and **M6** can wait indefinitely.

## Completion Progress

```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "dashboard", lang: "en" });
```

## Milestone Roadmap

```mermaid
flowchart LR
    M0["<b>M0: Power, PC & Buses</b><br/>Safe power-up & I/O inventory"]
    M1["<b>M1: Flyable Minimum</b><br/>Controls, HUD, Pedestal, Gear"]
    M2["<b>M2: Cold Start & Nav</b><br/>ELEC/JFS/Avionics, ICP, MFDs, Gauges"]
    M3["<b>M3: Combat & Sensors</b><br/>HOTAS, Armament, SNSR, RWR/TWA"]
    M4["<b>M4: Polish & Sim Ops</b><br/>HUD Ctrl, Lighting, Audio, Sim Keys"]
    M5["<b>M5: Backups & Tests</b><br/>Backup UHF/TACAN, Trim, BITs"]
    M6["<b>M6: Skip / Cosmetic</b><br/>Dead IRL Block 50 or unmodeled"]

    M0 --> M1 --> M2 --> M3 --> M4 --> M5
    M5 -. "Out of Scope" .- M6
```

---

## Milestone 0 (M0) — Power, PC & Core Infrastructure
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M0", lang: "en" });
```
**Goal:** Safe mains/DC power distribution, working sim PC, all displays detected, and a complete inventory of USB/Ethernet I/O controllers before touching cockpit panels.

**Exit Criteria (Definition of Done):**
- Mains 230V AC & DC PSU rails verified with multimeter before energizing panels
- Sim PC boots cleanly and enumerates all existing USB/Ethernet I/O boards
- Every cockpit video display shows a clean test image from Windows

### Wiring Check Tasks
- [ ] **Mains & DC PSU** — [[Simulator Infrastructure and Nose Bay.excalidraw|Sim Infrastructure]]:
  - [ ] `sim_infra_3` `[BUS/PWR]` Inspect 230V AC blue CEE inlet, grounding, breaker/power strip
  - [ ] `sim_infra_4` `[BUS/PWR]` Measure Under-Seat DC PSU output rails (5V / 12V / 24V) and trace power distribution buses
  - [ ] `sim_infra_9` `[OUT]` Verify Under-Seat Cooling Fan power & airflow
- [ ] **Custom Power Switching** — [[MFS CONTROL II Panel.excalidraw|MFS CONTROL II]]:
  - [ ] `mfs_ctrl_2_6`, `mfs_ctrl_2_7`, `mfs_ctrl_2_8` `[DIN]` Trace `PWR 1`, `PWR 2`, and `PWR 1/2` selector wiring to verify which rails/devices they energize
- [ ] **Compute & I/O Backbone** — [[Simulator Infrastructure and Nose Bay.excalidraw|Sim Infrastructure]]:
  - [ ] `sim_infra_1` `[BUS/PWR]` Boot Main Sim PC and record CPU / GPU / RAM / SSD specs
  - [ ] `sim_infra_2` `[BUS/PWR]` Verify 5-Port Ethernet Switch power and link LEDs to PC & Ethernet I/O boards (PoKeys57E / PSCockpit / etc.)
  - [ ] `sim_infra_10` `[BUS/PWR]` Label and map all USB hubs, serial adapters, and main I/O controller boards
- [ ] **Video & Audio Distribution**:
  - [ ] `sim_infra_5` `[BUS/PWR]` Verify HUD VGA Video Converter power and signal path
  - [ ] `sim_infra_6` `[BUS/PWR]` Trace all MFD / Center Pedestal / RWR / DED / External monitor cables
  - [ ] `sim_infra_8` `[OUT]` Verify Under-Seat Audio Amplifier & Speaker wiring
  - [ ] [[AUDIO POWER and ENVIRONMENT Panel.excalidraw|AUDIO POWER & ENV]]: `audio_env_sim_1`–`3` (`AUDIO POWER` toggle, LED, Master VOL)
- [ ] **OS Pointer Control** — [[MFS CONTROL I Panel.excalidraw|MFS CONTROL I]]:
  - [ ] `mfs_ctrl_1_1`–`2` `[AIN/BUS]` Verify Trackball USB HID enumerates and moves cursor

---

## Milestone 1 (M1) — Minimum Viable Flight *(Hot-Start Takeoff, Fly, Land)*
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M1", lang: "en" });
```
**Goal:** Everything strictly required to take off, fly, and land a hot-started F-16C in DCS World or Falcon BMS.

**Exit Criteria (Definition of Done):**
- Pitch, roll, yaw, toe brakes, throttle, idle detent, and speedbrake respond smoothly in Windows Game Controllers / sim
- HUD and Center Pedestal LCD render live flight symbology
- Landing gear handle, gear LEDs, parking brake, and NWS work reliably

> [!important]
> **Top Hardware Blocker:** [[Side Stick Controller SSC.excalidraw|Side Stick Controller (SSC)]] and [[ACES II Seat Bay.excalidraw|ACES II Seat]] are currently **not mounted**. Mounting a working stick is required to close M1.

### Wiring Check Tasks
- [ ] **Side Stick Controller (Flight Core)** — [[Side Stick Controller SSC.excalidraw|Side Stick (SSC)]] `[NOT MOUNTED]`:
  - [ ] Mount stick hardware and verify USB / controller interface
  - [ ] `sidestick_1`, `sidestick_2` `[AIN]` Verify Pitch & Roll axes (calibration & zero deadzone)
  - [ ] `sidestick_5` `[DIN]` Verify TRIM 4-way hat
  - [ ] `sidestick_11` `[DIN]` Verify NWS / A-R DISC / MSL STEP button *(needed for taxi steering)*
  - [ ] `sidestick_10` `[DIN]` Verify Paddle switch (A/P override)
- [ ] **Throttle Quadrant (Flight Core)** — [[Throttle Quadrant TQS.excalidraw|Throttle Quadrant (TQS)]]:
  - [ ] `throttle_10` `[BUS/PWR]` Inspect USB / gameport cable and controller enumeration
  - [ ] `throttle_1` `[AIN]` Verify Main Throttle axis (full idle-to-AB range, no jitter)
  - [ ] `throttle_2` `[DIN]` Verify Idle Cutoff detent switch & release mechanics
  - [ ] `throttle_6` `[DIN]` Verify `SPD BRK` 3-pos slide switch (OPEN / OFF / CLOSE)
- [ ] **Rudder Pedals & Brakes** — [[Footwell and Rudder Pedals.excalidraw|Footwell & Rudder Pedals]]:
  - [ ] `footwell_4` `[BUS/PWR]` Inspect USB / controller cable
  - [ ] `footwell_1` `[AIN]` Verify Rudder Yaw axis
  - [ ] `footwell_2`, `footwell_3` `[AIN]` Verify Left & Right Toe Brake axes
- [ ] **Head-Up Display** — [[HUD.excalidraw|HUD]]:
  - [ ] `hud_3` `[BUS/PWR]` Check HUD projector power & cooling fan
  - [ ] `hud_2` `[OUT]` Verify VGA video input via converter box
  - [ ] `hud_1` `[OUT]` Check combiner glass alignment & focus
- [ ] **Center Pedestal Primary Instruments** — [[Center Pedestal.excalidraw|Center Pedestal]]:
  - [ ] `center_pedestal_1` `[OUT]` Verify Center Pedestal LCD screen (ASI, ALT, AOA, ADI, VVI, EHSI)
  - [ ] `center_pedestal_2`, `center_pedestal_3` `[ROT]` Verify EHSI `HDG` & `CRS` rotary encoders
- [ ] **Landing Gear & Ground Handling** — [[Landing Gear and Stores Panel.excalidraw|Landing Gear & Stores]]:
  - [ ] `lg_panel_3` `[DIN]` Verify LG Handle microswitches (UP / DN)
  - [ ] `lg_panel_5`, `lg_panel_4` `[OUT]` Test 3x Green Gear LEDs & Red Handle Warning LED
  - [ ] `lg_panel_9` `[DIN]` Verify `PARKING BRAKE / ANTI-SKID` 3-pos toggle
  - [ ] `lg_panel_10` `[DIN]` Verify `STORES CONFIG` (CAT I / CAT III)
  - [ ] `lg_panel_12` `[DIN]` Verify `LIGHTS` (LANDING / OFF / TAXI)
  - [ ] `lg_panel_13` `[OUT]` Verify `SPEED BRAKE` indicator window

---

## Milestone 2 (M2) — Cold-Start, Avionics, Navigation & Autopilot
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M2", lang: "en" });
```
**Goal:** Full cold-and-dark ramp start, INS alignment, ICP/DED control, both MFDs operational, autopilot, and working engine/fuel/fault telemetry.

**Exit Criteria (Definition of Done):**
- Complete cold-and-dark start executed purely from physical switches (no keyboard/mouse needed)
- RPM, FTIT, fuel, hydraulics, DED, PFL, and active caution lights mirror simulator telemetry
- Both MFDs display exported pages and all 40 OSB buttons register cleanly

### Wiring Check Tasks
- [ ] **Electrical & EPU Startup** — [[EPU and ELEC Panels.excalidraw|EPU & ELEC]]:
  - [ ] `epu_elec_3` `[DIN]` Verify `MAIN PWR` 3-pos toggle (MAIN PWR / BATT / OFF)
  - [ ] `epu_elec_1` `[DIN]` Verify `EPU` guarded 3-pos toggle (ON / NORM / OFF)
  - [ ] `epu_elec_4` `[DIN]` Verify `CAUTION RESET` pushbutton
- [ ] **Engine Start** — [[ENG and JET START Panel.excalidraw|ENG & JET START]]:
  - [ ] `eng_start_1` `[DIN]` Verify `JFS` 3-pos toggle (START 1 / OFF / START 2)
  - [ ] `eng_start_2` `[OUT]` Test `JFS RUN` green indicator LED
- [ ] **Avionics Power & INS** — [[AVIONICS POWER and CH 1-4 Panel.excalidraw|AVIONICS POWER]]:
  - [ ] `avionics_pwr_1`–`4`, `6`–`7` `[DIN]` Verify `MMC`, `ST STA`, `MFD`, `UFC`, `GPS`, `DL` toggles *(skip `MAP` — see M6)*
  - [ ] `avionics_pwr_8` `[ROT]` Verify `INS` 7-pos rotary (all 7 positions read uniquely)
  - [ ] `avionics_pwr_9` `[ROT]` Verify `MIDS LVT` switch (OFF / ON / ZERO)
- [ ] **Core Fuel, ECS, O₂ & CNI Switches**:
  - [ ] [[FUEL Panel.excalidraw|FUEL]]: `fuel_panel_2` `[ROT]` (`ENG FEED` 4-pos — verify `NORM`), `fuel_panel_1` `[DIN]` (`AIR REFUEL`)
  - [ ] [[AIR COND Panel.excalidraw|AIR COND]]: `air_cond_2` `[ROT]` (`AIR SOURCE` 4-pos — verify `NORM`)
  - [ ] [[OXYGEN REGULATOR Panel.excalidraw|OXYGEN REGULATOR]]: `oxygen_reg_3` `[DIN]` (`SUPPLY` PBG / ON / OFF — required for high-altitude BMS)
  - [ ] [[AUX COMM Panel.excalidraw|AUX COMM]]: `aux_comm_1` `[DIN]` (`CNI` BACKUP / UFC), `aux_comm_2` `[ROT]` (`IFF MASTER` 5-pos)
- [ ] **Integrated Control Panel (ICP)** — [[ICP.excalidraw|ICP]]:
  - [ ] `icp_1`–`6` `[DIN]` Verify top row: `COM 1`, `IFF`, `COM 2`, `LIST`, `A-A`, `A-G`
  - [ ] `icp_7`–`10` `[DIN]` Verify 12-key keypad (`0`–`9`, `RCL`, `ENTR`) and `WX`
  - [ ] `icp_11`, `icp_12` `[DIN]` Verify DED Inc/Dec rocker and DCS 4-way Dobber (RTN / SEQ / UP / DN)
  - [ ] `icp_13` `[DIN]` Verify `DRIFT C/O / NORM / WARN RESET` 3-pos toggle
  - [ ] `icp_16` `[AIN]` Verify `SYM` left thumbwheel pot + OFF switch *(powers HUD on)*
- [ ] **Right Glare Shield (DED & Clock)** — [[Right Glare Shield and DED.excalidraw|Right Glare Shield & DED]]:
  - [ ] `glare_right_3` `[OUT]` Verify DED / PFL display window signal & readability
  - [ ] `glare_right_1` `[OUT]` Verify round upper-right gauge window (Fuel Flow / Clock)
- [ ] **Multi-Function Displays** — [[Left MFD.excalidraw|Left MFD]] & [[Right MFD.excalidraw|Right MFD]]:
  - [ ] `left_mfd_1`, `right_mfd_1` `[OUT]` Verify both LCD screens & video export alignment
  - [ ] `left_mfd_2`–`5`, `right_mfd_2`–`5` `[DIN]` Test all 40 OSB pushbuttons (OSB 1–20 on left & right)
- [ ] **Autopilot** — [[MISC Armament Panel.excalidraw|MISC / Armament]]:
  - [ ] `misc_panel_9` `[DIN]` Verify `ROLL` 3-pos toggle (HDG SEL / ATT HOLD / STRG SEL)
  - [ ] `misc_panel_10` `[DIN]` Verify `PITCH` 3-pos toggle (ALT HOLD / A/P OFF / ATT HOLD)
- [ ] **Engine & Right Aux Stepper Gauges**:
  - [ ] [[Engine Gauges.excalidraw|Engine Gauges]]: `engine_gauges_3` (`RPM %` — priority for 20% start), `engine_gauges_4` (`FTIT`), `engine_gauges_2` (`NOZ POS`), `engine_gauges_1` (`OIL`) `[OUT]`
  - [ ] [[Right Aux Gauges.excalidraw|Right Aux Gauges]]: `right_aux_gauges_1` (`FUEL TOTAL`), `right_aux_gauges_2`–`3` (`HYD A` / `HYD B`), `right_aux_gauges_4` (`EPU FUEL %`) `[OUT]`
- [ ] **Caution Panel & PFL** — [[Caution Light Panel and PFL.excalidraw|Caution Light Panel & PFL]]:
  - [ ] `caution_panel_1` `[OUT]` Verify PFL rectangular LCD display
  - [ ] `caution_panel_2`–`9` `[OUT]` Test all active caution light tiles (LED matrix / driver board mapping)

---

## Milestone 3 (M3) — Combat, Sensors & Tactical HOTAS
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M3", lang: "en" });
```
**Goal:** Full air-to-air and air-to-ground combat capability (radar, targeting pods, weapons employment, RWR/threat warning, HMCS).

**Exit Criteria (Definition of Done):**
- All combat HOTAS hats, trigger, pickle, and radar cursor mapped and verified
- Master Arm, Laser Arm, FCR, RDR ALT, and hardpoint power switches verified
- RWR display, TWP buttons/LEDs, TWA buttons/LEDs, and HMCS dimmer verified

### Wiring Check Tasks
- [ ] **Combat Stick Inputs** — [[Side Stick Controller SSC.excalidraw|Side Stick (SSC)]]:
  - [ ] `sidestick_3`, `sidestick_4` `[DIN]` Verify Trigger Stage 1 & 2 and Weapon Release (Pickle)
  - [ ] `sidestick_6`, `sidestick_7`, `sidestick_8` `[DIN]` Verify TMS, DMS, and CMS (4-way + push) hats
  - [ ] `sidestick_9` `[DIN]` Verify EXPAND / FOV pinky switch
- [ ] **Combat Throttle Inputs** — [[Throttle Quadrant TQS.excalidraw|Throttle Quadrant (TQS)]]:
  - [ ] `throttle_8`, `throttle_9` `[AIN/DIN]` Verify RDR CURSOR X/Y microstick & push switch
  - [ ] `throttle_5` `[DIN]` Verify `DOGFIGHT / MRM` 3-pos slide switch
  - [ ] `throttle_4`, `throttle_3` `[AIN]` Verify `ANT ELEV` and `MAN RNG / UNCAGE` (+ push) pots
  - [ ] `throttle_7` `[DIN]` Verify `COMMS` 4-way hat (UHF / VHF / IFF IN / IFF OUT)
- [ ] **Armament & Sensor Power**:
  - [ ] [[MISC Armament Panel.excalidraw|MISC / Armament]]: `misc_panel_6` (`MASTER ARM`), `misc_panel_2` (`LASER ARM`), `misc_panel_1` (`RF`), `misc_panel_3`–`4` (`ECM` button + LED), `misc_panel_5` (`ALT REL`)
  - [ ] [[SNSR PWR and NUCLEAR CONSENT Panel.excalidraw|SNSR PWR]]: `snsr_nuke_3` (`FCR`), `snsr_nuke_4` (`RDR ALT`), `snsr_nuke_1` (`LEFT HDPT`), `snsr_nuke_2` (`RIGHT HDPT`)
  - [ ] [[Landing Gear and Stores Panel.excalidraw|Landing Gear & Stores]]: `lg_panel_1` (`EMER STORES JETTISON`), `lg_panel_7` (`GND JETT ENABLE`)
- [ ] **RWR, TWP, TWA & HMCS**:
  - [ ] [[Left Glare Shield and RWR.excalidraw|Left Glare Shield & RWR]]: `glare_left_1` (RWR scope), `glare_left_2` (`RWR INT`), `glare_left_3`–`8` (6x TWP buttons + LEDs)
  - [ ] [[TWA and HMCS Strip.excalidraw|TWA & HMCS Strip]]: `twa_hmcs_1`–`4` (4x TWA buttons + LEDs), `twa_hmcs_5` (`TWA DIM`), `twa_hmcs_8` (`SYM INT` HMCS)
- [ ] **Planned Combat Hardware Upgrades** *(future — not yet mounted)*:
  - [ ] [[TWA and HMCS Strip.excalidraw|TWA & HMCS]]: `twa_hmcs_9` (Replace blank plate with CMDS panel)
  - [ ] [[HUD.excalidraw|HUD]]: `hud_4`–`5` (AOA & AR/NWS brow indexers)
  - [ ] [[Left Glare Shield and RWR.excalidraw|Left Glare Shield]]: `glare_left_9` (MASTER CAUTION eyebrow strip)
  - [ ] [[Right Glare Shield and DED.excalidraw|Right Glare Shield]]: `glare_right_4` (Right brow warning lamps)

---

## Milestone 4 (M4) — Polish, Lighting, Secondary Controls & Sim Convenience
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M4", lang: "en" });
```
**Goal:** Complete physical cockpit ergonomics, panel backlighting/dimming, audio volumes, HUD preferences, and custom simulator shortcut panels.

**Exit Criteria (Definition of Done):**
- Backlighting bus and interior dimming pots cleanly control panel illumination
- Secondary HUD, MFD, pedestal, audio, and lighting switches verified
- Custom sim shortcut buttons and environment controls mapped

### Wiring Check Tasks
- [ ] **HUD & Display Fine Controls**:
  - [ ] [[HUD Control Panel.excalidraw|HUD Control Panel]]: `hud_ctrl_1`–`8` (`SCALES`, `FPM`, `DED DATA`, `DEPR RET`, `VELOCITY`, `ALT`, `BRT`, `TEST`)
  - [ ] [[ICP.excalidraw|ICP]]: `icp_14`–`15` (FLIR rocker/toggle), `icp_17`–`19` (`BRT`, `DEPR RET`, `CONT` thumbwheels)
  - [ ] [[Left MFD.excalidraw|Left MFD]] & [[Right MFD.excalidraw|Right MFD]]: `*_mfd_6`–`10` (`GAIN`, `SYM`, `CON`, `BRT` rockers & bezel LEDs)
  - [ ] [[TWA and HMCS Strip.excalidraw|TWA & HMCS]]: `twa_hmcs_6`–`7` (`VIDEO CONT` / `VIDEO BRT`)
  - [ ] [[Right Glare Shield and DED.excalidraw|Right Glare Shield]]: `glare_right_2` (Clock set knob)
- [ ] **Interior & Exterior Lighting + Backlight Bus**:
  - [ ] [[Interior LIGHTING Panel.excalidraw|Interior LIGHTING]]: `int_lighting_1`–`6` + trace/verify all module **Panel Backlighting** `[OUT]` buses & `caution_panel_10` dimming
  - [ ] [[EXT LIGHTING Panel.excalidraw|EXT LIGHTING]]: `ext_lighting_1`–`7`
- [ ] **Secondary Flight, Fuel, Audio & Status**:
  - [ ] [[Center Pedestal.excalidraw|Center Pedestal]]: `center_pedestal_4`–`5` (`INSTR MODE`, `HDG/PUSH`), `center_pedestal_7`–`8` (`FUEL QTY SEL`, `EXT FUEL TRANS`), `center_pedestal_6` (3.5mm headset jack)
  - [ ] [[AUDIO 1 and 2 Panels.excalidraw|AUDIO 1 & 2]]: `audio_panels_1`–`2` (`COMM 1/2`), `audio_panels_4`–`5` (`MSL`, `THREAT`), `audio_panels_7`–`8` (`TACAN`, `ILS`)
  - [ ] [[Landing Gear and Stores Panel.excalidraw|Landing Gear & Stores]]: `lg_panel_2` (`HOOK`), `lg_panel_6` (`DN LOCK REL`), `lg_panel_8` (`BRAKE CHAN 1/2`), `lg_panel_11` (`HORN SILENCER`)
  - [ ] [[FLT CONTROL Panel.excalidraw|FLT CONTROL]]: `flt_ctrl_4`–`5` (`BIT` + LED), `flt_ctrl_6` (`FLCS RESET`)
  - [ ] [[MPO Panel.excalidraw|MPO]]: `mpo_panel_1` (`MANUAL PITCH` OVRD/NORM)
  - [ ] [[TEST and ANTI-G Panel.excalidraw|TEST & ANTI-G]]: `test_antig_4` (`PROBE HEAT`)
  - [ ] [[ANTI-ICE and ANT SEL Panel.excalidraw|ANTI-ICE & ANT SEL]]: `anti_ice_ant_1` (`ENGINE ANTI-ICE`)
  - [ ] [[EPU and ELEC Panels.excalidraw|EPU & ELEC]]: `epu_elec_2`, `epu_elec_5`–`6` (EPU & ELEC status LEDs)
  - [ ] [[ZEROIZE and VOICE MESSAGE Panel.excalidraw|ZEROIZE & VOICE]]: `zeroize_voice_2` (`VOICE MESSAGE` / INHIBIT)
- [ ] **Seat Bay (when ACES II is mounted)**:
  - [ ] [[ACES II Seat Bay.excalidraw|ACES II Seat Bay]]: `seat_bay_1` (Ejection handle), `seat_bay_2` (Seat arming lever)
- [ ] **Custom Simulator Convenience Panels**:
  - [ ] [[DTU and Sim Keys Panel.excalidraw|DTU & Sim Keys]]: `dtu_keys_2`–`6` (`Enter`, `N`, `R`, `Esc`, `15`)
  - [ ] [[MFS CONTROL II Panel.excalidraw|MFS CONTROL II]]: `mfs_ctrl_2_1`–`5` (Macro buttons `21`–`25`)
  - [ ] [[AUDIO POWER and ENVIRONMENT Panel.excalidraw|AUDIO POWER & ENV]]: `audio_env_sim_4`–`6` (Environment toggles & LCD)
  - [ ] [[AVIONICS POWER and CH 1-4 Panel.excalidraw|AVIONICS POWER]]: `avionics_pwr_10`–`13` (Custom `CH 1`–`CH 4` pots/toggles)

---

## Milestone 5 (M5) — Backups, Emergencies & Preflight Tests *(Low Priority)*
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M5", lang: "en" });
```
**Goal:** Wire remaining real-world backup panels, manual overrides, and pre-flight self-test switches for full checklist realism.

### Wiring Check Tasks
- [ ] [[UHF Radio Panel.excalidraw|UHF Backup Radio]]: `uhf_panel_1`–`9` (all backup frequency dials, preset knob, displays, function/mode/vol/squelch)
- [ ] [[AUX COMM Panel.excalidraw|AUX COMM]]: `aux_comm_3`–`7` (IFF Mode 4 toggles & backup TACAN thumbwheels/mode)
- [ ] [[MANUAL TRIM Panel.excalidraw|MANUAL TRIM]]: `manual_trim_1`–`4` (`TRIM/AP DISC`, pitch/roll/yaw trim pots)
- [ ] [[FLT CONTROL Panel.excalidraw|FLT CONTROL]]: `flt_ctrl_1` (`ALT FLAPS`), `flt_ctrl_2` (`DIGITAL BACKUP`), `flt_ctrl_7` (`LE FLAPS LOCK`)
- [ ] [[ENG and JET START Panel.excalidraw|ENG & JET START]]: `eng_start_5` (`ENG CONT` PRI/SEC)
- [ ] [[FUEL Panel.excalidraw|FUEL]]: `fuel_panel_4` (`FUEL MASTER` — keep guarded `MASTER`)
- [ ] [[TEST and ANTI-G Panel.excalidraw|TEST & ANTI-G]]: `test_antig_1`–`3`, `test_antig_5`–`7` (`FIRE & OHEAT`, `OXY QTY`, `MAL & IND LTS`, `EPU/GEN`, `FLCS PWR` + A–D LEDs)
- [ ] [[OXYGEN REGULATOR Panel.excalidraw|OXYGEN REGULATOR]]: `oxygen_reg_1`–`2`, `oxygen_reg_4`–`6` (`EMER/TEST MASK`, `100% O2`, flow blinker, pressure gauge, `OBOGS BIT`)
- [ ] [[AUDIO 1 and 2 Panels.excalidraw|AUDIO 1 & 2]]: `audio_panels_3` (`SEC VOICE`), `audio_panels_6` (`INTERCOM`), `audio_panels_9` (`HOT MIC/CIPHER`), `audio_panels_10` (`IFF/VOICE/AI/GUARD`)
- [ ] [[AVTR and CTVS Panel.excalidraw|AVTR & CTVS]]: `avtr_ctvs_1`–`4` (optional BMS recording only)
- [ ] [[Center Pedestal.excalidraw|Center Pedestal]]: `center_pedestal_9` (mechanical rudder pedal adjust handle)
- [ ] [[ACES II Seat Bay.excalidraw|ACES II Seat Bay]]: `seat_bay_3` (Emergency O₂ ring), `seat_bay_4` (Seat height adjust)
- [ ] [[DTU and Sim Keys Panel.excalidraw|DTU & Sim Keys]]: `dtu_keys_1` (DTC receptacle cartridge sensor)

---

## Milestone 6 (M6) — Skip / Cosmetic / Dead Hardware *(Out of Scope)*
Do **not** spend wiring or debugging time here — these are unsimulated in DCS/BMS and/or non-functional on a real F-16C Block 50/52:

| Module | Interface IDs | Reason to Skip |
|---|---|---|
| [[KY-58 Secure Voice Panel.excalidraw\|KY-58 Secure Voice]] | `ky58_panel_1`–`5` | Crypto voice not modeled in sim |
| [[SNSR PWR and NUCLEAR CONSENT Panel.excalidraw\|SNSR PWR & NUCLEAR]] | `snsr_nuke_5`, `snsr_nuke_6` | `NUCLEAR CONSENT` & `PLAIN/CRAD 1/2` unused on standard Block 50 IRL & unsimulated |
| [[AVIONICS POWER and CH 1-4 Panel.excalidraw\|AVIONICS POWER]] | `avionics_pwr_5` | `MAP` switch — legacy provision, dead IRL Block 50/52 & sim |
| [[ENG and JET START Panel.excalidraw\|ENG & JET START]] | `eng_start_3`, `eng_start_4` | `BUC` & `STARTING FUEL` — early F-16A/B PW-200 relics, unused on Block 50/52 |
| [[FLT CONTROL Panel.excalidraw\|FLT CONTROL]] | `flt_ctrl_3` | `MANUAL TF FLYUP` — Block 40 TFR pod only |
| [[MISC Armament Panel.excalidraw\|MISC / Armament]] | `misc_panel_7`, `misc_panel_8` | `ADV MODE` — Block 40 TFR pod only |
| [[ZEROIZE and VOICE MESSAGE Panel.excalidraw\|ZEROIZE & VOICE]] | `zeroize_voice_1` | `ZEROIZE` — crypto wipe, cosmetic in sim |
| [[AIR COND Panel.excalidraw\|AIR COND]] | `air_cond_1` | `TEMP` pot — cabin temperature unmodeled |
| [[FUEL Panel.excalidraw\|FUEL]] | `fuel_panel_3` | `TANK INERTING` — cosmetic in sim |
| [[ANTI-ICE and ANT SEL Panel.excalidraw\|ANTI-ICE & ANT SEL]] | `anti_ice_ant_2`, `anti_ice_ant_3` | `ANT SEL IFF / UHF` — cosmetic in sim |
| [[TEST and ANTI-G Panel.excalidraw\|TEST & ANTI-G]] | `test_antig_8`, `test_antig_9` | `ANTI-G TEST` & Blue G-Suit hose port — no physical G-forces |
| [[Simulator Infrastructure and Nose Bay.excalidraw\|Sim Infrastructure]] | `sim_infra_7` | 6-DOF Mini Stewart Platform demo — prop only |
| [[Caution Light Panel and PFL.excalidraw\|Caution Light Panel]] | 6 blank tiles + `ATF NOT ENGAGED` | Blank slots & Block 40 TFR lamp |
| [[TWA and HMCS Strip.excalidraw\|TWA & HMCS]] | `twa_hmcs_9` *(currently)* | Blank aluminum plate (until CMDS is installed) |
