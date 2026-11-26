---
name: trixbrix-layout-to-cart
description: Turn a BlueBrick train layout (.bbm) into a ready TrixBrix cart - the TrixBrix shop's layout tool opened with the layout, plus what it costs. Use when someone has a LEGO-compatible train layout planned in BlueBrick (or any editor with the TrixBrix library) and wants to buy the track, asks what a layout costs at TrixBrix, or which TrixBrix product a BlueBrick part number (like "TB 2865.8") is.
license: Proprietary
metadata:
  author: TrixBrix
  homepage: https://trixbrix.eu/api
---

# BlueBrick layout to a TrixBrix cart

TrixBrix (trixbrix.eu) makes LEGO-compatible train track. Its shop reads BlueBrick layouts drawn with the TrixBrix
library for BlueBrick and finds the cheapest cart that builds them. Your job is to hand the person a link; they
finish in the shop.

## How

1. If the `trixbrix` MCP server is connected (`https://trixbrix.eu/api/mcp`), call `bluebrick_create_layout_link`
   with the file's content (`layout`: the XML as text, or `layout_base64` for a gzipped or binary file) and the
   person's language (`locale`: en, pl, cs, de, es, fr, hu, it, nl, sk). Otherwise send the file over HTTP:

   ```sh
   curl -s https://trixbrix.eu/api/bluebrick/layouts?locale=en \
     -H "Content-Type: application/xml" --data-binary @layout.bbm
   ```

2. Give the person `url` from the answer. It opens the shop's layout tool with their layout: there they click away
   the pieces and the LEGO track they already have, see their building instructions, and go on to the cart. Do not
   try to fill a cart yourself - the cart page checks that a person is there.
3. Tell them what it costs from `quote`: `total` in `currency`, and say plainly what is not in it:
   - `others` with kind `lego`: LEGO's own track (straights, R40 curves) that TrixBrix does not sell - they need it
     from LEGO, or already have it.
   - `unavailable`: TrixBrix products the layout needs that are not sold right now.
   - `surplus`: pieces a pack brings beyond the layout (packs can be cheaper even so).
   The link works for 30 days (`expires_at`).

## Other questions

- A list instead of a file (an editor that saves no `.bbm`, or parts named in a chat): `carts_create_link` with
  `items` of `{ "part": "TB CT R56.8", "quantity": 8 }` or `{ "product": 5900, "quantity": 1 }`, or
  `POST https://trixbrix.eu/api/carts` with the same JSON. The answer's `url` is a cart link for the person.
- What a part number is sold as: `bluebrick_get_part` / `bluebrick_search_parts`, or
  `GET https://trixbrix.eu/api/bluebrick/parts/TB%202865.8` and `GET https://trixbrix.eu/api/bluebrick/parts?q=R104`.
- The library itself (for an editor): `GET https://trixbrix.eu/api/bluebrick/library`.
- Prices default to the language's currency (PLN for Polish, EUR otherwise); pass `currency` (PLN, EUR, USD, GBP,
  CAD, AUD) to change it.
- Errors come as `application/problem+json` with a `type` and a `detail` that says what to do.

Full documentation: https://trixbrix.eu/api (Markdown: send `Accept: text/markdown`). Contract:
https://trixbrix.eu/api/openapi.json.
