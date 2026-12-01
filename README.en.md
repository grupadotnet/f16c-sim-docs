> 🌐 **Language / Język:** [Polski](README.md) | **English**

# f-16-sim

Hardware, interface, and wiring documentation repository for the **F-16C Block 50/52 Flight Simulator (`AF 03-0056`)**, maintained as an [Obsidian](https://obsidian.md/) vault using **Markdown**, **Excalidraw**, and **Mermaid**.

## Completion Progress (Wiring M0–M5)

<!-- PROGRESS:START -->
**Overall Progress (M0–M5):** `░░░░░░░░░░░░░░░░░░░░` **0%** (0 / 112 tasks)

| Readiness Gate | Progress | Completed |
|---|---|---:|
| **First Flight (M0–M1)** | `░░░░░░░░░░░░` 0% | 0 / 35 |
| **Cold Start & Nav (M0–M2)** | `░░░░░░░░░░░░` 0% | 0 / 62 |
| **Combat Ready (M0–M3)** | `░░░░░░░░░░░░` 0% | 0 / 78 |

| Milestone | Progress | Tasks |
|---|---|---:|
| [**M0** — Power, PC & Infrastructure](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-0-m0--power-pc--core-infrastructure) | `░░░░░░░░░░░░░░░░` 0% | 0 / 12 |
| [**M1** — Minimum Viable Flight](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-1-m1--minimum-viable-flight-hot-start-takeoff-fly-land) | `░░░░░░░░░░░░░░░░` 0% | 0 / 23 |
| [**M2** — Cold-Start, Avionics & Nav](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-2-m2--cold-start-avionics-navigation--autopilot) | `░░░░░░░░░░░░░░░░` 0% | 0 / 27 |
| [**M3** — Combat, Sensors & HOTAS](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-3-m3--combat-sensors--tactical-hotas) | `░░░░░░░░░░░░░░░░` 0% | 0 / 16 |
| [**M4** — Polish, Lighting & Sim Ops](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-4-m4--polish-lighting-secondary-controls--sim-convenience) | `░░░░░░░░░░░░░░░░` 0% | 0 / 21 |
| [**M5** — Backups & Preflight Tests](F-16C%20Block%2050-52%20Wiring%20Milestones.md#milestone-5-m5--backups-emergencies--preflight-tests-low-priority) | `░░░░░░░░░░░░░░░░` 0% | 0 / 13 |

<sub>Counts leaf wiring check tasks across M0–M5 (M6 Out of Scope is excluded). In Obsidian, bars update live via Dataview; refresh these README tables with `python3 scripts/update_progress.py`.</sub>
<!-- PROGRESS:END -->

## Repository Structure

```text
.
├── F-16C Block 50-52 Kokpit.md                        # Master module index (PL) + overview & per-zone wireable Mermaid diagrams
├── F-16C Block 50-52 Cockpit.md                       # Master module index (EN) + overview & per-zone wireable Mermaid diagrams
├── F-16C Block 50-52 Kamienie Milowe Okablowania.md   # Prioritized wiring-check milestones & tasks (PL, M0–M6)
├── F-16C Block 50-52 Wiring Milestones.md             # Prioritized wiring-check milestones & tasks (EN, M0–M6)
├── Excalidraw/
│   ├── F-16C Block 50-52 Cockpit.excalidraw.md   # Interactive cockpit overview (Ctrl+Click any module to drill down)
│   └── Modules/                                  # 43 per-module Excalidraw drawings with individual wireable interfaces
├── photos/                                   # Reference photos of the physical cockpit, panels, wiring, and checklists
├── scripts/
│   ├── milestone-progress/                   # Live Obsidian milestone progress bars (DataviewJS + CSS)
│   └── update_progress.py                    # Sync script for README progress tables & PL/EN checkboxes
├── .gitignore                                # Ignores local Obsidian workspace/plugins/themes and OS/editor clutter
├── README.md                                 # Project documentation (Polish — default)
└── README.en.md                              # Project documentation (English)
```

> **Note:** The Excalidraw diagrams in `Excalidraw/` are shared between the Polish and English docs as a single source of truth so wiring edits never drift out of sync.

---

## Setup (Obsidian)

1. Clone this repository and open the folder as a vault in [Obsidian](https://obsidian.md/).
2. Enable Community Plugins (`Settings → Community plugins → Turn on community plugins`).
3. Install the following plugins from the Community Plugins browser:
   - **Excalidraw** (`obsidian-excalidraw-plugin`)
   - **Excalidraw Extras** (`excalidraw-extras`)
   - **Dataview** (`dataview`) — turn on **Enable JavaScript Queries** (`Settings → Dataview → Enable JavaScript Queries`) for live progress bars in the milestone docs
   - **Git** (`obsidian-git`) *(optional, for syncing commits directly from Obsidian)*

> Local plugin binaries (`.obsidian/plugins/`), themes, and UI state (`.obsidian/workspace.json`) are ignored via `.gitignore` to keep git history clean and avoid merge conflicts.

### Recommended `Git` (`obsidian-git`) Plugin Settings for Teams
1. Make sure your Git identity and cached credentials (SSH or HTTPS + `gh auth setup-git` / credential helper) are configured:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
2. In **Settings → Git**, set:
   - **Auto pull on boot:** `ON`
   - **Auto pull interval:** `5–10 min` *(optional)*
   - **Auto commit-and-sync interval:** `0` *(manual commits keep history clean and avoid Excalidraw merge conflicts)*
   - **Pull before push:** `ON`
   - **Changed files count in status bar:** `ON`

---

## Working with the Diagrams

### 1. Cockpit Overview → Per-Module Wiring (Excalidraw)
- Start with [F-16C Block 50-52 Cockpit.md](F-16C%20Block%2050-52%20Cockpit.md) or open [Excalidraw/F-16C Block 50-52 Cockpit.excalidraw.md](Excalidraw/F-16C%20Block%2050-52%20Cockpit.excalidraw.md) in Excalidraw view.
- **Ctrl+Click** any module block to jump directly to its per-module drawing in `Excalidraw/Modules/`.
- Inside each per-module drawing:
  - Every physical interface (switch, button, rotary, pot, LED, gauge, display, bus/power port) is its own connectable block.
  - Drop controller / MCU / I/O expander / bus blocks into the dashed workspace on the right and connect arrows directly to individual interfaces.
  - **Ctrl+Click** the green `Photo:` button to open the matching reference photo in `photos/`, or `← Back to Cockpit Overview` to return.

### 2. Color & Border Conventions
- **Blue (`DIN`)** — Digital inputs (switches, pushbuttons, hats)
- **Teal (`ROT`)** — Rotary switches & encoders
- **Purple (`AIN`)** — Analog inputs (potentiometers, thumbwheels, axes)
- **Orange (`OUT`)** — Outputs (LEDs, annunciators, gauges, displays, backlighting)
- **Gray (`BUS/PWR`)** — Connectors, power, USB/Ethernet/video buses
- **Dashed border** — Partially populated or not-yet-mounted hardware (e.g., CMDS blank plate, ACES II seat bay, Side Stick)

### 3. Mermaid Diagrams
[F-16C Block 50-52 Cockpit.md](F-16C%20Block%2050-52%20Cockpit.md) includes both an overview Mermaid diagram and **8 per-zone Mermaid diagrams** where every individual interface has its own node ID (e.g., `icp_1`, `footwell_1`, `mfs_ctrl_2_1`), ready to wire up with `-->` arrows or import into Excalidraw via **Insert → Mermaid to Excalidraw**.

---

## Simulator Compatibility (Falcon BMS / DCS World)

This cockpit matches the **F-16C Block 50/52 (CCIP)** layout (originally built for **Falcon BMS**), which aligns directly with **DCS World's F-16C Viper**:
- **Inputs (Switches, HOTAS, Rudder):** USB HID devices (TQS throttle, rudder pedals) bind natively in DCS; Ethernet/serial I/O boards (e.g., PoKeys57E / PSCockpit) can be bridged via **DCS-BIOS** or **`Export.lua`**.
- **Displays (MFDs, RWR, DED/PFL, Center Pedestal, HUD):** Exported natively via `MonitorSetup.lua`; analog center-pedestal instruments can be rendered via **Helios**.
- **Stepper Gauges & LEDs (Engine, HYD, EPU, Caution Panel):** Driven by replacing Falcon BMS Shared Memory telemetry with **DCS-BIOS** / **`Export.lua`**.
- **Pre-DCS Checklist:** Mount Side Stick Controller (SSC) and ACES II seat, verify nose-bay PC specs (GPU / 32–64 GB RAM / SSD), and inventory existing I/O boards.
