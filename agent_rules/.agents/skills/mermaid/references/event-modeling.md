# Event Modeling

**Keyword:** `eventmodeling` · **Since:** v11.15.0+ · **Docs:** https://mermaid.js.org/syntax/eventmodeling.html

Trace information through UI actions, commands, events, processors and read models over time.

## When to use / When not to use

- Show what changed in a system and what a user could see at each step.
- Use a sequence diagram for transient calls, responses and protocol details.

## Minimal example

```mermaid
eventmodeling
tf 01 ui BookingUI
tf 02 cmd ReserveSeat
tf 03 evt SeatReserved
```

## Syntax

### Frames

Write one frame per line in timeline order. Compact and relaxed keywords
are interchangeable. The four basic fields are frame kind, unique number,
entity type and entity identifier.

```text
tf 01 ui BookingUI
timeframe 02 command ReserveSeat
tf 03 evt SeatReserved
resetframe 04 event External.FlightCanceled
```

| Compact | Relaxed | Relation to preceding frame |
| --- | --- | --- |
| `tf` | `timeframe` | Infer the relation automatically. |
| `rf` | `resetframe` | Stop inference from the preceding frame. Explicit references still work. |

Frame numbers are references, not sort keys. They need not increase.
Use two or more digits for convenient numbering. An entity identifier can
recur at different times; every occurrence needs a fresh frame number.

### Entity types and lanes

| Compact | Relaxed | Role | Default swimlane |
| --- | --- | --- | --- |
| `ui` | `ui` | User interface trigger | UI/Automation |
| `pcr` | `processor` | Automated trigger | UI/Automation |
| `cmd` | `command` | Request a change | Command/Read Model |
| `rmo` | `readmodel` | View of information | Command/Read Model |
| `evt` | `event` | Recorded change | Events |

Prefix an entity with `Namespace.` to separate lanes. Each combination of
namespace and entity type forms a lane. First appearance determines lane
order. For example, these two events belong to different lanes:

```text
rf 01 evt Carrier.FlightCanceled
rf 02 evt Booking.FlightCanceled
```

### Explicit relations

Append `->> number` to reference a previously declared frame. Repeat the
operator for each input. The current frame receives input from the referenced
frames; the arrows are not a chain between those inputs.

```mermaid
eventmodeling
rf 20 evt SeatReserved
rf 30 evt SeatReleased
tf 40 ui UnrelatedUI
rf 10 rmo AvailableSeats ->> 20 ->> 30
tf 50 ui BookingUI
```

Here `rf 10` takes both events but not `UnrelatedUI`. The next `tf`
resumes inference. The guide also shows `tf` with explicit references;
choose `rf` when the preceding frame must not contribute.

### Data

Use braces for data. For a short example put them on the frame line:

```text
tf 01 cmd ReserveSeat { seat: string }
timeframe 02 event SeatReserved { seat: '12A' }
```

For larger examples, append `[[BlockId]]` to the frame. Define the matching
`data BlockId { ... }` separately. A block can describe fields or hold
example values. Use numeric suffixes for different samples of a repeated
entity and reuse one reference for identical data.

```mermaid
eventmodeling
tf 01 cmd ReserveSeat [[ReserveSeat01]]
tf 02 evt SeatReserved [[SeatReserved]]
tf 03 cmd ReserveSeat [[ReserveSeat02]]
tf 04 evt SeatReserved [[SeatReserved]]

data ReserveSeat01 {
  seat: '12A'
  fare: 95.5
}
data ReserveSeat02 {
  seat: '12B'
  fare: 80
}
data SeatReserved {
  seat: string
  fare: number
}
```

### Data type annotations

Optionally put a type in backticks immediately before the opening brace,
both inline and in a named block:

```text
tf 01 rmo SeatList `json`{ "seat": "12A" }
tf 02 ui BookingUI [[Screen01]]
data Screen01 `json`{
  "seat": "12A"
}
```

Supported types: `json`, `jsobj`, `figma`, `salt`, `uri`, `md`, `html`,
`text`. The renderer does not apply special processing for any of them.

### Common patterns

| Pattern | Frame types in source order |
| --- | --- |
| State change | `ui` → `cmd` → `evt` |
| State view | `evt` → `rmo` → `ui` |
| Translation | External `evt` → `pcr` → `cmd` → local `evt` |
| Automation | Use a processor as the trigger. The guide names this pattern without prescribing a separate sequence. |

## Gotchas

- Reusing a number anywhere across `tf` and `rf` is an error.
- Reference frame **numbers** with `->>` and data **identifiers** with `[[...]]`.
- A blank line is not the documented reset mechanism. Use `rf` to start an independent flow.
- Keep the header as one word: `eventmodeling`.

## Complete example

```mermaid
eventmodeling
tf 01 ui BookingUI
tf 02 cmd ReserveSeat { seat: '12A' }
tf 03 evt Booking.SeatReserved [[Reservation]]
tf 04 rmo MyTrips
tf 05 ui BookingUI

resetframe 06 event Carrier.FlightCanceled
timeframe 07 processor CancellationProcessor
tf 08 cmd ReleaseSeat
tf 09 evt Booking.SeatReleased
rf 10 rmo MyTrips ->> 03 ->> 09
tf 11 ui BookingUI

data Reservation {
  seat: '12A'
  flight: 'AB123'
}
```
