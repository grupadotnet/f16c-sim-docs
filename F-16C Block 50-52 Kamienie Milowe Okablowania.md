> 🌐 **Język / Language:** [[F-16C Block 50-52 Wiring Milestones|English]] | **Polski**
> ⬅️ **Powrót do spisu modułów:** [[F-16C Block 50-52 Kokpit]]

# F-16C Block 50/52 — Kamienie Milowe i Zadania Sprawdzenia Okablowania

Uporządkowana priorytetowo lista kamieni milowych do weryfikacji okablowania, ciągłości połączeń i mapowania I/O dla wszystkich **43 modułów** z [[F-16C Block 50-52 Kokpit]].

> [!tip] Jak korzystać z tej listy
> Realizuj kamienie milowe po kolei (**M0 → M1 → M2 → M3**). Po sprawdzeniu przewodu lub przypisaniu pinu/kontrolera otwórz podlinkowany schemat `.excalidraw` (**Ctrl+Click**), dorysuj połączenie do bloku kontrolera i odhacz zadanie poniżej.
>
> **Najszybsza droga do pierwszego lotu:** Zakończ **M0 + M1** (lot z uruchomionym silnikiem / hot-start), potem **M2** (pełny rozruch z zimnego kokpitu i nawigacja), a następnie **M3** (walka i uzbrojenie). **M5** i **M6** mogą poczekać na sam koniec.

## Postęp prac

```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "dashboard", lang: "pl" });
```

## Mapa kamieni milowych

```mermaid
flowchart LR
    M0["<b>M0: Zasilanie, PC i magistrale</b><br/>Bezpieczny rozruch i inwentaryzacja I/O"]
    M1["<b>M1: Minimum do lotu</b><br/>Sterowanie, HUD, konsola środ., podwozie"]
    M2["<b>M2: Cold-Start i nawigacja</b><br/>ELEC/JFS/Awionika, ICP, MFD, zegary"]
    M3["<b>M3: Walka i sensory</b><br/>HOTAS bojowy, uzbrojenie, SNSR, RWR/TWA"]
    M4["<b>M4: Wykończenie i wygoda</b><br/>HUD Ctrl, oświetlenie, audio, klawisze sim"]
    M5["<b>M5: Systemy zapasowe i testy</b><br/>Zapasowe UHF/TACAN, trymery, testy BIT"]
    M6["<b>M6: Pomiń / Kosmetyka</b><br/>Nieaktywne w realnym Blk 50 lub w sim"]

    M0 --> M1 --> M2 --> M3 --> M4 --> M5
    M5 -. "Poza zakresem" .- M6
```

---

