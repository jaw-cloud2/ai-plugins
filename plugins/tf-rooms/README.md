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

The TF Rooms server has seven tools. Five only read (published information and live availability) and send no email: `find_rooms`, `list_properties`, `get_rates`, `quote_stay` and `get_reservation_link`. `find_rooms` and `quote_stay` pass your dates and room type to the property's own website to get a live answer.

Two tools **send email** and **change or replace data**. Claude uses them only when you ask to book. The server marks both as destructive and open-world (not read-only).

### `start_booking`

- **Sends:** your name, email, phone, guest count, dates, room type and any notes to New Leaf Properties, and **sends an email** with a six-digit code to the address you give. It can **resend** that code up to two more times, at least 60 seconds apart.
- **Replaces and deletes:** if you start again at the same property with any detail changed, it **replaces** the earlier booking request that was not yet verified with its code, and that earlier request is **discarded (deleted)**.
- **Stores, does not hold:** it saves this booking request for 15 minutes while the code is valid. It checks your stay and current availability but does not hold a room.

### `confirm_booking`

- **Changes data:** after you enter the code, it **writes a room hold** into New Leaf Properties' reservation system, which takes that room out of availability for those nights, and **creates a reservation request** that staff confirm within 24 hours. Chat cannot undo or delete the hold or the request, which is why the server marks this tool destructive.
- **Sends:** it **submits (sends) the reservation request to New Leaf Properties staff** with a staff notification, and **sends an email to the guest** with a reservation notice.
- **Reads:** it checks other stays under that same email for overlapping dates and the 30-day limit. Repeating it with the same code returns the same reservation instead of creating a second one. If a notice could not be delivered, the server retries delivery later.

### Canceling and payment

To cancel an existing reservation, the guest uses the reservation page on tfrooms.com (see below). `get_reservation_link` returns that page's link and sends nothing; the cancellation, and the cancellation code email, happen on that page when the guest asks for them there. The connector has no tool that cancels or deletes a reservation. The booking tools' output format still lists a `cancelled` status and a `cancel_id` field because the server shares that format with the website's cancellation page; no tool input starts a cancellation. Neither booking tool takes or sends a payment.

## What it sends and where

When Claude uses a tool, it sends your dates and room type, and, only when you ask to book, the name, email, phone and notes you give for the booking request to https://tfrooms.com/mcp. Most tools only read published information. The booking tools are the exception: when you ask to book, they send the details you give to New Leaf Properties, which emails you a code; a room is held only after you enter that code; the server then emails the guest a reservation notice and notifies New Leaf Properties staff, who confirm within 24 hours. Looking up or canceling a reservation happens on tfrooms.com, not in chat: the connector gives the link to https://tfrooms.com/reservation.html, where the guest enters the reservation number and the last four digits of the contact phone. Canceling there needs a six-digit code emailed to the booking address and is available more than 48 hours before the 3 PM check-in during office hours; otherwise the guest calls the property.
The server passes your dates and room type on to the website of the New Leaf property you asked about, and its links carry a label saying the visit came from Claude. The server answers with published information and source links. Privacy policy for the connector: https://tfrooms.com/privacy.html#ai-assistants

## Help

Connection guide and contact: https://tfrooms.com/connect.html
