# MVees, premium edition

A fast, static website for MVees: skincare made for the Indian sun, plus Ayurvedic rituals.
There are no frameworks and no build step on the server. Vercel serves the files as they are.

## Pages
- `/`: home (hero, collection, ritual, ingredients, promise, quiz, Ayurveda, note, newsletter)
- `/shop`: all products, with category filter and sort
- `/products/<name>`: one page per product, with structured data for Google
- `/ayurveda`, `/about`, `/bag` (bag and checkout preview)

## Editing
Products, prices and page text live in `tools/build.py`. After editing, run:

    python3 tools/build.py

and commit. Styles are in `assets/site.css`, behaviour in `assets/site.js`.

## Still to do
- Real prices, ingredient lists (INCI) and Ayurvedic product details
- Photographs for the Ayurvedic products, textures and the founder or studio
- Confirm the promises: samples, gift wrapping, WhatsApp, delivery times, returns
- Connect a payment gateway (checkout is a preview)
