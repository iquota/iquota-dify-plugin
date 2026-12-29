# iQuota

Book independent hotels, apartments and villas directly with the property, from any Dify app or agent.

iQuota connects AI assistants with independent properties whose owners publish with it. This plugin gives your
agent four tools against the public iQuota connector (https://iquota.io/full/mcp):

| Tool | What it does |
|---|---|
| `search_hotels` | Live availability and prices for a destination and dates |
| `get_hotel` | Description, amenities, the property's own photos, rooms and payment terms |
| `check_rate` | Re-checks price and availability of an option just before booking |
| `book_hotel` | Confirms the booking with the property |

## Setup

No API key and no account are needed. Install the plugin and add the tools to your agent or workflow.

## How to use it well

1. `search_hotels` with destination, check-in, check-out and guests. Pass the traveller's `language`.
2. `get_hotel` for details. Show only the property's own photos.
3. `check_rate` with the `rate_key` (valid for 30 minutes).
4. Show the traveller the property, dates, room, total price, cancellation policy and payment terms.
5. Only after they explicitly confirm, call `book_hotel` with `traveller_confirmed=true`.
6. Give them `manage_url`, their own link to view or cancel the booking.

iQuota only covers the properties that publish with it, so a search can return nothing: say so to the traveller.
To test the integration, search with destination `demo`: bookings there are test bookings.

## Payments

This plugin is free and never handles payments. The guest pays the property directly, under the property's own
payment terms. The plugin never asks for card details.

## Data and privacy

See [PRIVACY.md](PRIVACY.md). Privacy policy: https://iquota.io/privacy

## Source

Source code: https://github.com/iquota/iquota-dify-plugin (MIT)

## Support

hello@iquota.io · https://iquota.io
