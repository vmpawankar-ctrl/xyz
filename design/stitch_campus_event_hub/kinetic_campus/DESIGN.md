---
name: Kinetic Campus
colors:
  surface: '#10141a'
  surface-dim: '#10141a'
  surface-bright: '#353940'
  surface-container-lowest: '#0a0e14'
  surface-container-low: '#181c22'
  surface-container: '#1c2026'
  surface-container-high: '#262a31'
  surface-container-highest: '#31353c'
  on-surface: '#dfe2eb'
  on-surface-variant: '#c8c4d8'
  inverse-surface: '#dfe2eb'
  inverse-on-surface: '#2d3137'
  outline: '#928ea1'
  outline-variant: '#474555'
  surface-tint: '#c6c0ff'
  primary: '#c6c0ff'
  on-primary: '#2700a1'
  primary-container: '#5843e8'
  on-primary-container: '#ded8ff'
  inverse-primary: '#5540e5'
  secondary: '#ffb4a3'
  on-secondary: '#630f00'
  secondary-container: '#8f1b01'
  on-secondary-container: '#ffa08a'
  tertiary: '#4edea3'
  on-tertiary: '#003824'
  tertiary-container: '#006f4b'
  on-tertiary-container: '#68f5b8'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e4dfff'
  primary-fixed-dim: '#c6c0ff'
  on-primary-fixed: '#150066'
  on-primary-fixed-variant: '#3c1cce'
  secondary-fixed: '#ffdad2'
  secondary-fixed-dim: '#ffb4a3'
  on-secondary-fixed: '#3d0600'
  on-secondary-fixed-variant: '#8c1900'
  tertiary-fixed: '#6ffbbe'
  tertiary-fixed-dim: '#4edea3'
  on-tertiary-fixed: '#002113'
  on-tertiary-fixed-variant: '#005236'
  background: '#10141a'
  on-background: '#dfe2eb'
  surface-variant: '#31353c'
typography:
  headline-xl:
    fontFamily: Plus Jakarta Sans
    fontSize: 44px
    fontWeight: '800'
    lineHeight: 52px
  headline-xl-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '800'
    lineHeight: 40px
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 26px
    fontWeight: '700'
    lineHeight: 34px
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
  label-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
  label-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 10px
    fontWeight: '700'
    lineHeight: 14px
rounded:
  sm: 0.5rem
  DEFAULT: 1rem
  md: 1.5rem
  lg: 2rem
  xl: 3rem
  full: 9999px
spacing:
  gutter: 1.25rem
  gutter-desktop: 1.5rem
  margin: 1rem
  margin-tablet: 2rem
  margin-desktop: 3rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2.5rem
---

## Brand & Style

This design system targets Gen-Z collegiate communities across three distinct operational modes: Students (discovery, attendance, social momentum), Organizers (promotion, live attendance verification, scheduling), and Administrators (analytics, permissions, campus compliance).

The aesthetic blends high-octane modern vibrancy with structured utility. Drawing on **Glassmorphism** layered over deep slate foundations and **Tactile Neo-Digital** surfaces, the interface balances late-night campus energy with sharp legibility. UI elements convey urgency and vitality without visual fatigue: high-saturation accent badges, translucent floating dock navigation, glass cards with luminous borders, and tactile role switchers designed to make transitioning contexts effortless.

## Colors

The system uses a dark-first color hierarchy anchored in ultra-deep slate canvas tiers, allowing electric accent hues to command immediate attention.

- **Primary (`#5843E8` - Electric Violet / Indigo):** Drives primary calls-to-action, key state indicators, selected navigation nodes, and active event registration flows.
- **Secondary (`#FF6B4A` - Sunset Coral):** Signals high-energy discovery, trending feeds, countdown timers, and "happening soon" triggers.
- **Tertiary (`#10B981` - Emerald Signal):** Reserved for live status tags, verified check-ins, active QR scans, and positive capacity markers.
- **Accent Amber (`#F59E0B`):** Warns of limited capacity, pending organizer approvals, and ticket availability thresholds.
- **Neutral Canvas Hierarchy:**
  - Base Canvas: `#090D14`
  - Elevated Surface: `#111827`
  - Container / Glass Card Surface: `rgba(26, 34, 52, 0.65)`
  - Outlines / Hairline Dividers: `rgba(255, 255, 255, 0.08)` to `rgba(88, 67, 232, 0.25)` for active targets.

## Typography

The type scale combines **Plus Jakarta Sans** for expressive, high-momentum display typography and directional badges with **Inter** for dense, readable UI content and metadata.

Headlines employ tight tracking (`-0.02em` to `-0.03em`) and heavy weights to produce confident visual anchors on event cards and dashboards. Body copy prioritizes structural clarity across data grids, rosters, and schedules. Labels and pill tags utilize `Plus Jakarta Sans` in semi-bold and bold weights with slight positive tracking (`+0.02em`) on micro tokens to maintain readability against dark, glowing substrates.

## Layout & Spacing

Layout adheres to an 8-point spatial system embedded within a flexible 12-column grid for tablet/desktop viewports and a single-to-dual column fluid track on mobile.

