---
name: Cinematic Noir
colors:
  surface: '#131313'
  surface-dim: '#131313'
  surface-bright: '#3a3939'
  surface-container-lowest: '#0e0e0e'
  surface-container-low: '#1c1b1b'
  surface-container: '#201f1f'
  surface-container-high: '#2a2a2a'
  surface-container-highest: '#353534'
  on-surface: '#e5e2e1'
  on-surface-variant: '#cfc2d7'
  inverse-surface: '#e5e2e1'
  inverse-on-surface: '#313030'
  outline: '#988ca0'
  outline-variant: '#4c4354'
  surface-tint: '#dcb8ff'
  primary: '#dcb8ff'
  on-primary: '#480081'
  primary-container: '#8a2be2'
  on-primary-container: '#eed9ff'
  inverse-primary: '#8422dc'
  secondary: '#d5bcf3'
  on-secondary: '#3a2753'
  secondary-container: '#54406e'
  on-secondary-container: '#c7aee4'
  tertiary: '#c6c6c7'
  on-tertiary: '#2f3131'
  tertiary-container: '#626464'
  on-tertiary-container: '#e1e1e1'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#efdbff'
  primary-fixed-dim: '#dcb8ff'
  on-primary-fixed: '#2c0051'
  on-primary-fixed-variant: '#6700b5'
  secondary-fixed: '#eddcff'
  secondary-fixed-dim: '#d5bcf3'
  on-secondary-fixed: '#24113d'
  on-secondary-fixed-variant: '#513e6b'
  tertiary-fixed: '#e2e2e2'
  tertiary-fixed-dim: '#c6c6c7'
  on-tertiary-fixed: '#1a1c1c'
  on-tertiary-fixed-variant: '#454747'
  background: '#131313'
  on-background: '#e5e2e1'
  surface-variant: '#353534'
typography:
  display-xl:
    fontFamily: Space Grotesk
    fontSize: 80px
    fontWeight: '700'
    lineHeight: 90px
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: Space Grotesk
    fontSize: 48px
    fontWeight: '600'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  body-lg:
    fontFamily: Manrope
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-sm:
    fontFamily: Space Grotesk
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.1em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1280px
  gutter: 24px
  margin-mobile: 20px
  section-gap: 120px
---

## Brand & Style

The design system is engineered for high-end video editors who demand a digital presence as polished as their reel. The brand personality is **authoritative, mysterious, and technologically advanced**, targeting luxury brands and high-budget production houses.

This design system utilizes a **Glassmorphism-Industrial** hybrid style. It combines the ethereal, translucent nature of frosted glass with the raw, textural grit of traditional filmmaking. The UI should evoke the feeling of a high-tech editing suite at midnight—dark, focused, and humming with creative energy. Motion is not an afterthought but a core pillar, with subtle parallax and glow transitions that mimic light passing through a camera lens.

## Colors

The palette is rooted in a "Near-Black" foundation to ensure maximum contrast and cinematic depth.
- **Backgrounds:** Use `#050505` as the primary canvas. It is deep enough to make the vibrant accents feel self-illuminated.
- **Electric Accents:** `#8A2BE2` is reserved for interactive elements, play buttons, and critical calls to action.
- **Depth Gradients:** Use deep indigo to violet radial gradients (transitioning from `#12002B` to transparent) to create "pools of light" behind key content sections.
- **High-Contrast Text:** Headings must be pure white (`#FFFFFF`) to pierce through the dark background, while body text should use a slightly muted silver for long-form readability.

## Typography

This design system uses a high-contrast typographic pair to balance futuristic tech with editorial precision. 
- **Headlines:** **Space Grotesk** provides a wide, geometric, and modern feel. For hero sections, use tight letter spacing and bold weights to command attention.
- **Body Text:** **Manrope** offers a refined and balanced reading experience. Its clean proportions ensure that technical descriptions remain legible even against dark, textured backgrounds.
- **Utility:** Use Space Grotesk for labels and small buttons, utilizing all-caps and increased tracking to create a "technical readout" aesthetic.

## Layout & Spacing

The layout follows a **Fixed Grid** model for desktop to maintain a controlled, cinematic composition, while transitioning to a fluid model for smaller viewports. 
- **Grid:** A 12-column system with generous 24px gutters.
- **Rhythm:** A strictly 8px-based spatial system. Use large vertical gaps (`section-gap`) between portfolio pieces to allow each project to "breathe" like a film frame.
- **Composition:** Heavy use of asymmetrical layouts—placing text in a 4-column span against a 6-column span video thumbnail to create dynamic visual tension.

## Elevation & Depth

Hierarchy is established through **Glassmorphism and Luminosity** rather than traditional drop shadows.
- **Surface Layers:** Cards use a semi-transparent background (`rgba(255, 255, 255, 0.03)`) with a high-density `20px` backdrop blur.
- **Borders:** Every glass element features a "Inner Glow" border—a 1px solid stroke at 10% opacity white on the top and left, fading to 5% on the bottom.
- **Texture:** Apply a fixed position `3% opacity` film grain SVG overlay across the entire viewport to give the digital interface a tactile, analog quality.
- **Interactive Glow:** Hovering over cards should trigger a subtle radial gradient that follows the cursor, creating a "flashlight" effect on the glass surface.

## Shapes

The shape language is **Modern Rounded**.
- **Cards & Thumbnails:** Use a `1rem` base radius for primary containers and `1.5rem` for large video cards.
- **Buttons:** Primary buttons use a pill-shape (`rounded-xl`) to contrast against the more structural, geometric grid.
- **Interactive Elements:** Play buttons and status indicators use perfect circles to signify "optical" components like a camera lens.

## Components

- **Large Video Thumbnails:** Featuring a "breathing" outer glow. On hover, the thumbnail scales slightly, and a central circular play button appears with a vibrant purple blur (`#8A2BE2`).
- **Sleek Service Cards:** Vertical glass containers with "Space Grotesk" labels at the top. The background should have a subtle indigo gradient tint that intensifies on hover.
- **Sticky Navigation:** A minimal, narrow bar with a `40px` height. It uses a heavy backdrop blur and no background color, appearing as a floating glass lens at the top of the screen.
- **Glow Buttons:** Primary buttons have no solid fill; instead, they feature a thick `#8A2BE2` border and a soft outer neon glow of the same color.
- **Film Grain Overlays:** A global component that sits at the top of the Z-index, providing a consistent "analog" noise across all video content and UI surfaces.