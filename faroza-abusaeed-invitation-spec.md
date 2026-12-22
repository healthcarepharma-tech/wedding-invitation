# Faroza & Abusaeed — Digital Wedding Invitation: Rebuild Spec

Source: InvitaForYou builder → "Live Guest Preview" (iframe at `/preview-frame`, template folder `/images/templates/faroza-abusaeed/`).
Captured on mobile preview (390 × 583 viewport), plus a desktop check (1280 wide).
Sample data shown: bride **Ain Hana**, groom **Aiman**, date **Wednesday 20 January 2027**.

The experience has two phases:

1. **Envelope screen** (cover). The guest taps a rose seal and the envelope opens.
2. **Invitation**: 8 full-screen, scroll-snapping sections. Background music plays.

---

## 1. Tech observed

| Item | Value |
|---|---|
| Framework | Next.js (React) + Tailwind CSS |
| Icons | Lucide (`volume-2`, `volume-x`, `map-pin`, `calendar-plus`, `share-2`, `rotate-ccw`) |
| Audio | `<audio src="/audio/a-thousand-years-piano.mp3" loop preload="none">` |
| Root wrapper | `.inv-design-scope` with theme vars `--theme-primary:#8E3554; --theme-accent:#A57C3C; --theme-bg:#FBF6EF; --theme-text:#4A2230; --font-heading:'Cormorant Garamond'` |

### Fonts (Google Fonts)

| Use | Font | Fallback |
|---|---|---|
| Body / buttons | Inter | -apple-system, BlinkMacSystemFont, sans-serif |
| Arabic | Amiri | Georgia, serif |
| Serif text, labels | Cormorant Garamond (400/500/600/700 + italic) | Georgia, serif |
| Names / headings (script) | Pinyon Script | "Great Vibes", cursive |
| "Counting Days" heading | Great Vibes | cursive |
| Countdown numbers | Playfair Display | Georgia, serif |

Number styling: use `font-variant-numeric: lining-nums` everywhere, and `tabular-nums` on countdown digits.

---

## 2. Design tokens (CSS variables, set on the template wrapper)

```css
--z-ink: #4A2230;          --z-ink-rgb: 74 34 48;        /* main text */
--z-rose: #8E3554;         --z-rose-rgb: 142 53 84;      /* primary / script names */
--z-deep: #732843;         --z-deep-rgb: 115 40 67;      /* hover, deep names */
--z-blush: #EBB6C3;        --z-blush-rgb: 235 182 195;   /* page bg */
--z-petal: #C4607F;        --z-petal-rgb: 196 96 127;    /* divider flower petals */
--z-liner-top: #A34B68;    --z-liner-bottom: #7C2E49;    /* envelope inner liner */
--z-env-light: #C9959F;    --z-env-mid: #BC8591;  --z-env-dark: #B17885;  /* envelope body */
--z-flap-light: #CC99A3;   --z-flap-dark: #C18B97;       /* envelope flap */
--z-seam: #8C5563;         --z-seam-light: #E6C3CA;      /* envelope seam lines */
--z-shadow: #5A1A30;       --z-shadow-rgb: 90 26 48;     /* all shadows */
```

Other fixed colours:

| Colour | Used for |
|---|---|
| `#FBF6EF` | card paper, secondary button bg (70%), music button bg (95%) |
| `#F3ECE4` | full-screen section base bg |
| `#A57C3C` | gold: divider lines (70%), card inner border (50%) |
| `#8F6A2F` (rgb 143,106,47) | gold text: "The Wedding of", "&", "THE VENUE" |
| `#C9A15A` | divider flower centre dot |
| `#FFF8F2` | text on filled buttons |

---

## 3. Assets (all `.webp` in `/images/templates/faroza-abusaeed/`)