## Kamień milowy 0 (M0) — Zasilanie, PC i infrastruktura bazowa
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M0", lang: "pl" });
```
**Cel:** Bezpieczne zasilanie 230V AC / DC, uruchomiony komputer symulatora, wykryte wszystkie ekrany oraz pełna inwentaryzacja kontrolerów USB/Ethernet przed dotykaniem paneli kokpitu.

**Kryteria ukończenia (Definition of Done):**
- Napięcia sieciowe 230V AC i szyny zasilacza DC zmierzone multimetrem przed podaniem zasilania na panele
- Komputer symulatora uruchamia się poprawnie i widzi wszystkie obecne karty I/O (USB/Ethernet)
- Każdy ekran kokpitu wyświetla poprawny obraz testowy w systemie

### Zadania sprawdzenia okablowania
- [ ] **Zasilanie sieciowe i zasilacz DC** — [[Simulator Infrastructure and Nose Bay.excalidraw|Infrastruktura symulatora]]:
  - [ ] `sim_infra_3` `[BUS/PWR]` Sprawdź gniazdo 230V AC (niebieskie CEE), uziemienie i listwę/zabezpieczenia
  - [ ] `sim_infra_4` `[BUS/PWR]` Zmierz napięcia wyjściowe zasilacza DC pod fotelem (5V / 12V / 24V) i prześledź szyny zasilające
  - [ ] `sim_infra_9` `[OUT]` Sprawdź zasilanie i obieg powietrza wentylatora komory pod fotelem
- [ ] **Wyłączniki zasilania symulatora** — [[MFS CONTROL II Panel.excalidraw|MFS CONTROL II]]:
  - [ ] `mfs_ctrl_2_6`, `mfs_ctrl_2_7`, `mfs_ctrl_2_8` `[DIN]` Prześledź przewody `PWR 1`, `PWR 2` i selektora `PWR 1/2`, aby ustalić jakie obwody załączają
- [ ] **Komputer i szkielet I/O** — [[Simulator Infrastructure and Nose Bay.excalidraw|Infrastruktura symulatora]]:
  - [ ] `sim_infra_1` `[BUS/PWR]` Uruchom główny PC w nosie kokpitu i spisz specyfikację CPU / GPU / RAM / SSD
  - [ ] `sim_infra_2` `[BUS/PWR]` Sprawdź zasilanie 5-portowego switcha Ethernet i diody połączeń z PC oraz płytami I/O (PoKeys57E / PSCockpit itp.)
  - [ ] `sim_infra_10` `[BUS/PWR]` Opisz i zinwentaryzuj wszystkie huby USB, konwertery szeregowe i główne kontrolery I/O
- [ ] **Dystrybucja wideo i audio**:
  - [ ] `sim_infra_5` `[BUS/PWR]` Sprawdź zasilanie i tor sygnału konwertera wideo VGA dla HUD
  - [ ] `sim_infra_6` `[BUS/PWR]` Prześledź kable ekranów MFD / konsoli środkowej / RWR / DED / monitorów zewnętrznych
  - [ ] `sim_infra_8` `[OUT]` Sprawdź okablowanie wzmacniacza audio i głośnika pod fotelem
  - [ ] [[AUDIO POWER and ENVIRONMENT Panel.excalidraw|AUDIO POWER i ENVIRONMENT]]: `audio_env_sim_1`–`3` (przełącznik `AUDIO POWER`, LED, pokrętło `VOL`)
- [ ] **Sterowanie kursorem systemu** — [[MFS CONTROL I Panel.excalidraw|MFS CONTROL I]]:
  - [ ] `mfs_ctrl_1_1`–`2` `[AIN/BUS]` Sprawdź, czy trackball zgłasza się jako mysz USB HID i płynnie porusza kursorem

---

## Kamień milowy 1 (M1) — Minimum do lotu *(Start z uruchomionym silnikiem, lot, lądowanie)*
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M1", lang: "pl" });
```
**Cel:** Absolutne minimum wymagane do kołowania, startu, lotu i lądowania F-16C w DCS World lub Falcon BMS.

**Kryteria ukończenia (Definition of Done):**
- Osie pochylenia, przechylenia, odchylenia, hamulców, przepustnicy, zapadka Idle Cutoff i hamulec aerodynamiczny działają płynnie w systemie/symulatorze
- HUD oraz LCD konsoli środkowej wyświetlają poprawne przyrządy lotu
- Dźwignia podwozia, 3 zielone diody, hamulec postojowy i NWS działają niezawodnie

> [!important]
> **Główny bloker sprzętowy:** [[Side Stick Controller SSC.excalidraw|Drążek boczny (SSC)]] oraz [[ACES II Seat Bay.excalidraw|fotel ACES II]] są obecnie **niezamontowane**. Montaż sprawnego drążka jest wymagany do zamknięcia M1.

### Zadania sprawdzenia okablowania
- [ ] **Drążek boczny (podstawa lotu)** — [[Side Stick Controller SSC.excalidraw|Drążek boczny (SSC)]] `[NIEZAMONTOWANY]`:
  - [ ] Zamontuj drążek i sprawdź interfejs USB / kontrolera
  - [ ] `sidestick_1`, `sidestick_2` `[AIN]` Sprawdź osie Pitch i Roll (kalibracja, brak drgań)
  - [ ] `sidestick_5` `[DIN]` Sprawdź 4-kierunkowy przełącznik `TRIM`
  - [ ] `sidestick_11` `[DIN]` Sprawdź przycisk `NWS / A-R DISC / MSL STEP` *(wymagany do sterowania kółkiem przednim)*
  - [ ] `sidestick_10` `[DIN]` Sprawdź przełącznik łopatkowy (Paddle — obejście autopilota)
- [ ] **Przepustnica (podstawa lotu)** — [[Throttle Quadrant TQS.excalidraw|Przepustnica (TQS)]]:
  - [ ] `throttle_10` `[BUS/PWR]` Sprawdź kabel USB / gameport i wykrywanie kontrolera
  - [ ] `throttle_1` `[AIN]` Sprawdź główną oś przepustnicy (pełny zakres Idle–AB bez szumów)
  - [ ] `throttle_2` `[DIN]` Sprawdź przełącznik i mechanizm zapadki `Idle Cutoff`
  - [ ] `throttle_6` `[DIN]` Sprawdź 3-pozycyjny przełącznik `SPD BRK` (OPEN / OFF / CLOSE)
