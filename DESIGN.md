---
name: Nesim Apps
description: "An independent developer's game-studio showcase for 30+ Android and iPhone games and apps: a character stage, categorized shelves of soft rounded cards, system fonts, dark by default with a light-theme toggle."
colors:
  night-ink: "#141829"
  night-card: "#1E2440"
  night-chip: "#252C4D"
  night-text: "#F3F4FA"
  night-dim: "#A9B0CF"
  night-link: "#6EA8FF"
  night-accent: "#8E6CF0"
  daylight-paper: "#F4F5FB"
  daylight-card: "#FFFFFF"
  daylight-chip: "#E6E9F5"
  daylight-text: "#171A2B"
  daylight-dim: "#5B6280"
  daylight-link: "#2F5BD8"
  daylight-accent: "#6A45D8"
  new-badge-yellow: "#FFD166"
  new-badge-ink: "#3A2A00"
  phone-bezel: "#0B0D18"
  hero-pine-a: "#0F6B52"
  hero-pine-b: "#16A07F"
  hero-dusk-a: "#1A2350"
  hero-dusk-b: "#4B2E8F"
typography:
  display:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "clamp(32px, 5.6vw, 56px)"
    fontWeight: 900
    lineHeight: 1.06
    letterSpacing: "-0.02em"
  game-title:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "clamp(44px, 9vw, 72px)"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "clamp(24px, 3.4vw, 32px)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  title:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "17px"
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: "13px"
    fontWeight: 800
    lineHeight: 1.3
    letterSpacing: "0.09em"
rounded:
  pill: "999px"
  hero: "24px"
  card: "18px"
  tile: "14px"
  icon: "14px"
spacing:
  xs: "6px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  section: "44px"
  page-max: "1180px"
components:
  button-store:
    backgroundColor: "{colors.daylight-card}"
    textColor: "{colors.daylight-link}"
    rounded: "{rounded.pill}"
    padding: "5px 11px"
  button-store-hover:
    backgroundColor: "{colors.daylight-chip}"
  button-contact-main:
    backgroundColor: "{colors.daylight-accent}"
    textColor: "{colors.daylight-card}"
    rounded: "{rounded.pill}"
    padding: "9px 16px"
  button-contact:
    backgroundColor: "{colors.daylight-chip}"
    textColor: "{colors.daylight-text}"
    rounded: "{rounded.pill}"
    padding: "9px 16px"
  lang-pill-active:
    backgroundColor: "{colors.daylight-text}"
    textColor: "{colors.daylight-paper}"
    rounded: "{rounded.pill}"
    padding: "6px 14px"
  chip:
    backgroundColor: "{colors.daylight-chip}"
    textColor: "{colors.daylight-dim}"
    rounded: "{rounded.pill}"
    padding: "2px 8px"
  badge-new:
    backgroundColor: "{colors.daylight-accent}"
    textColor: "{colors.daylight-card}"
    rounded: "{rounded.pill}"
    padding: "2px 8px"
  tag-new-hero:
    backgroundColor: "{colors.new-badge-yellow}"
    textColor: "{colors.new-badge-ink}"
    rounded: "{rounded.pill}"
    padding: "3px 11px"
  tool-card:
    backgroundColor: "{colors.daylight-card}"
    textColor: "{colors.daylight-text}"
    rounded: "{rounded.card}"
    padding: "14px 16px"
  feature-card:
    backgroundColor: "{colors.daylight-card}"
    textColor: "{colors.daylight-text}"
    rounded: "{rounded.card}"
    padding: "18px 20px"
  about-card:
    backgroundColor: "{colors.daylight-card}"
    textColor: "{colors.daylight-text}"
    rounded: "{rounded.hero}"
    padding: "26px"
  phone-frame:
    backgroundColor: "{colors.phone-bezel}"
    rounded: "26px"
---

# Design System: Nesim Apps

## Overview