| File | Natural size | Where |
|---|---|---|
| `white-blossom.webp` | — | Envelope screen background (cover, centre) under a 55 % white wash |
| `flowers-top.webp` | 370×392 | Top-right corner bouquet (envelope screen, Wedding Day section, card corners) |
| `flowers-bottom.webp` | 408×403 | Bottom-left corner bouquet (envelope screen, Wedding Day section) |
| `fabric-flower-rose.webp` | 580×526 | Fabric rose "seal" on the envelope |
| `lace.webp` / `lace-tall.webp` | 736×1266 | Lace arch frame (Hero, Wedding Day) |
| `couple-strip.webp` | 736×618 | Bottom strip: pink flowers + bride & groom silhouette (Hero) |
| `petals.webp` | — | Quran verse section bg |
| `petal-paper.webp` / `petal-paper-tall.webp` | 831×1248 | Torn pink paper on hydrangea bg (Salam section) |
| `rose-paper.webp` | — | Countdown section bg; also the desktop page backdrop |
| `blooms.webp` | 736×1308 | Venue section bg (large translucent pink bloom) |
| `watercolour.webp` | 736×1308 | Wishes section bg |
| `bloom.webp` | 736×1308 | Closing section bg (`object-position: right`) |

**Picture switching.** Each `<picture>` (lace, petal-paper) uses the normal file when this media query matches, and the `-tall` file otherwise (very tall, narrow phones):
```
(max-width: 512px) and (min-aspect-ratio: 53/100),
(min-width: 513px) and (max-height: 965px),
(min-width: 513px) and (orientation: portrait)
```

All decorative images use `select-none`, and the overlay images also use `pointer-events-none`.

---

## 4. Shared components

### 4.1 Flower divider (used about 7 times)
A row with `flex items-center justify-center gap-3` (12 px gap). Vertical margin varies: `my-3`, `my-4`, `my-5`, or `mb-5 mt-3`.
- Left line: `48×1px`, `linear-gradient(to right, transparent, rgba(165,124,60,.7))`
- Centre: 16×16 SVG, `viewBox="-12 -12 24 24"`
  ```html
  <svg class="h-4 w-4" viewBox="-12 -12 24 24">
    <ellipse cx="0" cy="-6" rx="3.6" ry="5" transform="rotate(0)"   style="fill:var(--z-petal)"/>
    <ellipse cx="0" cy="-6" rx="3.6" ry="5" transform="rotate(72)"  style="fill:var(--z-petal)"/>
    <ellipse cx="0" cy="-6" rx="3.6" ry="5" transform="rotate(144)" style="fill:var(--z-petal)"/>
    <ellipse cx="0" cy="-6" rx="3.6" ry="5" transform="rotate(216)" style="fill:var(--z-petal)"/>
    <ellipse cx="0" cy="-6" rx="3.6" ry="5" transform="rotate(288)" style="fill:var(--z-petal)"/>
    <circle r="2.2" fill="#C9A15A"/>
  </svg>
  ```
- Right line: the same as the left line, but the gradient runs `to left`.

### 4.2 Pill buttons
The base for both styles: `inline-flex min-h-11 (44px) items-center justify-center gap-2 rounded-full border px-5 text-sm font-semibold font-body(Inter) transition-colors cursor-pointer disabled:opacity-60`, with a 16 px Lucide icon before the label.

| Variant | Normal | Hover |
|---|---|---|
| Primary | border + bg `#8E3554`, text `#FFF8F2` | bg `#732843` |
| Secondary | border `rgb(142 53 84 / .6)`, bg `#FBF6EF` at 70 %, text `#732843` | bg `#8E3554`, text `#FFF8F2` |

### 4.3 Floating music button (visible after the envelope opens)
- Wrapper: `fixed bottom-4 right-4 z-40` (16 px from the corner)
- Button: 44×44 circle, `border rgb(142 53 84/.35)`, `bg #FBF6EF/95`, `text #732843`, `shadow-md`; on hover it changes to bg rose with text `#FFF8F2`
- Icon: `volume-2` while playing (aria-label "Mute music") and `volume-x` while paused (aria-label "Play music").
- Clicking it pauses or plays the audio. It uses `pause()`, not `muted`.