- [ ] **Pedały steru kierunku i hamulce** — [[Footwell and Rudder Pedals.excalidraw|Wnęka na nogi i pedały]]:
  - [ ] `footwell_4` `[BUS/PWR]` Sprawdź przewód USB / kontrolera
  - [ ] `footwell_1` `[AIN]` Sprawdź oś steru kierunku (Yaw)
  - [ ] `footwell_2`, `footwell_3` `[AIN]` Sprawdź osie lewego i prawego hamulca (Toe Brakes)
- [ ] **Wyświetlacz przezierny HUD** — [[HUD.excalidraw|HUD]]:
  - [ ] `hud_3` `[BUS/PWR]` Sprawdź zasilanie projektora HUD i wentylator chłodzący
  - [ ] `hud_2` `[OUT]` Sprawdź sygnał wideo VGA przez konwerter
  - [ ] `hud_1` `[OUT]` Sprawdź ustawienie i ostrość projekcji na szybie kombinera
- [ ] **Konsola środkowa (główne przyrządy)** — [[Center Pedestal.excalidraw|Konsola środkowa]]:
  - [ ] `center_pedestal_1` `[OUT]` Sprawdź ekran LCD (ASI, ALT, AOA, ADI, VVI, EHSI)
  - [ ] `center_pedestal_2`, `center_pedestal_3` `[ROT]` Sprawdź enkodery obrotowe `HDG` i `CRS` dla EHSI
- [ ] **Podwozie i kołowanie** — [[Landing Gear and Stores Panel.excalidraw|Panel podwozia i podwieszeń]]:
  - [ ] `lg_panel_3` `[DIN]` Sprawdź mikrowyłączniki dźwigni podwozia (UP / DN)
  - [ ] `lg_panel_5`, `lg_panel_4` `[OUT]` Przetestuj 3 zielone diody podwozia i czerwoną diodę ostrzegawczą na dźwigni
  - [ ] `lg_panel_9` `[DIN]` Sprawdź przełącznik `PARKING BRAKE / ANTI-SKID`
  - [ ] `lg_panel_10` `[DIN]` Sprawdź przełącznik `STORES CONFIG` (CAT I / CAT III)
  - [ ] `lg_panel_12` `[DIN]` Sprawdź przełącznik `LIGHTS` (LANDING / OFF / TAXI)
  - [ ] `lg_panel_13` `[OUT]` Sprawdź wskaźnik `SPEED BRAKE`

---