**Creative North Star: "The Store Window"**

The site is a shop window for one developer's catalog: every game or app sits in its own rounded, softly lifted box, the way listings sit on a store shelf. The home page opens on a character stage (the Blender mascots, a headline and two buttons) and then runs through three category shelves (Arcade & Cozy, Puzzle & Brain, Cards & Chance) of compact game cards in a three-column grid, followed by handy apps, free web tools, a coming-soon card and the about card, and each game has its own landing page that repeats the same pieces at a larger size: a colored hero, a strip of screenshots, a grid of feature cards, a row of "more from me" chips. Store affordances (Google Play badge, App Store pill, "Install via QR", "NEW" badges) are the working vocabulary of the page.

The tone is warm and playful, not corporate. The neutral shell is a quiet navy-and-white pair, so the color comes from the games themselves: each page takes its accent and hero gradient from the game's icon. Nothing is decorative for its own sake; the surface is calm and the personality lives in the app icons, screenshots and a few small touches such as the blinking eyes on the illustrated hero characters. It is not a SaaS landing page, and it avoids corporate gradient-and-purple-card styling.

Dark navy is the default; a sun/moon button in the top bar switches to the pale daylight theme and remembers the choice (`localStorage` key `theme`, `data-theme` on the root element). Tokens live in `chrome.css`. The site does not follow the operating-system preference, and embedded browser demos follow the same `data-theme`. All four languages (EN, TR, ES, PT; FR on one page) share the same layout; text length changes, the structure does not.

**Key Characteristics:**
- One colored box per game; the game's own color, not a site color, drives each hero.
- Soft depth: rounded 14-26px corners and a single diffuse shadow, one-pixel hairline borders (`--line`) where a card sits on a card-colored area, never heavy borders or colored side/top bars.
- System font stack only, with heavy 900-weight display type and tiny uppercase labels.
- Pills for everything interactive and small: language switch, store links, chips, contact buttons.
- Real screenshots and icons are the imagery; phones are tilted slightly on showcase cards.

## Colors

A quiet navy/paper neutral shell with a single violet accent; all vivid color is borrowed per game.

