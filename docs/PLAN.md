# Al Malika Trading Centre — Website & Lead Management Plan

## 1. Overview & Brand Identity
- **Business Name:** Al Malika Trading Centre
- **Manager:** Firoz K
- **Tagline:** Computer Sales, Service, Accessories, Printer Toners & Networking.
- **Address:** Sofitel Building, Musheireb, Doha, Qatar
- **Contact:** +974 77656456 | +974 66824607 | `almalika98@gmail.com`
- **Visual Theme (from Business Card):**
  - Primary Dark Navy/Slate: `#1E293B` (backgrounds, headers, logo circle)
  - Accent Lime Green: `#8CC63F` (CTAs, highlights, borders, icons)
  - Clean White & Light Slate: `#FFFFFF`, `#F8FAFC`
  - Logo: Custom SVG matching the circular "M" monogram from the business card.

## 2. Tech Stack (Latest)
- **Backend:** Django 5.1+ (Python 3.12), SQLite (dev) / PostgreSQL-ready.
- **Frontend:** Tailwind CSS (CDN), DaisyUI 4.x, Alpine.js 3.x, HTMX 2.x, FontAwesome 6.5+, Google Fonts / Fontshare (Satoshi + Figtree).
- **Interactive Effects:** Custom HTML5 Canvas **JS Fireworks / Particle Celebration** effect on hero/CTA interactions and successful lead submission, plus smooth scroll-reveal animations.

## 3. Website Content & Sections (Aligned with Reference)
1. **Sticky Header & Navigation:** Logo ("M" + AL MALIKA TRADING CENTRE), quick links (Services, Why Us, Solutions, Contact), WhatsApp & Call CTAs.
2. **Hero Section:** Bold headline for Computer Sales, Service, Accessories, Printer Toners & Networking in Musheireb, Doha; interactive JS fireworks canvas backdrop/trigger; quick-contact stats & trust badges.
3. **Core Services Grid:**
   - Computer & Laptop Sales (Business & Personal)
   - Chip-Level & Hardware Repair Service
   - Genuine Accessories & Peripherals
   - Printer Toners, Cartridges & Supplies
   - Enterprise & Office Networking
   - IT Support & AMC Contracts
4. **Why Al Malika Section:** Fast turnaround in Musheireb, genuine parts & toners, transparent pricing, direct manager support.
5. **Solutions & Products Showcase:** Hardware, toners, networking gear, and custom office setups.
6. **Direct Message & Lead Capture Section (HTMX):**
   - Instant Direct Message / Inquiry form (Name, Phone/WhatsApp, Email, Service Type, Message)
   - Submits via HTMX to Django backend without page reload, saves to `Lead` model, and triggers JS fireworks celebration!
7. **Footer:** Sofitel Building, Musheireb, Doha, Qatar; clickable phone/WhatsApp/email links; copyright.

## 4. Basic Lead Management System
- **Django App (`website` / `leads`):**
  - `Lead` model: `name`, `phone`, `email`, `service_interest`, `message`, `status` (`new`, `contacted`, `qualified`, `closed`), `notes`, `created_at`, `updated_at`.
  - **Django Admin:** Customized list display, status filters, search, and inline status editing for quick lead management.
  - **Lightweight Staff Dashboard (`/leads/`):** Clean, login-protected view to review incoming direct messages, update lead status, and add follow-up notes.
