# Ibom Air — Website & Product Redesign

Unofficial concept redesign of Ibom Air's website and booking product, from the homepage to search, booking, check-in and Ibom Flyer. Story-led, in Ibom Air's brand colours, with real fleet photography.

> **Concept work.** This project is not affiliated with or endorsed by Ibom Air. The booking forms are a demo and do not sell tickets or store any details.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The redesigned homepage — a single self-contained page |
| `film/index.html` | The 26-second brand film, playing live in the browser |
| `film/ibom-air-concept-film.mp4` | The same film as a 1080p MP4 |

Open `index.html` in a browser to view the site. No build step.

## The homepage

- **Hero carousel** — three photographic slides with the A220 flying across
- **Booking widget** — Book a flight, Manage booking, Check in and Flight status tabs
- **Go where it's happening** — a scrolling rail of offers and stories
- **Places we think you'll love** — destination cards filtered by departure city; each pre-fills the booking widget
- **Experience** — cabin comfort and before-you-fly essentials
- **Our story** — four scroll-driven chapters; a route map draws each network expansion out of Uyo
- **The film** — embedded and playable, with scrubbing
- **Ibom Flyer**, **Help**, **News** and newsletter
- **Mega-footer** with contacts and service hours

Responsive down to mobile, and respects `prefers-reduced-motion`.

## The film

Five scenes: *Every journey begins with a welcome* → *Born in Uyo* → seven routes drawn across a map → service figures → the A220 taking off at sunset, ending on the logo and *A New Experience.*

## Design

| Token | Value |
| --- | --- |
| Brand orange | `#F17012` (sampled from the logo) |
| Brand green | `#005337` (sampled from the logo) |
| Deep green | `#00291B` |
| Cream | `#FBF6F0` |
| Typeface | Inter (300 for headlines, 600 for accents) |

Layout follows the conventions of leading full-service airline sites: a full-bleed photographic hero carousel, a tabbed booking widget overlapping it, an offers rail, destination cards, and a mega-footer. Light headlines with a bold orange accent word, pill buttons and large rounded cards.

## Roadmap

- [x] Homepage
- [x] Brand film
- [ ] Flight search results
- [ ] Booking flow — passengers, seats, extras, payment
- [ ] Manage booking
- [ ] Online check-in and boarding pass
- [ ] Ibom Flyer dashboard

## Credits

Logo, photography and travel information © Ibom Air, from [ibomair.com](https://www.ibomair.com). The site loads its photos from ibomair.com, so it needs an internet connection to show them.

Design by [Ifedubem Ezike](https://ifedubemezike.vercel.app).