### 4.4 Scroll-reveal content block
Each full-screen section's content is wrapped like this:
`my-auto w-full transition-[opacity,transform] duration-1000 ease-out`
- Hidden state: `translate-y-4 opacity-0` (16 px down)
- Shown state: `translate-y-0 opacity-100`. It reveals **once**, the first time it enters the viewport (IntersectionObserver), and stays visible.
- `motion-reduce`: no transition, and the block is always visible.
- At `@media (min-width:600px) and (orientation:portrait)`: `zoom: 1.35` (tablet portrait).

### 4.5 Text-panel container (inside full-screen sections)
`absolute flex flex-col overflow-y-auto overflow-x-hidden` with the scrollbar hidden, plus a soft fade at the top and bottom:
`mask-image: linear-gradient(transparent, #000 16px, #000 calc(100% - 16px), transparent)`.
The content is vertically centred by the `my-auto` child.

---

## 5. Phase 1 — Envelope screen

### Layout (mobile 390×583)
- The root is `flex items-center justify-center overflow-hidden` with bg `#EBB6C3` and text `#4A2230`.
- The overlay is `absolute inset-0 z-50 flex flex-col items-center justify-center px-6 select-none overflow-hidden`.
  - Background: `linear-gradient(rgba(255,255,255,.55), rgba(255,255,255,.55)), url(white-blossom.webp)` with cover and centre positioning, over `#fff`.
  - Corner flowers (`absolute inset-0 pointer-events-none overflow-hidden`):
    - `flowers-top.webp`: `absolute right-0 top-0 w-[42%] max-w-[230px]` (360 px at ≥600 px portrait)
    - `flowers-bottom.webp`: `absolute bottom-0 left-0 w-[44%] max-w-[240px]` (380 px at ≥600 px portrait)

Top to bottom:

1. **Header** (`relative z-10 mb-10 text-center`, transition opacity 500 ms)
   - `بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ`: `dir="rtl"`, Amiri, 24 px (`text-2xl`, 30 px at `sm`), `leading-relaxed`
   - `YOU ARE INVITED`: `mt-3`, Cormorant Garamond 14 px, weight 600, uppercase, `tracking-[0.22em]`
2. **Envelope button** (described below)
3. **Hint** `Tap the flower to open`: `mt-9`, Cormorant Garamond 18 px, weight 600, *italic*, transition opacity 500 ms

### Envelope button
`<button aria-label="Open the wedding invitation of {Bride} & {Groom}">`
`relative z-10 aspect-[3/2] w-[296px] sm:w-[360px] rounded-md cursor-pointer transition-opacity duration-700`, with focus-visible outline 2 px rose and offset 8.

The layers are listed from back to front:

| # | Layer | Styles |
|---|---|---|
| 0 | **Liner** (inside of envelope) | `absolute inset-0 rounded-md`, `linear-gradient(180deg,#A34B68 0%,#7C2E49 100%)`, `shadow 0 24px 46px rgb(90 26 48/.38)` |
| 1 | **Card** (z-10) | `absolute inset-x-5 top-3 bottom-3` (256×173), `rounded-sm`, bg `#FBF6EF`, `shadow 0 8px 22px rgb(90 26 48/.3)`, `overflow-hidden px-4 flex-col center`. `transform: translateY(0)`, `transition: transform 1500ms cubic-bezier(.28,.85,.35,1)` |
| 1a | Card inner border | `absolute inset-2 border border-[#A57C3C]/50` |
| 1b | Card corner flowers | `flowers-top.webp` `absolute right-0 top-0 w-[19%]`; the same image at left-0 top-0 with `-scale-x-100` (mirrored) |
| 1c | Card text (`relative -mt-1`) | `THE WEDDING OF`: Cormorant 11 px, 600, uppercase, letter-spacing 0.2em, `#8F6A2F` · `Ain Hana & Aiman`: Pinyon Script 26 px / 32.5 px, `#8E3554` · flower divider |
| 2 | **Envelope body / pocket** (z-20) | wrapper `absolute inset-0`, `filter: drop-shadow(0 -2px 5px rgb(90 26 48/.28))`; fill `rounded-md`, `linear-gradient(160deg,#C9959F 0%,#BC8591 55%,#B17885 100%)`, `clip-path: polygon(0 0, 50% 58%, 100% 0, 100% 100%, 0 100%)` (a V-cut top) |
| 2a | Seam lines (SVG `viewBox="0 0 300 200" preserveAspectRatio="none"`, inset-0) | `<path d="M2 199 L128 99 M298 199 L172 99" stroke="var(--z-seam)" stroke-width=".9" opacity=".55" fill="none"/>` and `<path d="M2 200.2 L128 100.2 M298 200.2 L172 100.2" stroke="var(--z-seam-light)" stroke-width=".7" opacity=".6"/>` (diagonal folds from bottom corners) |
| 3 | **Flap** (z-30) | `absolute inset-x-0 top-0 h-[62%] origin-top`, `filter: drop-shadow(0 5px 7px rgb(90 26 48/.32))`, `transform: perspective(1100px) rotateX(0deg)`, `transition: transform 1100ms cubic-bezier(.28,.85,.35,1), z-index linear` |
| 3a | Flap fill | `linear-gradient(180deg,#CC99A3 0%,#C18B97 100%)`, `clip-path: polygon(0 0, 100% 0, 50% 100%)` (downward triangle) |
| 3b | Flap edge (SVG `viewBox="0 0 300 124" preserveAspectRatio="none"`) | `<path d="M0 0 L150 124 L300 0" stroke="var(--z-seam-light)" stroke-width="1" opacity=".8" fill="none"/>` |
| 4 | **Rose seal** (z-40) | `fabric-flower-rose.webp`, `absolute left-1/2 top-[52%] w-[58%] pointer-events-none`, `transform: translate(-50%,-50%) scale(1)`, `filter: drop-shadow(0 6px 8px rgb(90 26 48/.38))`, `transition: opacity 400ms, transform 400ms` |

There is no idle animation: the envelope and rose sit still until they are tapped.

### Opening sequence (timings measured from DOM mutations)

| Time | What changes |
|---|---|
| **0 ms** (tap) | Music starts (`audio.play()`, volume 1, loop). The header and hint change `opacity-100 → opacity-0` (500 ms). The **rose seal** changes to `opacity:0; transform: translate(-50%,-50%) scale(1.08)` (400 ms). The **flap** changes to `transform: perspective(1100px) rotateX(176deg); z-index:5; transition: transform 1100ms cubic-bezier(.28,.85,.35,1), z-index linear 450ms`, so it flips up and backwards, and after 450 ms it drops behind the card (z 30 → 5). |
| **1000 ms** | The **card** slides up out of the envelope: `transform: translateY(-58%)` (1500 ms, same easing). |
| **2900 ms** | The whole envelope button changes `opacity-100 → opacity-0` (700 ms). |
| **3600 ms** | The overlay is removed from the DOM and the invitation (Phase 2) mounts. The root class becomes `min-h-screen` and its bg becomes `#FBF6EF`. |
| **~3690 ms** | The Hero content reveal runs: `translate-y-4 opacity-0 → translate-y-0 opacity-100` (1000 ms ease-out). |

Easing used throughout: `cubic-bezier(0.28, 0.85, 0.35, 1)` (fast start with a soft settle).

---

## 6. Phase 2 — The invitation

### Shell
- Outer: `.relative.h-dvh.w-full.overflow-hidden` (it carries the `--z-*` vars). Page bg is blush with the `rose-paper.webp` texture, which is visible on desktop around the column.
- Scroller: `<main class="relative mx-auto h-dvh w-full max-w-lg overflow-y-auto snap-y snap-mandatory scroll-smooth">`, with the scrollbar hidden (`scrollbar-width:none` + `::-webkit-scrollbar{display:none}`), and `box-shadow: 0 0 60px rgb(90 26 48/.28)`.
  - Desktop: a 512 px centred column. At ≥600 px portrait (tablet) it uses `max-w-none`.
  - `motion-reduce`: `scroll-auto`.