## Kamień milowy 2 (M2) — Rozruch z zimnego kokpitu (Cold-Start), Awionika, Nawigacja i Autopilot
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M2", lang: "pl" });
```
**Cel:** Pełny rozruch z zimnego kokpitu, zgrywanie INS, obsługa ICP/DED, oba MFD, autopilot oraz działająca telemetria silnika, paliwa i tablicy ostrzegawczej.

**Kryteria ukończenia (Definition of Done):**
- Pełny rozruch cold-and-dark wykonany wyłącznie z fizycznych przełączników (bez klawiatury/myszy)
- Zegary RPM, FTIT, paliwa, hydrauliki oraz DED, PFL i aktywne lampki ostrzegawcze odpowiadają telemetrii symulatora
- Oba ekrany MFD wyświetlają wyeksportowane obrazy, a wszystkie 40 przycisków OSB działa poprawnie

### Zadania sprawdzenia okablowania
- [ ] **Elektryka i EPU** — [[EPU and ELEC Panels.excalidraw|Panele EPU i ELEC]]:
  - [ ] `epu_elec_3` `[DIN]` Sprawdź przełącznik `MAIN PWR` (MAIN PWR / BATT / OFF)
  - [ ] `epu_elec_1` `[DIN]` Sprawdź przełącznik `EPU` pod osłoną (ON / NORM / OFF)
  - [ ] `epu_elec_4` `[DIN]` Sprawdź przycisk `CAUTION RESET`
- [ ] **Rozruch silnika** — [[ENG and JET START Panel.excalidraw|ENG & JET START]]:
  - [ ] `eng_start_1` `[DIN]` Sprawdź 3-pozycyjny przełącznik `JFS` (START 1 / OFF / START 2)
  - [ ] `eng_start_2` `[OUT]` Przetestuj zieloną diodę `JFS RUN`
- [ ] **Zasilanie awioniki i INS** — [[AVIONICS POWER and CH 1-4 Panel.excalidraw|AVIONICS POWER]]:
  - [ ] `avionics_pwr_1`–`4`, `6`–`7` `[DIN]` Sprawdź przełączniki `MMC`, `ST STA`, `MFD`, `UFC`, `GPS`, `DL` *(pomiń `MAP` — patrz M6)*
  - [ ] `avionics_pwr_8` `[ROT]` Sprawdź 7-pozycyjny przełącznik obrotowy `INS` (wszystkie 7 pozycji muszą być rozróżnialne)
  - [ ] `avionics_pwr_9` `[ROT]` Sprawdź przełącznik `MIDS LVT` (OFF / ON / ZERO)
- [ ] **Podstawowe przełączniki paliwa, ECS, tlenu i CNI**:
  - [ ] [[FUEL Panel.excalidraw|FUEL]]: `fuel_panel_2` `[ROT]` (`ENG FEED` 4-poz. — zweryfikuj `NORM`), `fuel_panel_1` `[DIN]` (`AIR REFUEL`)
  - [ ] [[AIR COND Panel.excalidraw|AIR COND]]: `air_cond_2` `[ROT]` (`AIR SOURCE` 4-poz. — zweryfikuj `NORM`)
  - [ ] [[OXYGEN REGULATOR Panel.excalidraw|OXYGEN REGULATOR]]: `oxygen_reg_3` `[DIN]` (`SUPPLY` PBG / ON / OFF — ważne na dużych wysokościach w BMS)
  - [ ] [[AUX COMM Panel.excalidraw|AUX COMM]]: `aux_comm_1` `[DIN]` (`CNI` BACKUP / UFC), `aux_comm_2` `[ROT]` (`IFF MASTER` 5-poz.)
- [ ] **Panel ICP** — [[ICP.excalidraw|ICP]]:
  - [ ] `icp_1`–`6` `[DIN]` Sprawdź górny rząd: `COM 1`, `IFF`, `COM 2`, `LIST`, `A-A`, `A-G`
  - [ ] `icp_7`–`10` `[DIN]` Sprawdź klawiaturę 12 klawiszy (`0`–`9`, `RCL`, `ENTR`) i przycisk `WX`
  - [ ] `icp_11`, `icp_12` `[DIN]` Sprawdź kołyskowy przełącznik DED Inc/Dec oraz 4-kierunkowy przełącznik DCS (RTN / SEQ / UP / DN)
  - [ ] `icp_13` `[DIN]` Sprawdź 3-pozycyjny przełącznik `DRIFT C/O / NORM / WARN RESET`
  - [ ] `icp_16` `[AIN]` Sprawdź lewe pokrętło `SYM` z wyłącznikiem OFF *(włącza wyświetlanie HUD)*
- [ ] **Prawa osłona (DED i zegar)** — [[Right Glare Shield and DED.excalidraw|Prawa osłona i DED]]:
  - [ ] `glare_right_3` `[OUT]` Sprawdź ekran DED / PFL (sygnał i czytelność)
  - [ ] `glare_right_1` `[OUT]` Sprawdź okrągły wskaźnik (przepływ paliwa / zegar)
- [ ] **Wyświetlacze wielofunkcyjne MFD** — [[Left MFD.excalidraw|Lewy MFD]] i [[Right MFD.excalidraw|Prawy MFD]]:
  - [ ] `left_mfd_1`, `right_mfd_1` `[OUT]` Sprawdź oba ekrany LCD i wyrównanie eksportu wideo
  - [ ] `left_mfd_2`–`5`, `right_mfd_2`–`5` `[DIN]` Przetestuj wszystkie 40 przycisków OSB (OSB 1–20 po lewej i prawej)
- [ ] **Autopilot** — [[MISC Armament Panel.excalidraw|Panel MISC / Uzbrojenie]]:
  - [ ] `misc_panel_9` `[DIN]` Sprawdź przełącznik `ROLL` (HDG SEL / ATT HOLD / STRG SEL)
  - [ ] `misc_panel_10` `[DIN]` Sprawdź przełącznik `PITCH` (ALT HOLD / A/P OFF / ATT HOLD)
- [ ] **Zegary krokowe silnika i prawej konsoli pomocniczej**:
  - [ ] [[Engine Gauges.excalidraw|Wskaźniki silnika]]: `engine_gauges_3` (`RPM %` — kluczowy dla rozruchu przy 20%), `engine_gauges_4` (`FTIT`), `engine_gauges_2` (`NOZ POS`), `engine_gauges_1` (`OIL`) `[OUT]`
  - [ ] [[Right Aux Gauges.excalidraw|Zegary prawej konsoli]]: `right_aux_gauges_1` (`FUEL TOTAL`), `right_aux_gauges_2`–`3` (`HYD A` / `HYD B`), `right_aux_gauges_4` (`EPU FUEL %`) `[OUT]`
- [ ] **Tablica ostrzegawcza i PFL** — [[Caution Light Panel and PFL.excalidraw|Tablica ostrzegawcza i PFL]]:
  - [ ] `caution_panel_1` `[OUT]` Sprawdź wyświetlacz LCD PFL
  - [ ] `caution_panel_2`–`9` `[OUT]` Przetestuj wszystkie aktywne kafelki ostrzegawcze (mapowanie matrycy LED / sterownika)

---

## Kamień milowy 3 (M3) — Walka, Sensory i Bojowy HOTAS
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M3", lang: "pl" });
```
**Cel:** Pełna zdolność bojowa powietrze–powietrze i powietrze–ziemia (radar, zasobniki celownicze, uzbrojenie, RWR/ostrzeganie, HMCS).

