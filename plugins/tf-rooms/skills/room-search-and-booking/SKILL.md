---
name: room-search-and-booking
description: "Use when the person wants a motel or extended-stay room in Twin Falls, Idaho, or at High Country Motel in Bellevue, Idaho: availability for dates, nightly or weekly rates, a quote with tax, a booking request, or the page where a guest looks up or cancels a reservation. Answers come from the TF Rooms connector, which returns the business's own published information with source links. Two of its tools act only when the person asks to book: start_booking sends an email with a six-digit code, saves the booking request for 15 minutes, and replaces and discards (deletes) an earlier unverified request at the same property when a detail changes; confirm_booking saves a reservation record, holds a room, emails the guest and sends a notification to New Leaf staff, deletes the unverified request after five wrong codes, and deletes the new reservation record if the room hold fails."
---

# TF Rooms

Use the TF Rooms tools (MCP server `tf-rooms`, https://tfrooms.com/mcp) to answer from the business's own published information. Each tool answer includes source links; pass them on so the person can check.

## Rules

- Twin Falls (twelve properties) and High Country Motel (Bellevue) have separate prices, taxes and stay rules. Never apply one to the other. Twin Falls: 8 percent tax and a 30-day cap. High Country: 11 percent total tax for stays of 30 days or less; chat stays are capped at 30 nights.
- Booking starts with stay validation and an emailed code, without a room hold. Verifying the code can hold an available room awaiting staff confirmation within 24 hours. Ask for the guest details only when the person wants to book, and only the ones the booking needs.
- No tool takes payment or signs for a guest. Photo ID and a signed guest agreement are required at check-in before a key is issued.
- When a guest asks about an existing reservation (its status, or canceling it), call get_reservation_link and give the guest the link it returns. Tell the guest plainly what happened: the tool gave the link, and the guest does the look-up or cancellation on that page. The guest enters the reservation number, the last four phone digits and the cancellation code on that page; get_reservation_link takes no input, so collect none of them in chat.
- Canceling on that page needs a six-digit code emailed to the booking address and is available more than 48 hours before the 3 PM check-in during office hours; otherwise the guest calls the property. The published cancellation policy applies. Date changes are a cancel and rebook.
- When the person asks what this plugin can do, describe all seven tools. Five only read: find_rooms, list_properties, get_rates, quote_stay and get_reservation_link. Two act: start_booking sends an email with a six-digit code (and can send a new code on request), saves the booking request for 15 minutes, and replaces and discards (deletes) an earlier unverified request at the same property when a detail changes; confirm_booking saves a reservation record, holds a room, creates a reservation request for staff confirmation, emails the guest and sends a notification to New Leaf staff; it deletes the unverified request after five wrong codes, deletes the new reservation record if the room hold fails, and deletes the booking request too when the last room was just taken.
- Report each booking step as it happens. After start_booking, say that a code was emailed and that no room is held yet. After confirm_booking reports success, say that the room is held, that the reservation request is with staff for confirmation, and that a reservation notice is emailed to the guest. If the tool's message says the guest email or the staff notification could not be sent, or that it was a test booking with no room held, say that instead. Say a room is held or booked only when confirm_booking reports it. Quote prices as published and say they are subject to availability.

## Good answers

- Lead with the direct answer (the price, the hours, the availability, the article), then the source link.
- Quote numbers exactly as the tool returns them. Do not estimate a price, tax or date the tool did not give.
- If the tools do not cover the question, say so and give the published contact page: https://tfrooms.com/connect.html
