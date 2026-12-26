# Packet diagram

**Keyword:** `packet` (v11.9.0+; use `packet-beta` on older versions, still accepted as an alias) · **Since:** v11.0.0 · **Docs:** https://mermaid.js.org/syntax/packet.html

Lay out packet fields or register contents by bit position and width.

## When to use / When not to use

- Use for fixed-width headers, flags, and register layouts.
- Use a sequence diagram for messages exchanged over time rather than the fields inside one message.

## Minimal example

```mermaid
packet
0: "Valid"
1-7: "Length"
```

## Syntax

After `packet`, optionally add `title Frame header` on its own line. Alternatively, use top-level YAML `title` as below. Give each field a line with a bit specification, colon, and double-quoted description.

| Form | Meaning |
| --- | --- |
| `0: "Flag"` | A single bit at index 0. |
| `1-7: "Count"` | Inclusive range; width is end minus start plus one. |
| `+8: "Code"` | v11.7.0+: consume eight bits starting after the previous field, or at zero for the first field. |
| `+1: "Ready" %% Status flag` | One bit with a trailing `%%` comment. |

Mix counts and absolute offsets. For example, `+1` then `+8` consumes bits 0 through 8; the next explicit range starts at 9.

## Configuration

Use `config.packet` in frontmatter. The syntax page links to the [packet configuration schema](https://mermaid.js.org/config/schema-docs/config-defs-packet-diagram-config.html) for further settings.

| Key | Default | Effect |
| --- | --- | --- |
| `showBits` | Not specified | Set `true` to display bit numbers. |
| `bitsPerRow` | `32` | Number of bit positions per row. |
| `bitOrder` | Low to high | v12.0.0+: `descending` mirrors each row independently. |

The source comments out `config.themeVariables.packet` because of a style propagation bug. These are **inactive reference values**, not reliable styling controls:

| Key | Listed default | Intended effect |
| --- | --- | --- |
| `byteFontSize` | `10px` | Position text size. |
| `startByteColor`, `endByteColor` | `black` | Start and end number colors. |
| `labelColor`, `labelFontSize` | `black`, `12px` | Field text. |
| `titleColor`, `titleFontSize` | `black`, `14px` | Title text. |
| `blockStrokeColor`, `blockStrokeWidth` | `black`, `1` | Field outlines. |
| `blockFillColor` | `#efefef` | Field background. |

## Gotchas

- The diagram moved out of beta in v11.9.0 (changelog #6510). Older hosts accept only `packet-beta`; v11.9.0+ accept both, so `packet-beta` is the safe choice when the host version is unknown.
- Always declare low bits first, even in descending mode. Use `0-7`, never `7-0`.
- With descending 32-bit rows, the second row reads 63 to 32. An incomplete last row has padding on the left, not the right.
- After resizing a counted field, check any following absolute offsets.

## Complete example

```mermaid
---
title: Sensor control register
config:
  packet:
    showBits: true
    bitsPerRow: 16
    bitOrder: descending
---
packet
+8: "Threshold"
8-11: "Mode"
12: "EN"
+3: "Reserved"
```
