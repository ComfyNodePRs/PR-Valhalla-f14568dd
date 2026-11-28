# Valhalla Batch Text v1.6.5

![Valhalla Batch Text — Darkvalley](https://raw.githubusercontent.com/darkvalley/Valhalla/main/ComfyUI/Valhalla_BatchText/docs/branding/batch-text-banner.jpg)

**ComfyUI custom node · © 2026 Werner de Jong · MIT License**

Valhalla Batch Text combines connected text values and optional native ComfyUI STRING lists into one text output. It preserves the chosen input order, supports configurable delimiters, optional text preview and optional logging.

**Latest stable release:** [v1.6.5](https://github.com/darkvalley/Valhalla/releases/tag/v1.6.5) · [Download installable ZIP](https://github.com/darkvalley/Valhalla/releases/download/v1.6.5/Valhalla_BatchText_v1.6.5.zip).

## New in v1.6.5

- The Info popup now includes an optional [Ko-fi support link](https://ko-fi.com/darkvalley). Batch Text remains free under the MIT License.
- The new Darkvalley Valhalla Batch Text banner is bundled and configured for ComfyUI Manager and Registry.
- Existing text processing, saved workflows, inputs, separators and logs are unchanged.

## Previously in v1.6.4

- **Input port name** is the first delimiter dropdown option.
- Automatically generated headings such as `---------------- test123 ----------------` use the current visible input label, including manual names.
- Every connected input has its own section; TEXT_LIST has one section with blank lines between its items.
- The selected processing order, existing separators, preview and logs work as before.

[See the separator examples](Combining-Inputs-and-Delimiters#input-port-name-separator-v164).

## Previously in v1.6.3

- **Daily workflow logs:** one `<workflow_name>_YYYYMMDD.txt` file per workflow, with a separated, dated entry for each run.
- **Durable log folder:** the selected path survives workflow save/reload and frontend upgrades.
- **Logging independent of preview:** you can enable `write_log` while `show_preview` is off.
- **Automatic input names:** a connected `scene_text` output appears as `scene_text` on the Batch Text input, while its technical ID stays `TEXT:n`.
- **Persistent manual labels:** **Rename Slot** names survive new connections, input reordering and reopening the workflow.

![Input ordering illustration](https://raw.githubusercontent.com/darkvalley/Valhalla/main/ComfyUI/Valhalla_BatchText/docs/images/05-reordering-inputs.svg)

## Wiki navigation

- [Batch Text overview](Batch-Text)
- [Automatic and Manual Input Labels](Automatic-and-Manual-Input-Labels)
- [Preview and Logging](Preview-and-Logging)
- [Reordering Inputs](Reordering-Inputs)
- [Using TEXT_LIST](Using-TEXT-LIST)
- [Combining Inputs and Delimiters](Combining-Inputs-and-Delimiters)
- [Installation and Troubleshooting](Installation-and-Troubleshooting)

**Source code:** [ComfyUI/Valhalla_BatchText](https://github.com/darkvalley/Valhalla/tree/main/ComfyUI/Valhalla_BatchText).

For other tools, visit [Valhalla Multi-Angle Camera](https://github.com/darkvalley/Valhalla-Multi-Angle-Camera), now maintained independently.
