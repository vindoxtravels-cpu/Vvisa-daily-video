# STYLE.md — extracted from reference/reference.mp4

Source: 1080x1920, 30 fps, 46.2 s. Six frames sampled at the midpoint of six equal slices,
saved in `frames/ref/`. Colours are the most frequent pixel value in each region (exact hex,
measured with ffmpeg + a pixel-count script; compression noise is +-2 per channel).

## Sampled frames
| # | file | time | scene | observed |
|---|------|------|-------|----------|
| 1 | frames/ref/ref_1.png | 3.85 s | 02 how it works | headline + 3 phone cards, big condensed "HOW IT WORKS" title card |
| 2 | frames/ref/ref_2.png | 11.56 s | 06 the proof | red italic serif "forty", profile UI card, live counter top-right, floating chips |
| 3 | frames/ref/ref_3.png | 19.26 s | 09 type one line | dark app-window mockup, orange star |
| 4 | frames/ref/ref_4.png | 26.97 s | 10 it builds the reel | phone mockup + dark checklist card, "BUILD 2/4" counter |
| 5 | frames/ref/ref_5.png | 34.67 s | 12 the scene library | stacked cards, red "VIRAL" sticker, hearts |
| 6 | frames/ref/ref_6.png | 42.38 s | 14 it checks its own pulse | red gauge card, dark ECG panel, red "WEAK" pill |

## Palette (exact hex)
| Role | Hex | Where |
|------|-----|-------|
| Paper background | `#F4F2EE` | whole canvas (range #F0EEEB–#F6F4F0) |
| Halftone dot (bg grid) | `#84827E` | tiny dots on the paper, drawn at low opacity (~12-18%) |
| Headline black | `#100C0C` | grotesque headline, card outlines `#120E0A` |
| Pure UI black | `#181818` | dark app window, code panel, beanie |
| Deep navy-black | `#080D12` | profile card |
| Chart black | `#111317` | ECG panel |
| Red (accent) | `#FC381C` | red italic key word `#FE3A20`; gauge/pills `#FF371E`; "WEAK" pill |
| Mono tag / counter grey | `#86847E` | `// 02 · how it works`, counter text |
| Ghost word grey | `#B6B4B0` | not-yet-revealed headline words |
| Card white | `#FCFCFC` | light UI cards (`#FDFDFD` gauge card) |
| Halftone shadow | `#1A1A1E` | dot-screen drop shadow under cards |
| Orange (star/brand mark) | `#D97552` | app star icon |
| Green (live/ok) | `#36D881` | "LIVE" dot |
| Blue chip | `#4C92C4` | avatar chips (secondary only) |
| Skin (avatar, do NOT reuse) | `#E4D0BC` | reference avatar — for awareness only |

Use red sparingly: one accent word per headline, plus at most one pill/gauge per scene.

## Typography — two free fonts closest to the headline styles
1. **Space Grotesk** (Google Fonts, OFL) — closest to the black grotesque headline
   (single-storey `g`, flat-tail `y`, geometric `e`). Use 600-700, tight tracking (-1.5%).
   Close alternative: Bricolage Grotesque.
2. **Instrument Serif Italic** (Google Fonts, OFL) — closest to the red italic serif key word
   ("forty", "scene", "viral", "weak"). Set ~1.1x the size of the grotesque so x-heights match.
   Close alternative: Fraunces Italic.

Supporting (not requested, but needed to match the look):
- Mono tag / counter: **JetBrains Mono** (alt: Space Mono), 500, letter-spacing +6%, uppercase for the counter.
- Big condensed title card ("HOW IT WORKS"): **Anton** (alt: Bebas Neue).

Remotion loading: `@remotion/google-fonts/SpaceGrotesk`, `/InstrumentSerif`, `/JetBrainsMono`, `/Anton`.

## Motifs to reproduce (original art only)
- Halftone dot grid on paper (dots ~2 px, pitch ~9 px, `#84827E` at ~15%).
- Cards: 3-4 px `#120E0A` outline, ~40 px radius, halftone-dot drop shadow offset down-right.
- Tag: `// NN · label` top-left, mono, grey. Counter top-right: `LABEL 8,704` / `BUILD 2/4`, mono caps.
- Headline words reveal one at a time (ghost grey `#B6B4B0` -> black).
- Transitions: halftone-dot wipe (dots scale up until the frame is covered, then shrink away).

## 16:9 adaptation notes (1920x1080)
- Headline top-left at x=96, y~54+tag; ~88-104 px size, max 2 lines, width <= 1100 px.
- Tag above headline; counter right-aligned at x=1824.
- Cards fill the left two-thirds/center (x 96-1300); avatar zone x 1400-1860 stays clear.
