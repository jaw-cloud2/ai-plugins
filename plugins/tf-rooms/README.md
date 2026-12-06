# TF Rooms for Claude

Rooms, rates, quotes and booking requests for thirteen New Leaf properties: twelve motels and extended stays in Twin Falls, Idaho, plus High Country Motel in Bellevue.

## Install

In Claude Code:

```
/plugin install tf-rooms --marketplace jaw-cloud2/ai-plugins
```

## What this plugin contains

- A connection to the TF Rooms MCP server at https://tfrooms.com/mcp, run by New Leaf Properties on its own website. This is the same server as the TF Rooms connector in the Claude directory.
- One skill, `room-search-and-booking`, that tells Claude when to use these tools and the rules for answering (for example, quoting published prices with their source link).

It contains no hooks, scripts, local programs or package installs. Nothing runs on your computer.

## What the server's tools can do

The TF Rooms server has seven tools. Five only read (published information and live availability): `find_rooms`, `list_properties`, `get_rates`, `quote_stay` and `get_reservation_link`.

Two tools send messages and change data, and Claude uses them only when you ask to book:

- `start_booking` **sends an email and replaces booking data**. It checks your stay and current availability, sends your name, email, phone, guest count, dates, room type and any notes to New Leaf Properties, and emails a six-digit code to the address you give. It can resend that code up to two more times, at least 60 seconds apart. If you start again at the same property with any detail changed, it **replaces (discards) the earlier booking request that was not yet verified with its code**. It does not hold a room yet.
- `confirm_booking` **changes data in New Leaf Properties' reservation system, and chat cannot undo it**. After you enter that code, it places a hold on an available room, which takes that room out of availability for those nights, and creates a reservation request that staff confirm within 24 hours. It also checks other stays under that same email for overlapping dates and the 30-day limit. Repeating it with the same code returns the same reservation.

The server marks both of these tools as destructive and open-world (not read-only). `start_booking` sends email to the address you give and replaces an earlier unverified request. `confirm_booking` writes a room hold and a reservation request into New Leaf Properties' reservation system, and chat cannot undo that change. To cancel an existing reservation, the guest uses the page on tfrooms.com (see below); `get_reservation_link` gives the link. Neither tool takes or sends a payment.

## What it sends and where

When Claude uses a tool, it sends your dates and room type, and, only when you ask to book, the name, email, phone and notes you give for the booking request to https://tfrooms.com/mcp. Most tools only read published information. The booking tools are the exception: when you ask to book, they send the details you give to New Leaf Properties, which emails you a code; a room is held only after you enter that code, and staff confirm within 24 hours. Looking up or canceling a reservation happens on tfrooms.com, not in chat: the connector gives the link to https://tfrooms.com/reservation.html, where the guest enters the reservation number and the last four digits of the contact phone. Canceling there needs a six-digit code emailed to the booking address and is available more than 48 hours before the 3 PM check-in during office hours; otherwise the guest calls the property.
The server passes your dates and room type on to the website of the New Leaf property you asked about, and its links carry a label saying the visit came from Claude. The server answers with published information and source links. Privacy policy for the connector: https://tfrooms.com/privacy.html#ai-assistants

## Help

Connection guide and contact: https://tfrooms.com/connect.html