### Primary
- **Dusk Violet** (#8E6CF0 in the dark theme, #6A45D8 in the light theme): the site accent. Used for the focus ring, the "NEW" and "POPULAR" badges, the main contact button and the guide call-out's left rule. Rare on any screen.

### Secondary
- **Store Link Blue** (#6EA8FF dark, #2F5BD8 light): text links, store pills and "Learn more" links.

### Tertiary
- **Promo Yellow** (#FFD166 on #3A2A00): the single "NEW" tag in a game hero; the only warm accent in the shell.
- **Game gradients:** each hero or showcase card takes two colors from the game (for example Pine #0F6B52 to #16A07F, Dusk #1A2350 to #4B2E8F). These are per-game data, not site tokens.

### Neutral
- **Night Ink** (#141829) / **Daylight Paper** (#F4F5FB): page background.
- **Night Card** (#1E2440) / **Daylight Card** (#FFFFFF): cards, language switch, FAQ rows.
- **Night Chip** (#252C4D) / **Daylight Chip** (#E6E9F5): chips, hover fill of the top navigation.
- **Night Text** (#F3F4FA) / **Daylight Text** (#171A2B): body and headings.
- **Night Dim** (#A9B0CF) / **Daylight Dim** (#5B6280): secondary text, section labels, footer.
- **Phone Bezel** (#0B0D18): the dark frame around every screenshot and the video thumbnail.

### Named Rules
**The Borrowed Color Rule.** The shell stays neutral. Saturated color enters a page only through a game's icon, hero gradient, screenshots and its own tint (`--accent`, `--hero-a`, `--hero-b`, `--tint`).
**The Two Themes Rule.** Every token has a night and a daylight value; a new surface must be checked in both.

## Typography

**Display Font:** system UI stack (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`)
**Body Font:** the same stack
**Label Font:** the same stack, uppercase with wide tracking

**Character:** No web fonts are loaded. The personality comes from weight contrast: very heavy 900 titles against 16px regular body, plus small 800-weight uppercase labels.

### Hierarchy
- **Display** (900, clamp(32px, 5.6vw, 56px), 1.06, -0.02em): the home page headline.
- **Game title** (900, clamp(44px, 9vw, 72px), 1): the app name in a game hero (long names step down to clamp(30px, 5.4vw, 50px)).
- **Headline** (700, clamp(24px, 3.4vw, 32px), 1.2): home section titles ("Apps", "Free web tools", "Coming soon").
- **Title** (700, 17px, 1.3): card and feature titles; guide `h2` is 22px.
- **Body** (400, 16px, 1.6, 1.65 on game pages): copy; secondary text uses the dim color at 14-15px; the home lead is 18px, capped near 620px.
- **Label** (800, 12-13px, 0.09em, uppercase): section labels on game pages ("Screenshots", "Features", "More from me") and the eyebrow chip.

### Named Rules
**The Heavy-Light Rule.** Titles are 900, body is 400; there is no middle weight for headings.

## Layout

A single centered column, 1180px maximum, 20-24px side padding, with 44-52px between sections. The home page stacks: sticky top bar (brand, section nav, language switch, theme button), the character stage, category chips, three shelves of game cards (three columns on desktop, one on phones), handy apps, the free web tools card, a dashed "Coming soon" card, the about card and the footer. Guides and blog are indexes (page header with a soft glow, a filter, a result count, cards, a "Show more" button) and reading pages (article column with a sticky table of contents).

Game landing pages use the same column: a back link and language switch, a two-column hero at 820px and above (copy left, art or icon right), a horizontal scroll-snap screenshot strip, a three-column feature grid (first card spans two columns), an FAQ made of details rows, a "How to play" guide card, and a "More from me" grid of equal-width icon tiles (same order as the home shelves; two columns on phones). Guides and blog posts narrow to a 760px reading column. Breakpoints in use: 480, 520, 560, 640, 700, 760, 820 and 900px; fine-pointer-only behavior (hover, QR popover) starts at 900px.

Language handling is part of the layout contract: text for every language is in the page, and the inactive languages are hidden, so layout must tolerate the longest of the four.

## Elevation & Depth

Hybrid: surfaces are flat colored fills lifted by one diffuse ambient shadow, with deeper shadows reserved for imagery and overlays. Depth comes mostly from the card-on-background contrast and the shadow, not from borders. A few states add motion-based depth (hover lift).

### Shadow Vocabulary
- **Card ambient** (`box-shadow: 0 6px 20px rgba(0,0,0,.28)` dark, `0 6px 18px rgba(30,40,90,.12)` light): every card, the language switch, FAQ rows, the about card.
- **Icon** (`0 3px 10px rgba(0,0,0,.25)`; showcase icon `0 4px 12px rgba(0,0,0,.35)`): app icons on cards.
- **Screenshot** (`0 12px 28px rgba(0,0,0,.4)`): tilted phone shots on showcase cards.
- **Popover** (`0 10px 32px rgba(0,0,0,.4)`): the QR pop-up and the video modal use heavier shadows.

### Named Rules
**The One Shadow Rule.** A card has exactly one ambient shadow; stacking shadows or adding outlines to a card is not part of this system (the exception is a 2px accent outline on a hovered guide link).

## Shapes

Round and friendly. Everything small and interactive is a full pill (999px). Cards use 14px (FAQ rows), 18px (tool, feature and guide cards) and 24-26px (heroes, showcase cards, the about card). App icons are 14px squircle-like tiles at 56px, 12px at 48px, 23% on the large icon art; the author photo is a circle. Phone screenshots sit in a 5px near-black bezel with 26px corners. There are no sharp corners and no decorative borders; the only dashed border marks the "Coming soon" card.

## Components

### Buttons and store pills
- **Store pill (Google Play / App Store text link):** 12-13px, 700, link-blue text on a card-colored pill with a 1.5px line border; hover fills with the chip color. In dual-store rows the pills shrink (12px, icons hidden).
- **Google Play badge:** the official image badge at 44-48px height; the primary call to action in heroes.
- **Install via QR:** a pill-shaped `<details>` with a 14px QR glyph and a 1.5px outline in the current text color; opens an upward popover with a white card and the QR image. Shown only on wide fine-pointer screens.
- **Contact buttons:** 14px, 700, 9x16px pills; the main one is filled with the accent, the others use the chip fill. Hover brightens by 10%.
- **Focus:** 3px accent outline with a 2-3px offset on links, buttons and summaries.

### Chips and badges
- **Chip:** 10.5-13px, 700-800, chip fill, dim text, pill. In heroes the chips become translucent white (rgba 255,255,255,.16) on the colored gradient.
- **Badge:** accent fill with white 11px uppercase text for NEW and POPULAR; the hero "NEW" tag is Promo Yellow on dark brown.

### Cards / Containers
- **Game / tool card:** 18px radius, card background with a tint wash (14% of the game's tint) at the top left and a thin tinted left edge, 56px icon, 17px title, three-line clamped dim description, a row of store pills; the whole card is one stretched link; hover lifts 2px.
- **Hero (featured / game landing):** 24-26px radius gradient panel; the game name in 900-weight white; illustrated character art (SVG) or the app icon sits at the right with a soft shadow.
- **Feature card:** 18px radius, a 44px (30px compact) round check or icon on the left, 15-17px text.
- **FAQ row:** details element, 14px radius, card fill, bold summary, dim answer.
- **About card:** 24px radius, 96px circular photo, headline, short text, row of contact pills.

### Navigation
- **Top bar:** shared on every page (`tools/site_chrome.py`): brand mark at the left; section links (Games, Apps, Guides, Blog, About) as 15px dim pills that gain the chip fill on hover and mark the current section; the language switch and the theme button at the right. On phones the links drop to a second row and wrap.
- **Language switch:** a card-colored pill group with 14px 700 buttons; the active language is inverted (text color as fill, background color as text).

### Screenshots and video
- A horizontally scrolling, scroll-snap strip of 200-224px phone frames; the first item can be a 16:9 promo-video thumbnail with a centered white play disc that scales on hover and opens a modal player.

### Characters (signature)
- The home stage shows the Blender-rendered mascots (`home/cast/*.webp`) bobbing gently with a slight rotation; they are decorative (`aria-hidden`) and stop under reduced motion. Game pages use the app icon or a three-phone collage with the icon badge.

## Do's and Don'ts

### Do:
- **Do** let each game's own color (icon, gradient, tint) carry the vivid color on its surfaces; keep the shell navy/paper.
- **Do** keep every card at one ambient shadow and a 14-26px radius.
- **Do** use pills (999px) for language, store links, chips and contact buttons.
- **Do** verify every new surface in both the night and daylight themes (and check white-on-gradient text for 4.5:1; hero gradients are auto-darkened by `white_safe()`) and in all four languages (the longest string sets the layout).
- **Do** keep 900-weight titles over 400-weight body and the system font stack.
- **Do** honor reduced motion: the blink, hop and hover-lift animations all switch off.

### Don't:
- **Don't** add web fonts, hard borders or sharp corners to cards.
- **Don't** make the violet accent a large fill; it is reserved for badges, focus rings, the main contact button and the guide call-out rule.
- **Don't** style the page like a corporate SaaS landing (purple-gradient cards, stock illustrations).
- **Don't** change URLs, slugs or the four-language structure for visual reasons: the site is generated by `tools/gen_*.py` and its search visibility depends on them.
