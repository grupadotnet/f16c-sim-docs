> 🌐 **Język / Language:** **Polski** | [English](README.en.md)

# f-16-sim

Repozytorium dokumentacji sprzętowej, interfejsów oraz okablowania dla symulatora lotu **F-16C Block 50/52 (`AF 03-0056`)**, prowadzone jako vault [Obsidian](https://obsidian.md/) z wykorzystaniem **Markdown**, **Excalidraw** oraz **Mermaid**.

## Postęp prac (Okablowanie M0–M5)

<!-- PROGRESS:START -->
**Postęp ogólny (M0–M5):** `░░░░░░░░░░░░░░░░░░░░` **0%** (0 / 112 zadań)

| Etap gotowości | Postęp | Ukończono |
|---|---|---:|
| **Pierwszy lot (M0–M1)** | `░░░░░░░░░░░░` 0% | 0 / 35 |
| **Cold-Start i nawigacja (M0–M2)** | `░░░░░░░░░░░░` 0% | 0 / 62 |
| **Gotowość bojowa (M0–M3)** | `░░░░░░░░░░░░` 0% | 0 / 78 |

| Kamień milowy | Postęp | Zadania |
|---|---|---:|
| [**M0** — Zasilanie, PC i infrastruktura](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-0-m0--zasilanie-pc-i-infrastruktura-bazowa) | `░░░░░░░░░░░░░░░░` 0% | 0 / 12 |
| [**M1** — Minimum do lotu](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-1-m1--minimum-do-lotu-start-z-uruchomionym-silnikiem-lot-lądowanie) | `░░░░░░░░░░░░░░░░` 0% | 0 / 23 |
| [**M2** — Cold-Start, awionika i nawigacja](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-2-m2--rozruch-z-zimnego-kokpitu-cold-start-awionika-nawigacja-i-autopilot) | `░░░░░░░░░░░░░░░░` 0% | 0 / 27 |
| [**M3** — Walka, sensory i HOTAS](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-3-m3--walka-sensory-i-bojowy-hotas) | `░░░░░░░░░░░░░░░░` 0% | 0 / 16 |
| [**M4** — Wykończenie, oświetlenie i sim](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-4-m4--wykończenie-oświetlenie-funkcje-poboczne-i-wygoda-symulatora) | `░░░░░░░░░░░░░░░░` 0% | 0 / 21 |
| [**M5** — Systemy zapasowe i testy](F-16C%20Block%2050-52%20Kamienie%20Milowe%20Okablowania.md#kamień-milowy-5-m5--systemy-zapasowe-awaryjne-i-testy-przedlotowe-niski-priorytet) | `░░░░░░░░░░░░░░░░` 0% | 0 / 13 |

<sub>Zlicza pojedyncze zadania sprawdzenia okablowania w M0–M5 (M6 Poza zakresem jest wyłączony). W Obsidianie paski aktualizują się na żywo przez wtyczkę Dataview; w README odświeżysz je poleceniem `python3 scripts/update_progress.py`.</sub>
<!-- PROGRESS:END -->

## Struktura repozytorium

```text
.
├── F-16C Block 50-52 Kokpit.md                        # Główny spis modułów (PL) + diagramy Mermaid (przegląd i strefy)
├── F-16C Block 50-52 Cockpit.md                       # Główny spis modułów (EN) + diagramy Mermaid
├── F-16C Block 50-52 Kamienie Milowe Okablowania.md   # Kamienie milowe i zadania sprawdzenia okablowania (PL, M0–M6)
├── F-16C Block 50-52 Wiring Milestones.md             # Kamienie milowe i zadania sprawdzenia okablowania (EN, M0–M6)
├── Excalidraw/
│   ├── F-16C Block 50-52 Cockpit.excalidraw.md   # Interaktywny przegląd kokpitu (Ctrl+Click otwiera dany moduł)
│   └── Modules/                                  # 43 osobne schematy modułów z indywidualnymi blokami interfejsów
├── photos/                                   # Zdjęcia referencyjne fizycznego kokpitu, paneli, okablowania i checklist
├── scripts/
│   ├── milestone-progress/                   # Paski postępu na żywo w Obsidianie (DataviewJS + CSS)
│   └── update_progress.py                    # Skrypt synchronizacji pasków postępu w README i checkboxów PL/EN
├── .gitignore                                # Ignoruje lokalne wtyczki/motywy/workspace Obsidiana oraz pliki tymczasowe
├── README.md                                 # Dokumentacja projektu (Polski — domyślna)
└── README.en.md                              # Dokumentacja projektu (English)
```

> **Uwaga:** Rysunki w katalogu `Excalidraw/` są wspólne dla wersji polskiej i angielskiej (jedno źródło prawdy), dzięki czemu zmiany w schematach okablowania nie rozjeżdżają się między wersjami językowymi.

---

## Konfiguracja środowiska (Obsidian)

1. Sklonuj repozytorium i otwórz ten katalog jako **vault** w [Obsidian](https://obsidian.md/).
2. Włącz wtyczki społeczności (`Ustawienia → Wtyczki społeczności → Włącz wtyczki społeczności`).
3. Zainstaluj następujące wtyczki:
   - **Excalidraw** (`obsidian-excalidraw-plugin`)
   - **Excalidraw Extras** (`excalidraw-extras`)
   - **Dataview** (`dataview`) — włącz **Enable JavaScript Queries** (`Ustawienia → Dataview → Enable JavaScript Queries`), aby wyświetlać paski postępu na żywo w dokumentach kamieni milowych
   - **Git** (`obsidian-git`) *(opcjonalnie — do synchronizacji bezpośrednio z Obsidiana)*

> Katalog `.obsidian/plugins/`, motywy oraz stan otwartych kart (`.obsidian/workspace.json`) są ignorowane w `.gitignore`, aby historia Git była czysta i nie powodowała konfliktów podczas pracy zespołowej.

### Zalecana konfiguracja wtyczki `Git` (`obsidian-git`) dla zespołu
1. Upewnij się, że masz ustawioną tożsamość Git oraz zapamiętane uwierzytelnianie (SSH lub HTTPS + `gh auth setup-git` / credential helper):
   ```bash
   git config --global user.name "Imię Nazwisko"
   git config --global user.email "email@domena.pl"
   ```
2. W **Ustawienia → Git** ustaw:
   - **Auto pull on boot:** `Włączone` *(pobiera najnowsze zmiany po uruchomieniu Obsidiana)*
   - **Auto pull interval:** `5–10 min` *(opcjonalnie)*
   - **Auto commit-and-sync interval:** `0` *(wyłączone — przy pracy zespołowej lepiej commitować ręcznie z czytelnym opisem niż generować automatyczne `vault backup`)*
   - **Pull before push:** `Włączone`
   - **Changed files count in status bar:** `Włączone`
3. *Wskazówka:* Starajcie się nie edytować jednocześnie tego samego pliku `.excalidraw.md` w dwie osoby, ponieważ skompresowany JSON Excalidraw trudno scalać linia po linii.

---

## Praca ze schematami

### 1. Przegląd kokpitu → okablowanie modułu (Excalidraw)
- Zacznij od [F-16C Block 50-52 Kokpit.md](F-16C%20Block%2050-52%20Kokpit.md) lub otwórz [Excalidraw/F-16C Block 50-52 Cockpit.excalidraw.md](Excalidraw/F-16C%20Block%2050-52%20Cockpit.excalidraw.md) w widoku Excalidraw.
- Kliknij **Ctrl+Click** na dowolnym module, aby przejść bezpośrednio do jego szczegółowego schematu w `Excalidraw/Modules/`.
- Wewnątrz schematu każdego modułu:
  - Każdy fizyczny interfejs (przełącznik, przycisk, obrotowy przełącznik, potencjometr, dioda LED, wskaźnik, ekran, złącze) jest **osobnym blokiem**, do którego można przypinać przewody/strzałki.
  - Po prawej stronie znajduje się wydzielona przerywaną ramką przestrzeń robocza na kontrolery (MCU, ekspandery I/O, magistrale CAN/USB/Ethernet).
  - **Ctrl+Click** na zielonym przycisku `Photo:` otwiera odpowiadające zdjęcie fizycznego panelu z `photos/`, a przycisk `← Back to Cockpit Overview` wraca do przeglądu kokpitu.

### 2. Konwencja kolorów i ramek
- **Niebieski (`DIN`)** — Wejścia cyfrowe (przełączniki, przyciski, hat-switche)
- **Morski (`ROT`)** — Przełączniki obrotowe i enkodery
- **Fioletowy (`AIN`)** — Wejścia analogowe (potencjometry, kółka trymerów, osie)
- **Pomarańczowy (`OUT`)** — Wyjścia (diody LED, tabliczki ostrzegawcze, zegary/silniki krokowe, ekrany, podświetlenie)
- **Szary (`BUS/PWR`)** — Złącza, zasilanie, magistrale USB/Ethernet/wideo
- **Ramka przerywana** — Moduły niepełne lub obecnie niezamontowane (np. zaślepka CMDS, stanowisko fotela ACES II, drążek boczny SSC)

### 3. Diagramy Mermaid
Plik [F-16C Block 50-52 Kokpit.md](F-16C%20Block%2050-52%20Kokpit.md) zawiera zarówno ogólny diagram Mermaid całego kokpitu, jak i **8 diagramów strefowych**, w których każdy fizyczny interfejs ma własne ID węzła (np. `icp_1`, `footwell_1`, `mfs_ctrl_2_1`) — gotowe do łączenia strzałkami (`-->`) lub zaimportowania do Excalidraw przez **Insert → Mermaid to Excalidraw**.

---

## Kompatybilność z symulatorami (Falcon BMS / DCS World)

Kokpit odpowiada konfiguracji **F-16C Block 50/52 (CCIP)** (pierwotnie zbudowany pod **Falcon BMS**), która jest zgodna z modułem **F-16C Viper w DCS World**:
- **Wejścia (przełączniki, HOTAS, pedały):** Urządzenia USB HID (przepustnica TQS, pedały) działają w DCS bezpośrednio. Płyty I/O podłączone przez Ethernet/serial (np. PoKeys57E / PSCockpit) można spiąć z DCS poprzez **DCS-BIOS** lub skrypt **`Export.lua`**.
- **Wyświetlacze (MFD, RWR, DED/PFL, Center Pedestal, HUD):** DCS natywnie eksportuje widoki przez `MonitorSetup.lua`; przyrządy analogowe na ekranie środkowej konsoli można wyświetlić przez **Helios**.
- **Zegary krokowe i diody (silnik, HYD, EPU, Caution Panel):** Wymagają podmiany źródła telemetrii z Falcon BMS Shared Memory na **DCS-BIOS** / **`Export.lua`**.
- **Rzeczy do weryfikacji przed migracją na DCS:** montaż drążka bocznego (SSC) i fotela ACES II, sprawdzenie specyfikacji PC w nosie kokpitu (GPU / 32–64 GB RAM / SSD pod DCS) oraz inwentaryzacja istniejących sterowników I/O.