**Kryteria ukończenia (Definition of Done):**
- Wszystkie bojowe przełączniki na drążku i przepustnicy (TMS, DMS, CMS, spust, Pickle, kursor radaru) sprawdzone i zmapowane
- Zweryfikowane przełączniki Master Arm, Laser Arm, FCR, RDR ALT oraz zasilania podwieszeń
- Działający ekran RWR, przyciski/diody TWP i TWA oraz pokrętło HMCS

### Zadania sprawdzenia okablowania
- [ ] **Bojowe funkcje drążka** — [[Side Stick Controller SSC.excalidraw|Drążek boczny (SSC)]]:
  - [ ] `sidestick_3`, `sidestick_4` `[DIN]` Sprawdź dwustopniowy spust (Trigger 1/2) oraz zrzut uzbrojenia (Pickle)
  - [ ] `sidestick_6`, `sidestick_7`, `sidestick_8` `[DIN]` Sprawdź 4-kierunkowe haty `TMS`, `DMS` i `CMS` (+ wciśnięcie)
  - [ ] `sidestick_9` `[DIN]` Sprawdź przełącznik `EXPAND / FOV` (Pinky)
- [ ] **Bojowe funkcje przepustnicy** — [[Throttle Quadrant TQS.excalidraw|Przepustnica (TQS)]]:
  - [ ] `throttle_8`, `throttle_9` `[AIN/DIN]` Sprawdź mikrodżojstik kursora radaru (X/Y) oraz wciśnięcie
  - [ ] `throttle_5` `[DIN]` Sprawdź 3-pozycyjny przełącznik `DOGFIGHT / MRM`
  - [ ] `throttle_4`, `throttle_3` `[AIN]` Sprawdź potencjometry `ANT ELEV` oraz `MAN RNG / UNCAGE` (+ przycisk)
  - [ ] `throttle_7` `[DIN]` Sprawdź 4-kierunkowy przełącznik `COMMS` (UHF / VHF / IFF IN / IFF OUT)
- [ ] **Uzbrojenie i zasilanie sensorów**:
  - [ ] [[MISC Armament Panel.excalidraw|Panel MISC / Uzbrojenie]]: `misc_panel_6` (`MASTER ARM`), `misc_panel_2` (`LASER ARM`), `misc_panel_1` (`RF`), `misc_panel_3`–`4` (`ECM` + LED), `misc_panel_5` (`ALT REL`)
  - [ ] [[SNSR PWR and NUCLEAR CONSENT Panel.excalidraw|SNSR PWR]]: `snsr_nuke_3` (`FCR`), `snsr_nuke_4` (`RDR ALT`), `snsr_nuke_1` (`LEFT HDPT`), `snsr_nuke_2` (`RIGHT HDPT`)
  - [ ] [[Landing Gear and Stores Panel.excalidraw|Panel podwozia i podwieszeń]]: `lg_panel_1` (`EMER STORES JETTISON`), `lg_panel_7` (`GND JETT ENABLE`)
- [ ] **RWR, TWP, TWA i HMCS**:
  - [ ] [[Left Glare Shield and RWR.excalidraw|Lewa osłona i RWR]]: `glare_left_1` (ekran RWR), `glare_left_2` (`RWR INT`), `glare_left_3`–`8` (6 przycisków TWP + diody LED)
  - [ ] [[TWA and HMCS Strip.excalidraw|Panel TWA i HMCS]]: `twa_hmcs_1`–`4` (4 przyciski TWA + LED), `twa_hmcs_5` (`TWA DIM`), `twa_hmcs_8` (`SYM INT` HMCS)
