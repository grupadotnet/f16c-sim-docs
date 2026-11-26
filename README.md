> 🌐 **Language / Język:** **English** | [Polski](README.pl.md)

# f-16-sim

Hardware, interface, and wiring documentation repository for the **F-16C Block 50/52 Flight Simulator (`AF 03-0056`)**, maintained as an [Obsidian](https://obsidian.md/) vault using **Markdown**, **Excalidraw**, and **Mermaid**.

## Repository Structure

```text
.
├── F-16C Block 50-52 Cockpit.md              # Master module index + overview & per-zone wireable Mermaid diagrams
├── Excalidraw/
│   ├── F-16C Block 50-52 Cockpit.excalidraw.md   # Interactive cockpit overview (Ctrl+Click any module to drill down)
│   └── Modules/                                  # 43 per-module Excalidraw drawings with individual wireable interfaces
├── photos/                                   # Reference photos of the physical cockpit, panels, wiring, and checklists
├── .gitignore                                # Ignores local Obsidian workspace/plugins/themes and OS/editor clutter
└── README.md
```

## Setup (Obsidian)

1. Clone this repository and open the folder as a vault in [Obsidian](https://obsidian.md/).
2. Enable Community Plugins (`Settings → Community plugins → Turn on community plugins`).
3. Install the following plugins from the Community Plugins browser:
   - **Excalidraw** (`obsidian-excalidraw-plugin`)
   - **Excalidraw Extras** (`excalidraw-extras`)
   - **Git** (`obsidian-git`) *(optional, for syncing commits directly from Obsidian)*

> Local plugin binaries (`.obsidian/plugins/`), themes, and UI state (`.obsidian/workspace.json`) are ignored via `.gitignore` to keep git history clean and avoid merge conflicts.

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
