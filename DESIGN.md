---
name: Liquid Lychee Elite
colors:
  surface: '#fcf9f8'
  surface-dim: '#dcd9d9'
  surface-bright: '#fcf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f2'
  surface-container: '#f0eded'
  surface-container-high: '#eae7e7'
  surface-container-highest: '#e5e2e1'
  on-surface: '#1c1b1b'
  on-surface-variant: '#5a4044'
  inverse-surface: '#313030'
  inverse-on-surface: '#f3f0ef'
  outline: '#8e6f74'
  outline-variant: '#e3bdc3'
  surface-tint: '#bc0050'
  primary: '#ab0048'
  on-primary: '#ffffff'
  primary-container: '#d4165e'
  on-primary-container: '#ffecee'
  inverse-primary: '#ffb1c0'
  secondary: '#a9334b'
  on-secondary: '#ffffff'
  secondary-container: '#fe748b'
  on-secondary-container: '#720427'
  tertiary: '#6e4b51'
  on-tertiary: '#ffffff'
  tertiary-container: '#896369'
  on-tertiary-container: '#ffeced'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffd9df'
  primary-fixed-dim: '#ffb1c0'
  on-primary-fixed: '#3f0016'
  on-primary-fixed-variant: '#90003c'
  secondary-fixed: '#ffd9dc'
  secondary-fixed-dim: '#ffb2bb'
  on-secondary-fixed: '#400011'
  on-secondary-fixed-variant: '#881935'
  tertiary-fixed: '#ffd9de'
  tertiary-fixed-dim: '#e9bbc1'
  on-tertiary-fixed: '#2e1418'
  on-tertiary-fixed-variant: '#5f3e43'
  background: '#fcf9f8'
  on-background: '#1c1b1b'
  surface-variant: '#e5e2e1'
typography:
  display-xl:
    fontFamily: Montserrat
    fontSize: 80px
    fontWeight: '900'
    lineHeight: 88px
    letterSpacing: -0.04em
  display-lg:
    fontFamily: Montserrat
    fontSize: 64px
    fontWeight: '900'
    lineHeight: 72px
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: Montserrat
    fontSize: 48px
    fontWeight: '800'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '800'
    lineHeight: 40px
  headline-md:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-bold:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '700'
    lineHeight: 20px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  section-gap-desktop: 120px
  section-gap-mobile: 64px
  container-max-width: 1280px
  gutter: 24px
  margin-mobile: 16px
---

## Brand & Style

This design system establishes a high-performance, ultra-premium aesthetic for a modern beverage disruptor. The brand personality is aggressive yet refined—combining the high-energy intensity of performance sports with the sophisticated, "cool" factor of premium CPG fashion. 

The visual style is a fusion of **Hyper-Modernism** and **Premium Glassmorphism**. It utilizes high-contrast color blocking to drive urgency, tempered by soft, frosted-glass textures that evoke the condensation of a cold drink. The user should feel a sense of elite athletic performance wrapped in a lifestyle product that is both refreshing and exclusive.

- **Atmosphere:** Energetic, vibrant, and chilled.
- **Visual Hooks:** Intense magenta accents, translucent layers, and oversized typography that "breaks" container boundaries.
- **Audience:** Performance-focused athletes and trend-conscious consumers who value both function and high-aesthetic brand identity.

## Colors

The palette is anchored by the tension between **Hot Magenta** and **Charcoal Black**. The primary color functions as a "heat map" for the interface, highlighting key actions and hydration benefits. 

- **Primary (Hot Magenta):** Used for CTA buttons, progress bars, and critical branding elements.
- **Secondary (Deep Rose):** Used for hover states and gradient transitions to add depth to glassmorphic backgrounds.
- **Background (Soft Blush):** A tinted neutral base that feels more "premium" and integrated than a standard grey or white.
- **High-Contrast Accents:** Charcoal Black is reserved for dark-mode sections or heavy "impact" blocks to create a sporty, high-end feel.

## Typography

The typography strategy relies on extreme scale and weight. **Montserrat** is used for all headlines in its Bold to Black weights to mirror the "loud" branding of sports nutrition. **Inter** provides a clean, utilitarian contrast for body copy to ensure readability in data-heavy contexts (like nutritional facts or shipping details).

Oversized display text should frequently use negative letter spacing to create a compact, "solid" visual block. For mobile screens, headlines scale down aggressively while maintaining their heavy weight to preserve the brand's impactful character.

## Layout & Spacing

The layout uses a **Fluid Grid** model with high-density spacing within components but expansive breathing room between sections. 

- **Desktop:** 12-column grid with generous 24px gutters. Sections are separated by large 120px vertical gaps to emphasize a premium, editorial feel.
- **Mobile:** 4-column grid with 16px margins.
- **Alignment:** Content often breaks the grid for "lifestyle" imagery (splashing liquid, fruit), while functional UI remains strictly aligned to the grid for a professional, systematic feel.

## Elevation & Depth

This system avoids traditional shadows in favor of **Glassmorphism and Tinted Blurs**. 

- **Surface Layers:** Surfaces use a semi-transparent White or Magenta (10–20% opacity) with a high `backdrop-filter: blur(20px)`.
- **Depth Cues:** Depth is created through "frosting." Higher-priority elements (like modals) have a stronger white inner glow (border) and a more opaque background than lower-tier containers.
- **Glow Effects:** Instead of black shadows, use soft "Magenta Glows" behind primary CTA buttons and product hero images to simulate light passing through the liquid product.

## Shapes

The shape language is "Rounded" but controlled. The 0.5rem (8px) base radius provides a modern, friendly feel that balances the aggressive typography and colors. 

Large-scale components like product cards should utilize `rounded-xl` (24px) to emphasize the soft, "organic" nature of the fruit flavor. Buttons should remain consistently rounded to 8px or use a full pill-shape for secondary tags and chips.

## Components

### Buttons
- **Primary:** Solid Hot Magenta (#D4165E) with White text. Heavy weight, uppercase.
- **Secondary (Ghost):** Outlined Crisp White (#FFFFFF) with a subtle 10% white fill. Used against dark or saturated backgrounds.
- **Hover States:** Increase background opacity by 15% and add a soft magenta outer glow.

### Glassmorphic Cards
- **Construction:** Background: `rgba(255, 255, 255, 0.4)` on light or `rgba(212, 22, 94, 0.1)` on dark.
- **Border:** 1px solid `rgba(255, 255, 255, 0.5)` to create a "edge highlight" effect.
- **Blur:** 16px to 24px backdrop-blur.

### Inputs & Selection
- **Form Fields:** Transparent backgrounds with a bottom-border only (2px Charcoal) for a sleek, minimal look. 
- **Checkboxes:** Magenta fills when active; circular "pill" shapes for radio buttons.

### Narrative Elements
- **Energy Lightning:** Use the lightning bolt motif from the packaging as a decorative element in list bullets or as a background water-mark.
- **The "Splatter" Layer:** High-resolution liquid splatters should be used as background masks for image containers to reinforce the "refreshing" product benefit.