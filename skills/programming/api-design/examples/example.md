# API Design: worked example

An illustrative example with invented details.

**Request:** "Design endpoints for booking a repair visit."

```yaml
paths:
  /bookings:
    post:
      parameters:
        - { name: Idempotency-Key, in: header, required: true, schema: { type: string } }
      responses:
        "201": { description: Booking created }
        "409": { description: Slot already taken }
        "422": { description: Invalid input }
  /bookings/{id}:
    get:
      responses:
        "200": { description: Booking owned by the caller }
        "404": { description: Missing or not owned by the caller }
```

Open question for the requester: may a customer move a booking, or only cancel and rebook?