- **Full-screen sections**: `relative h-dvh w-full shrink-0 snap-start snap-always overflow-hidden text-center`, bg `#F3ECE4`, color `var(--z-ink)`.
- **Band sections** (auto height): `relative w-full snap-center snap-always px-4 py-12 sm:py-14 text-center`.

### Section 0 — Hero (full screen)
- BG: `lace.webp` (`absolute inset-0 h-full w-full`) shows a lace arch frame.
- `couple-strip.webp`: `absolute inset-x-0 bottom-0 w-full` (about the bottom 56 %), showing pink flowers, butterflies, and the bride in a pink gown with the groom in black.
- Text panel: `inset-x-[15%] top-[11%] bottom-[32%] py-4` (shared container 4.5)
  1. `بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيْمِ`: Amiri `text-xl` (20 px), `leading-relaxed`, rtl
  2. `The {Event title} of`: `mt-2`, Cormorant 16 px (18 px at `sm`), italic
  3. `<h1>` `mt-3`, Pinyon Script 44 px (54 px at `sm`), `leading-[1.05]`, `#8E3554`, `text-balance break-words`
     - `Ain Hana`
     - `<span class="block text-2xl leading-snug">&</span>` in Cormorant 24 px, `#8F6A2F`
     - `Aiman`
  4. Flower divider `my-3`
  5. `20 JANUARY 2027`: Cormorant `text-lg` (18 px), weight 600

### Section 1 — Quran verse (band)
- BG: `var(--z-blush)` + `linear-gradient(rgba(255,248,246,.28),rgba(255,248,246,.28)), url(petals.webp)` cover centre.
- Content (zoom 1.35 on tablet portrait). This block has no reveal animation.
  1. Arabic (rtl, Amiri, 25 px / 1.85, 30 px at `sm`, `max-w-[330px] mx-auto text-balance`):
     `وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُم مِّنْ أَنفُسِكُمْ أَزْوَاجًا لِّتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُم مَّوَدَّةً وَرَحْمَةً`
  2. Flower divider `my-3`
  3. Translation: Cormorant `text-lg` (18 px), weight 500, italic, `leading-snug`, `max-w-[320px]`:
     "And of His signs is that He created for you from yourselves mates that you may find tranquillity in them; and He placed between you affection and mercy." (wrapped in curly quotes “ ”)
  4. `Sūrah Ar-Rūm · 30:21`: `mt-2.5`, Cormorant 16 px, weight 600, `#8E3554`

### Section 2 — Salam & message (full screen)
- BG: `petal-paper.webp` in a wrapper `absolute inset-0 scale-[1.12]`. It shows a torn/deckled pink paper sheet on a hydrangea background.
- Text panel: `.faroza-abusaeed-petal-area inset-x-[15%] py-4`, with `top: 9%; bottom: 7%` (`top: 15%; bottom: 12%` when the picture media query in §3 matches).
  1. `السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ`: Amiri 22 px (27 px at `sm`), rtl
  2. Flower divider `my-4`
  3. Message: Cormorant `text-xl` (20 px), `leading-snug`, `text-pretty`:
     "With hearts filled with gratitude and love, we invite you to share in our joy as we begin our lifelong journey together."
  4. Names: `mt-5 px-2 leading-tight`, Pinyon Script `text-[min(34px,9vw)]`, `#732843`. These are two `inline-block` spans: `Ain Hana` and `& Aiman`. They wrap onto two lines on mobile.

### Section 3 — Wedding Day (full screen)
- BG: `lace.webp`, plus corner flowers in the same positions as the envelope screen (`flowers-top` top-right w-42 %, `flowers-bottom` bottom-left w-44 %).
- Text panel: `inset-x-[16%] top-[13%] bottom-[13%] py-4`
  1. `<h2>` `Wedding Day`: Pinyon Script 34 px (40 px at `sm`), `#8E3554`, `mt-1.5`
  2. Date block (Cormorant, `mt-1`):
     - `Wednesday, 20 January 2027`: `text-lg` (18 px), weight 600
     - `12 Sha'ban 1448 AH`: 16 px, italic (Hijri date, computed from the Gregorian date)
  3. Flower divider `mt-3 mb-5`
  4. Event list `space-y-5`: each event is `<h3 class="text-xl font-bold leading-tight">` (Cormorant 20 px / 700). The sample shows **"Wedding Ceremony"** twice (two events, names only; no times are displayed).

