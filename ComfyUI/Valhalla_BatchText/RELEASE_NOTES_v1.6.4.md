# Valhalla Batch Text v1.6.4 — Input port name separator

Stable release based on production `darkvalley/Valhalla`, main commit `ca2b80a11fd9e8897cde0b8dd7e1042a3f2bbc8e`.

- **Input port name** is first in the delimiter dropdown; **None (direct)** remains the default.
- Each connected input receives a heading such as `---------------- test123 ----------------`, including the first port. Sections and text are separated by blank lines.
- Automatic source names and manual Rename Slot labels are resolved live before queueing, including after socket reordering; canonical IDs remain unchanged.
- One header per connected TEXT_LIST group, with blank lines between list items. All other delimiters behave as in v1.6.3.
- Output includes the headers in the same way in preview, output TEXT and logs.

## Test status

43 Python unit tests and four JavaScript regression suites pass. The maintainer confirmed the new mode working in local ComfyUI. The tested runtime is promoted unchanged.

## Install

Stop ComfyUI, back up the existing node, replace the existing `Valhalla_BatchText` folder with this package, then restart and refresh. Do not keep duplicate active copies.

MIT License · © 2026 Werner de Jong.
