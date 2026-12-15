# Ibom Air: Website & Product Redesign

Unofficial concept redesign of Ibom Air's website and booking product, from the homepage to search, booking, check-in and Ibom Flyer. Story-led, in Ibom Air's brand colours, with real fleet photography.

**Live:** https://ibomairredesign.vercel.app

> **Concept work.** Not affiliated with or endorsed by Ibom Air. Schedules, fares, statuses and the member account are **sample data**. Payments are switched off and no form sends or stores anything.

## Languages & currencies

English, Hausa, Igbo, Yorùbá, French, Spanish, Portuguese, German, Arabic (right-to-left) and Chinese. Each language is a small JSON file in `assets/i18n/`, loaded only when chosen. Prices can show in NGN, USD, EUR, GBP, CNY, AED, GHS or XOF at Central Bank of Nigeria rates (December 2026); bookings stay in naira.

## Site map (57 pages)

| Area | Pages |
| --- | --- |
| Home | `/`: changing four-scene hero, boarding-pass booking widget, destinations, stories, experience, route-map story, film, Ibom Flyer, help, news |
| Booking product | `/book` → `/book/flights` → `/book/passengers` → `/book/seats` → `/book/extras` → `/book/review` → `/book/confirmation` |
| Manage & travel | `/manage-booking`, `/manage-booking/trip`, `/check-in`, `/check-in/boarding-pass`, `/flight-status` |
| Destinations | `/destinations` + Uyo, Lagos, Abuja, Accra, Calabar, Enugu, Port Harcourt |
| Travel information | `/travel-information` + online check-in, baggage, restricted items, assistance, on board, Fulcrum magazine, refund, ticket change, no-show, conditions of carriage, GDS and ADM policies |
| Ibom Flyer | `/ibom-flyer`, `/ibom-flyer/account` (sample member), `/ibom-flyer/terms` |
| Accounts | `/account/login`, `/account/create`: concept screens with sample values (no credentials collected) |
| Blog corner | `/blog` + 9 stories: city guides, travel tips and Ibom Air news |
| About | `/about`, `/about/on-time-performance`, `/about/news`, `/about/careers`, `/contact`, `/feedback`, `/faqs`, `/film`, `404` |

## Built for Nigerian travellers

- **Fast on mobile data**: photos are resized and served as AVIF/WebP through Vercel Image Optimization, and anything below the fold loads only as you scroll
- **Light on data**: when a visitor's browser asks to save data, photos load smaller and ambient motion stops automatically.
- **Offline boarding pass**: a service worker keeps the boarding pass available without a connection
- **Local by default**: naira, USSD and bank transfer beside cards, trip updates on WhatsApp and SMS
- **Real-world booking**: adults, children and infants counted separately (one infant per adult, up to nine travellers), and a declined-payment state that holds the seats and offers alternatives

## Accessibility

Visible focus states, a skip link, a keyboard-operable mega menu, a pause control on the moving homepage, screen-reader labels on the seat map, and motion that respects reduce-motion settings.

## Case study

The design thinking (audit findings, principles and key decisions) is at [`/case-study`](https://ibomairredesign.vercel.app/case-study).

## Design

An identity of its own, built from two airline objects:

- **The porthole**: photos sit in aircraft-window frames
- **The boarding pass**: the booking widget, destination cards and confirmations use perforations, notches and stubs

| Token | Value |
| --- | --- |
| Brand orange | `#F17012` (sampled from the logo) |
| Brand green | `#005337` (sampled from the logo) |
| Deep green | `#00291B` |
| Paper | `#F6F1E8` |
| Typeface | Inter only: Light for display, Light Italic for accents, Semibold for UI |

The header uses mega-menu dropdowns (hover on desktop, tap on touch) and a slide-in drawer on mobile.

## Build

Pages are generated from shared templates:

```
python3 _build/build.py
```

- `_build/tpl.py`: header, mega menu, footer, booking widget
- `_build/p_home.py`, `p_product.py`, `p_content.py`: page content
- `assets/css/site.css`: design system
- `assets/js/site.js` (shared), `flow.js` (booking product), `home.js` (hero, story map, film), `film.js`

Deployed on Vercel with clean URLs (`vercel.json`).

## Credits

Logo, photography and policy content © Ibom Air, from [ibomair.com](https://www.ibomair.com). Policy pages are summaries and link to the official wording. Photos load from ibomair.com.

Design by [Ifedubem Ezike](https://ifedubemezike.vercel.app).