### Section 4 — Countdown (band)
- BG: `var(--z-blush)` + `url(rose-paper.webp)` cover centre.
- `<h2>` `Counting Days`: **Great Vibes** 42 px / 1.15 (52 px at `sm`), `#732843`
- Row `mt-2 flex items-start justify-center gap-1.5 (sm:gap-3)`, color `#732843`:
  - 4 units, each `min-w-[54px]` (68 px at `sm`):
    - Number: Playfair Display 31 px / 1.15 (40 px at `sm`), `tabular-nums lining-nums`, zero-padded (`29`, `18`, `45`, `32`)
    - Label: `mt-1`, Cormorant 11 px (12 px at `sm`), weight 600, uppercase, `tracking-[0.1em]`, reading `Days · Hours · Minutes · Seconds`
  - Separators `:` between the units: Playfair 25 px (32 px at `sm`), `leading-[1.35]`, opacity .7
- Updates every second. Target = event start. The calendar link shows `20270120T053000Z` (11:00 IST).

### Section 5 — Venue (full screen)
- BG: `blooms.webp` (`object-cover`), plus a radial glow: `radial-gradient(ellipse 62% 17% at 50% 35%, rgba(255,250,248,.6) 0%, rgba(255,250,248,.42) 55%, transparent 100%)`
- Text panel: `inset-0 px-[9%] pt-12 pb-20`
  1. `THE VENUE`: Cormorant 12 px, weight 600, uppercase, `tracking-[0.24em]`, `#8F6A2F`
  2. `<h2>` `Your Venue` (the venue name): Pinyon Script 34 px, `#8E3554`, `mt-1.5`
  3. Flower divider `my-5`
  4. Button stack: `mx-auto flex max-w-[220px] flex-col gap-3`, with each button 220×44:
     - **Get Directions** (primary, `map-pin`) is an `<a target="_blank">` to `https://www.google.com/maps/search/?api=1&query={venue}`
     - **Google Calendar** (secondary, `calendar-plus`) is an `<a target="_blank">` to
       `https://calendar.google.com/calendar/render?action=TEMPLATE&text={Event title} · {Bride} & {Groom}&dates=20270120T053000Z/20270120T083000Z&location={venue}&details={message}` (a 3-hour event)
     - **Apple Calendar** (secondary, `calendar-plus`) is a `<button>`. I did not click it, but it almost certainly generates and downloads an `.ics` file with the same event data.

### Section 6 — Du‘ā & Wishes (full screen)
- BG: `watercolour.webp` + `radial-gradient(ellipse 75% 60% at 50% 48%, rgba(255,248,246,.62) 0%, rgba(255,248,246,.42) 55%, transparent 100%)`
- Text panel: `inset-0 px-[9%] pt-12 pb-20`, inner `mx-auto max-w-sm`
  1. `<h2>` `Du‘ā & Wishes`: Pinyon Script 34 px, `#8E3554`
  2. `Leave a prayer for the couple`: `mt-1`, Cormorant 18 px, italic
  3. `<form class="mt-5 space-y-3">` (Cormorant font)
     - `<input type="text" placeholder="Your name" aria-label="Your name" required>`
     - `<textarea placeholder="Your prayer or wish" aria-label="Your prayer or wish" required>` (about 3 rows, `resize-none`)
     - Field style: `w-full rounded-xl border rgb(142 53 84/.35) bg-white/80 px-3.5 py-2.5 text-base text-[#4A2230]`, placeholder at 60 % ink, focus border and 1 px ring in rose, no outline
     - `<button type="submit">` **Send Wish** (primary, full width)
     - `<p class="text-base empty:hidden">` holds the success/error message after submit. I did not submit, to avoid posting data.