- [ ] **Planowana rozbudowa bojowa** *(sprzęt jeszcze niezamontowany)*:
  - [ ] [[TWA and HMCS Strip.excalidraw|Panel TWA i HMCS]]: `twa_hmcs_9` (zastąpienie zaślepki panelem CMDS)
  - [ ] [[HUD.excalidraw|HUD]]: `hud_4`–`5` (wskaźniki AOA oraz AR/NWS przy HUD)
  - [ ] [[Left Glare Shield and RWR.excalidraw|Lewa osłona]]: `glare_left_9` (pasek lampek MASTER CAUTION)
  - [ ] [[Right Glare Shield and DED.excalidraw|Prawa osłona]]: `glare_right_4` (lampki ostrzegawcze prawej osłony)

---

## Kamień milowy 4 (M4) — Wykończenie, Oświetlenie, Funkcje Poboczne i Wygoda Symulatora
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M4", lang: "pl" });
```
**Cel:** Podświetlenie i ściemnianie paneli, regulacja głośności audio, konfiguracja HUD oraz niestandardowe panele skrótów symulatora.

**Kryteria ukończenia (Definition of Done):**
- Szyna podświetlenia i potencjometry oświetlenia wnętrza płynnie regulują jasność paneli
- Przełączniki drugorzędne (HUD, MFD, oświetlenie zewnętrzne, audio) zweryfikowane
- Klawisze skrótów symulatora i sterowanie wentylacją/środowiskiem podpięte

### Zadania sprawdzenia okablowania
- [ ] **Regulacja HUD i wyświetlaczy**:
  - [ ] [[HUD Control Panel.excalidraw|Panel sterowania HUD]]: `hud_ctrl_1`–`8` (`SCALES`, `FPM`, `DED DATA`, `DEPR RET`, `VELOCITY`, `ALT`, `BRT`, `TEST`)
  - [ ] [[ICP.excalidraw|ICP]]: `icp_14`–`15` (przełączniki FLIR), `icp_17`–`19` (pokrętła `BRT`, `DEPR RET`, `CONT`)
  - [ ] [[Left MFD.excalidraw|Lewy MFD]] i [[Right MFD.excalidraw|Prawy MFD]]: `*_mfd_6`–`10` (`GAIN`, `SYM`, `CON`, `BRT` i diody na ramkach)
  - [ ] [[TWA and HMCS Strip.excalidraw|Panel TWA i HMCS]]: `twa_hmcs_6`–`7` (`VIDEO CONT` / `VIDEO BRT`)
  - [ ] [[Right Glare Shield and DED.excalidraw|Prawa osłona]]: `glare_right_2` (pokrętło nastaw zegara)
- [ ] **Oświetlenie wnętrza, zewnętrzne i szyna podświetlenia**:
  - [ ] [[Interior LIGHTING Panel.excalidraw|Oświetlenie kabiny]]: `int_lighting_1`–`6` + weryfikacja wszystkich linii **podświetlenia paneli** `[OUT]` oraz ściemniania `caution_panel_10`
  - [ ] [[EXT LIGHTING Panel.excalidraw|Oświetlenie zewnętrzne]]: `ext_lighting_1`–`7`
- [ ] **Funkcje poboczne lotu, paliwa, audio i statusów**:
  - [ ] [[Center Pedestal.excalidraw|Konsola środkowa]]: `center_pedestal_4`–`5` (`INSTR MODE`, `HDG/PUSH`), `center_pedestal_7`–`8` (`FUEL QTY SEL`, `EXT FUEL TRANS`), `center_pedestal_6` (gniazdo słuchawkowe 3.5 mm)
  - [ ] [[AUDIO 1 and 2 Panels.excalidraw|AUDIO 1 i 2]]: `audio_panels_1`–`2` (`COMM 1/2`), `audio_panels_4`–`5` (`MSL`, `THREAT`), `audio_panels_7`–`8` (`TACAN`, `ILS`)
  - [ ] [[Landing Gear and Stores Panel.excalidraw|Panel podwozia i podwieszeń]]: `lg_panel_2` (`HOOK`), `lg_panel_6` (`DN LOCK REL`), `lg_panel_8` (`BRAKE CHAN 1/2`), `lg_panel_11` (`HORN SILENCER`)
  - [ ] [[FLT CONTROL Panel.excalidraw|FLT CONTROL]]: `flt_ctrl_4`–`5` (`BIT` + LED), `flt_ctrl_6` (`FLCS RESET`)
  - [ ] [[MPO Panel.excalidraw|Panel MPO]]: `mpo_panel_1` (`MANUAL PITCH` OVRD/NORM)
  - [ ] [[TEST and ANTI-G Panel.excalidraw|TEST i ANTI-G]]: `test_antig_4` (`PROBE HEAT`)
  - [ ] [[ANTI-ICE and ANT SEL Panel.excalidraw|ANTI-ICE i ANT SEL]]: `anti_ice_ant_1` (`ENGINE ANTI-ICE`)
  - [ ] [[EPU and ELEC Panels.excalidraw|EPU i ELEC]]: `epu_elec_2`, `epu_elec_5`–`6` (diody statusu EPU i ELEC)
  - [ ] [[ZEROIZE and VOICE MESSAGE Panel.excalidraw|ZEROIZE i VOICE]]: `zeroize_voice_2` (`VOICE MESSAGE` / INHIBIT)
- [ ] **Stanowisko fotela (po montażu ACES II)**:
  - [ ] [[ACES II Seat Bay.excalidraw|Stanowisko fotela ACES II]]: `seat_bay_1` (uchwyt katapultowania), `seat_bay_2` (dźwignia uzbrojenia fotela)
- [ ] **Niestandardowe panele wygody symulatora**:
  - [ ] [[DTU and Sim Keys Panel.excalidraw|DTU i klawisze skrótów]]: `dtu_keys_2`–`6` (`Enter`, `N`, `R`, `Esc`, `15`)
  - [ ] [[MFS CONTROL II Panel.excalidraw|MFS CONTROL II]]: `mfs_ctrl_2_1`–`5` (klawisze makr `21`–`25`)
  - [ ] [[AUDIO POWER and ENVIRONMENT Panel.excalidraw|AUDIO POWER i ENV]]: `audio_env_sim_4`–`6` (przełączniki środowiska i LCD)
  - [ ] [[AVIONICS POWER and CH 1-4 Panel.excalidraw|AVIONICS POWER]]: `avionics_pwr_10`–`13` (niestandardowe kanały `CH 1`–`CH 4`)

---

## Kamień milowy 5 (M5) — Systemy Zapasowe, Awaryjne i Testy Przedlotowe *(Niski priorytet)*
```dataviewjs
await dv.view("scripts/milestone-progress", { mode: "milestone", id: "M5", lang: "pl" });
```
**Cel:** Okablowanie pozostałych realnych paneli zapasowych, przełączników awaryjnych i testów przedlotowych dla pełnego realizmu checklist.

### Zadania sprawdzenia okablowania
- [ ] [[UHF Radio Panel.excalidraw|Zapasowe radio UHF]]: `uhf_panel_1`–`9` (wszystkie pokrętła częstotliwości, kanałów, wyświetlacze, tryby, głośność, squelch)
- [ ] [[AUX COMM Panel.excalidraw|AUX COMM]]: `aux_comm_3`–`7` (przełączniki IFF Mode 4 i zapasowy TACAN)
- [ ] [[MANUAL TRIM Panel.excalidraw|MANUAL TRIM]]: `manual_trim_1`–`4` (`TRIM/AP DISC`, potencjometry trymerów)
- [ ] [[FLT CONTROL Panel.excalidraw|FLT CONTROL]]: `flt_ctrl_1` (`ALT FLAPS`), `flt_ctrl_2` (`DIGITAL BACKUP`), `flt_ctrl_7` (`LE FLAPS LOCK`)
- [ ] [[ENG and JET START Panel.excalidraw|ENG & JET START]]: `eng_start_5` (`ENG CONT` PRI/SEC)
- [ ] [[FUEL Panel.excalidraw|FUEL]]: `fuel_panel_4` (`FUEL MASTER` — na co dzień pod osłoną w pozycji `MASTER`)
- [ ] [[TEST and ANTI-G Panel.excalidraw|TEST i ANTI-G]]: `test_antig_1`–`3`, `test_antig_5`–`7` (`FIRE & OHEAT`, `OXY QTY`, `MAL & IND LTS`, `EPU/GEN`, `FLCS PWR` + diody A–D)
- [ ] [[OXYGEN REGULATOR Panel.excalidraw|OXYGEN REGULATOR]]: `oxygen_reg_1`–`2`, `oxygen_reg_4`–`6` (`EMER/TEST MASK`, `100% O2`, wskaźnik przepływu, ciśnieniomierz, `OBOGS BIT`)
- [ ] [[AUDIO 1 and 2 Panels.excalidraw|AUDIO 1 i 2]]: `audio_panels_3` (`SEC VOICE`), `audio_panels_6` (`INTERCOM`), `audio_panels_9` (`HOT MIC/CIPHER`), `audio_panels_10` (`IFF/VOICE/AI/GUARD`)
- [ ] [[AVTR and CTVS Panel.excalidraw|AVTR i CTVS]]: `avtr_ctvs_1`–`4` (opcjonalne nagrywanie w BMS)
- [ ] [[Center Pedestal.excalidraw|Konsola środkowa]]: `center_pedestal_9` (mechaniczna regulacja pedałów)
- [ ] [[ACES II Seat Bay.excalidraw|Stanowisko fotela ACES II]]: `seat_bay_3` (pierścień tlenu awaryjnego), `seat_bay_4` (regulacja wysokości fotela)
- [ ] [[DTU and Sim Keys Panel.excalidraw|DTU i klawisze skrótów]]: `dtu_keys_1` (czujnik włożenia kartridża DTC)

---

## Kamień milowy 6 (M6) — Pomiń / Kosmetyka / Martwy Sprzęt *(Poza zakresem)*
Nie trać czasu na sprawdzanie ani debugowanie tych pozycji — są niezasymulowane w DCS/BMS i/lub nieaktywne w prawdziwym F-16C Block 50/52:

| Moduł | ID interfejsów | Dlaczego pominąć |
|---|---|---|
| [[KY-58 Secure Voice Panel.excalidraw\|KY-58 Secure Voice]] | `ky58_panel_1`–`5` | Szyfrowanie głosu nie jest symulowane w DCS/BMS |
| [[SNSR PWR and NUCLEAR CONSENT Panel.excalidraw\|SNSR PWR i NUCLEAR]] | `snsr_nuke_5`, `snsr_nuke_6` | `NUCLEAR CONSENT` i `PLAIN/CRAD 1/2` nieużywane w std. Block 50 IRL i w sim |
| [[AVIONICS POWER and CH 1-4 Panel.excalidraw\|AVIONICS POWER]] | `avionics_pwr_5` | Przełącznik `MAP` — starsza rezerwa, nieaktywny w Block 50/52 IRL i w sim |
| [[ENG and JET START Panel.excalidraw\|ENG & JET START]] | `eng_start_3`, `eng_start_4` | `BUC` i `STARTING FUEL` — pozostałość po starszych F-16A/B (PW-200), brak w Block 50/52 |
| [[FLT CONTROL Panel.excalidraw\|FLT CONTROL]] | `flt_ctrl_3` | `MANUAL TF FLYUP` — tylko pod zasobnik TFR w Block 40 |
| [[MISC Armament Panel.excalidraw\|Panel MISC / Uzbrojenie]] | `misc_panel_7`, `misc_panel_8` | `ADV MODE` — tylko pod zasobnik TFR w Block 40 |
| [[ZEROIZE and VOICE MESSAGE Panel.excalidraw\|ZEROIZE i VOICE]] | `zeroize_voice_1` | `ZEROIZE` — kasowanie kluczy krypto, kosmetyka w sim |
| [[AIR COND Panel.excalidraw\|AIR COND]] | `air_cond_1` | Pokrętło `TEMP` — temperatura kabiny nie jest symulowana |
| [[FUEL Panel.excalidraw\|FUEL]] | `fuel_panel_3` | `TANK INERTING` — kosmetyka w sim |
| [[ANTI-ICE and ANT SEL Panel.excalidraw\|ANTI-ICE i ANT SEL]] | `anti_ice_ant_2`, `anti_ice_ant_3` | `ANT SEL IFF / UHF` — kosmetyka w sim |
| [[TEST and ANTI-G Panel.excalidraw\|TEST i ANTI-G]] | `test_antig_8`, `test_antig_9` | `ANTI-G TEST` i niebieskie złącze węża G-suit — brak fizycznych przeciążeń |
| [[Simulator Infrastructure and Nose Bay.excalidraw\|Infrastruktura symulatora]] | `sim_infra_7` | Mini platforma 6-DOF (serwa RC) — wyłącznie demonstrator |
| [[Caution Light Panel and PFL.excalidraw\|Tablica ostrzegawcza]] | 6 pustych pól + `ATF NOT ENGAGED` | Puste pola i lampka TFR z Block 40 |
| [[TWA and HMCS Strip.excalidraw\|Panel TWA i HMCS]] | `twa_hmcs_9` *(obecnie)* | Aluminiowa zaślepka (do czasu montażu panelu CMDS) |