- **Mobile (< 768px):** Margins set to `1rem` with `gutter` of `1.25rem`. Feeds, ticket cards, and schedules flow in single columns. Floating glass controls anchor to the bottom thumb zone.
- **Tablet (768px - 1024px):** Margins scale to `2rem`. Two-column feeds and side-by-side analytical summaries.
- **Desktop (> 1024px):** Margins set to `3rem` with `gutter-desktop` of `1.5rem`. Layout splits into a fixed context navigation/role switch rail, main event staging area, and live attendance/interaction sidebars.

## Elevation & Depth

Visual hierarchy leverages frosted glass substrates layered over high-contrast slate surfaces, paired with directional ambient glows.

- **Level 0 (Canvas Base):** Flat, non-reflective slate `#090D14`.
- **Level 1 (Structural Containers):** Solid `#111827` surface with a subtle `1px` border of `rgba(255, 255, 255, 0.06)`.
- **Level 2 (Interactive Cards & Drawers):** Frosted glass (`rgba(22, 30, 48, 0.70)` backdrop with `16px` blur) rimmed by a top-lit gradient stroke (`rgba(255, 255, 255, 0.15)` fading to `rgba(255, 255, 255, 0.02)`). Drop shadow: `0 12px 32px -8px rgba(0, 0, 0, 0.5)`.
- **Level 3 (Floating Modals, Role Switchers & Hover Flyouts):** Frosted glass (`rgba(30, 41, 67, 0.85)` with `24px` blur) accompanied by an indigo halo: `0 0 24px -4px rgba(88, 67, 232, 0.35)`, bounded by a `1px` stroke of `rgba(88, 67, 232, 0.40)`.
- **Live Indicator Pulsing:** Elements tagged `#10B981` (Live Event Now) omit blur drops in favor of a soft radial illumination ring (`box-shadow: 0 0 14px rgba(16, 185, 129, 0.45)`).

## Shapes

The interface embraces a hyper-rounded, pill-shaped visual grammar (`roundedness: 3`).

- All micro-actions, status tags, role switch indicators, filter chips, and primary buttons conform to fully curved pill profiles (`rounded-full` / `9999px`).
- Structural surface elements such as cards and persistent sheet panels use `1rem` corner rounding, while root view containers and interactive flyout modals scale up to `2rem` radii to preserve physical softness and tactile approachability.

## Components

### Buttons & Interactive Controls
- **Primary Action (RSVP / Publish):** Filled with solid `#5843E8`, white bold text, pill-shaped (`border-radius: 9999px`), with horizontal padding `space-lg` and vertical `space-sm`. Hover introduces a vibrant outer glow (`0 0 16px rgba(88, 67, 232, 0.5)`) and micro-lift (`translateY(-1px)`).
- **Secondary / Ghost Action:** Translucent dark background (`rgba(255, 255, 255, 0.05)`) with a `1px` border of `rgba(255, 255, 255, 0.12)`. Pill-shaped.
- **Urgent Action (Join Waitlist / Ending Soon):** Gradient background from `#FF6B4A` to `#F59E0B`, high-contrast dark text `#090D14`.

### Role Switcher & Database Identity Switcher
- **Segmented Role Capsule:** Enclosed pill bar with a dark frosted finish (`rgba(255, 255, 255, 0.04)`). The active selection (Student, Organizer, Admin) slides horizontally with a spring transition, illuminated in `#5843E8` with a subtle white pill tag showing active permissions.
- **Database User Switcher:** Compact pill select component positioned top-right during testing/preview modes. Displays Avatar, Role Indicator Dot (`#10B981` for active connection), and Mono-style truncated User ID (`#USR-9021`) wrapped in `rgba(255, 255, 255, 0.08)`.

### Cards & Event Tiles
- **Glassmorphic Event Card:** Base background `rgba(22, 30, 48, 0.65)` over `16px` backdrop filter blur. Features cover media with a bottom gradient fade, floating status pill top-left (`LIVE NOW` in `#10B981` or `POPULAR` in `#FF6B4A`), and stacked host avatars bottom-left. Card borders brighten on hover to indigo `#5843E8`.

### Chips & Fluid Tags
- **Event Category Chips:** Pill-shaped tags with `0.25rem` vertical and `0.75rem` horizontal padding. Idle state uses low-contrast text and borderless dark surface; active state applies solid `#5843E8` fill with crisp white text.
- **Live Status Tag:** Minimalist pill containing an animated pulsing dot (`#10B981`), `label-sm` uppercase text, and an ambient emerald outline glow.

### Form Inputs & Selectors
- **Input Fields:** Rounded (`1rem` border radius), dark base `#0E1420`, inset border `1px solid rgba(255, 255, 255, 0.1)`. Focus states trigger an immediate stroke transition to `#5843E8` and an ambient indigo outer ring.
- **Checkboxes & Radios:** Pill-toggled switches for settings; rounded-md checkboxes for event checklists with vibrant tick animations in `#5843E8`.

### Lists & Activity Feeds
- **Social RSVP & Attendance Rows:** Alternating frosted cards with subtle `1px` dividers, left-aligned avatars with online presence rings, dynamic role badges (`Student Leader`, `Club Exec`), and instant-action follow or wave buttons.