### Section 7 — Closing (full screen)
- BG: `bloom.webp` (`object-cover object-right`) + `radial-gradient(ellipse 66% 24% at 50% 38%, rgba(253,245,240,.46) 0%, rgba(253,245,240,.32) 55%, transparent 100%)`
- Text panel: `inset-0 px-[9%] pt-12 pb-20`
  1. Cormorant `text-xl` (20 px, 22 px at `sm`), italic, `leading-snug`, `text-balance`:
     "May your presence and heartfelt prayers bring barakah and joy to our celebration. Thank you from us and our families."
  2. Flower divider `my-5`
  3. Names: Pinyon Script `text-[min(37px,9.4vw)]`, `#732843`, shown as spans `Ain Hana` + `& Aiman` on one line
  4. Buttons `mt-6 flex flex-col items-center gap-3`:
     - **Share Invitation** (primary, `share-2`). I did not click it; it most likely uses `navigator.share()` and falls back to copying the link.
     - **Replay Opening** (secondary, `rotate-ccw`). I tested this: it remounts the envelope screen, stops the music, and resets it to 0:00. Tapping the rose again replays the full sequence.
  5. `Designed by <a href="/builder" target="_blank" class="font-semibold underline underline-offset-2">InvitaForYou</a>`: `mt-7`, Cormorant 14 px

---

## 7. Responsive behaviour

| Breakpoint | Change |
|---|---|
| < 640 px (mobile) | Base sizes above |
| `sm` ≥ 640 px | Envelope 360 px wide; script headings 40–54 px; countdown 40 px |
| ≥ 600 px **and** portrait (tablet) | Content blocks `zoom: 1.35`; scroller `max-w-none`; corner flowers max 360/380 px |
| Desktop (landscape, wide) | Envelope screen fills the viewport (flowers in corners, envelope centred). The invitation is a **512 px centred column** with a rose shadow, on a blush + `rose-paper` backdrop |
| Very tall phones (aspect < 53/100) | `-tall` versions of the lace and petal-paper images |
| `prefers-reduced-motion` | No reveal transitions, no smooth scroll |

---

## 8. Data model (what the builder fills in)

```ts
{
  brideName: "Ain Hana",
  groomName: "Aiman",
  nameOrder: "bride-first" | "groom-first",   // which name is shown first everywhere
  eventTitle: "{Event title}",               // "The {Event title} of"
  date: "2027-01-20T11:00:00+05:30",          // drives date lines, Hijri date, countdown, calendar
  hijriDate: "12 Sha'ban 1448 AH",            // computed
  events: [{ name: "Wedding Ceremony" }, { name: "Wedding Ceremony" }],
  venueName: "Your Venue",
  message: "With hearts filled with gratitude…",
  closingMessage: "May your presence and heartfelt prayers…",
  verse: { arabic, translation, reference: "Sūrah Ar-Rūm · 30:21" },
  music: "/audio/a-thousand-years-piano.mp3",
  wishesEnabled: true
}
```

---

## 9. Build checklist

1. Load the fonts (Inter, Amiri, Cormorant Garamond, Pinyon Script, Great Vibes, Playfair Display) and the `--z-*` tokens.
2. Build the envelope as layered absolutely positioned spans with clip-paths, plus the two seam SVGs.
3. Wire the tap handler: play the audio, then set the "opening" state, then use timers at 1000 / 2900 / 3600 ms.
4. Build the snap-scroller with the 8 sections and a reveal-once IntersectionObserver.
5. Add the countdown interval (1 s), the Hijri date conversion (`Intl.DateTimeFormat('en-u-ca-islamic', …)`), and the calendar/maps links and `.ics` generation.
6. Add the floating music toggle, Replay (reset state, pause the audio, set `currentTime = 0`), and Share.
7. Test at 390×583, 390×844 (tall), 768×1024 portrait, and 1280 desktop.

**Notes on what I did not verify:** the Apple Calendar, Share, and Send Wish behaviours (I didn't click them, to avoid a download, a share sheet, or posting a wish). The images and the music track belong to InvitaForYou, and the track is a piano cover of a copyrighted song. For a rebuild, use your own or properly licensed assets and audio.
