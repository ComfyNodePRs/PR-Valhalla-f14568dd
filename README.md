# Valhalla — ComfyUI custom nodes and visual tools

This repository hosts open-source components developed for the **Valhalla** creative workflow.

## Available custom nodes

| Node | Stable release | Documentation |
|---|---|---|
| Valhalla Batch Text | [v1.6.3](https://github.com/darkvalley/Valhalla/releases/tag/v1.6.3) | [Source & guide](ComfyUI/Valhalla_BatchText/README.md) · [Wiki](https://github.com/darkvalley/Valhalla/wiki/Batch-Text) |
| Valhalla Multi-Angle Camera | [v1.7.7](https://github.com/darkvalley/Valhalla/releases/tag/multi-angle-camera-v1.7.7) | [Source & guide](ComfyUI/Valhalla_Multi_Angle_Camera/README.md) · [Wiki](https://github.com/darkvalley/Valhalla/wiki/Multi-Angle-Camera) |

Both nodes are separately installable, free to use under the MIT License, and maintained by Werner de Jong. See the [shared Valhalla Wiki](https://github.com/darkvalley/Valhalla/wiki).

## ComfyUI Multi-Angle Camera (v1.7.7)

![Valhalla Multi-Angle Camera — Mara](docs/branding/multi-angle-camera-banner.jpg)

[Valhalla visual identity](docs/branding/VALHALLA-STYLE-GUIDE.md) · [Darkvalley](https://www.darkvalley.nl/)

An interactive reference-image camera editor with two linked viewports, 9 configurable LoRA prompt profiles, selectable batch angles, rectangular range selection, orbit lock, mirrored back preview, per-profile suggested sampling steps, and in-node help. The original image is passed through unchanged; the node outputs prompts rather than generating new images or loading model weights.

This maintenance release repairs stale and duplicate output sockets in saved workflows (including after a restart), preserves supported output links, and makes both camera viewports follow node width and height. See [issue #2](https://github.com/darkvalley/Valhalla/issues/2).

**[Official camera release](https://github.com/darkvalley/Valhalla/releases/tag/multi-angle-camera-v1.7.7)** · [Download camera ZIP](https://github.com/darkvalley/Valhalla/releases/download/multi-angle-camera-v1.7.7/Valhalla_Multi_Angle_Camera_v1.7.7.zip)

[Installation and English guide](ComfyUI/Valhalla_Multi_Angle_Camera/README.md) · [Illustrated Wiki source](ComfyUI/Valhalla_Multi_Angle_Camera/docs/README.md) · [Release notes](ComfyUI/Valhalla_Multi_Angle_Camera/RELEASE_NOTES_v1.7.7.md)

Extract the camera ZIP into `ComfyUI/custom_nodes`, then restart ComfyUI and refresh its frontend. Install the matching LoRA separately. The camera and Batch Text can coexist. Never install the whole multi-node repository as a single custom node.

Optional feature or custom-node requests: [Ko-fi](https://ko-fi.com/darkvalley/commissions?commissionAlias=c667d6fbec#buyShopCommissionModal). The node remains free and MIT-licensed.

## ComfyUI Batch Text (v1.6.3)

A custom ComfyUI node that concatenates an optional native `STRING` list and unlimited dynamic individual text inputs, with a delimiter dropdown, custom separators, an English help popup, and up/down arrows that control the actual processing order of inputs. **In v1.5.4 the selected input order and its original cables are restored after saving, reloading or restarting ComfyUI**, including on modern link stores.

**[Official v1.6.3 release](https://github.com/darkvalley/Valhalla/releases/tag/v1.6.3)** · [Download ZIP](https://github.com/darkvalley/Valhalla/releases/download/v1.6.3/Valhalla_BatchText_v1.6.3.zip)

**[Source code, installation and English documentation](ComfyUI/Valhalla_BatchText/README.md)**  
**[Illustrated user guide and GitHub Wiki source](ComfyUI/Valhalla_BatchText/docs/README.md)** — diagrams, examples, reorder/cable-following instructions, and Wiki publishing guidance.  
**[Release notes v1.6.0](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.0.md)**

**Created by Werner de Jong.** © 2026 Werner de Jong. MIT License. The node has its own [`LICENSE`](ComfyUI/Valhalla_BatchText/LICENSE).

> **Installation note:** Clone or download the repository outside ComfyUI first. Copy the `ComfyUI/Valhalla_BatchText` folder into your ComfyUI `custom_nodes` directory, or use the included PowerShell installer. Do not clone the entire repository directly into `custom_nodes`.

### New in v1.6.3 — Daily logs and persistent port labels

Daily log files use `<workflow_name>_YYYYMMDD.txt` and append a dated entry with a separator and Batch Text node title on each execution. Logging works independently of preview. The selected log folder is persisted in workflow properties across upgrades.

Connected `TEXT:n` sockets display their source output name automatically (for example, `scene_text`). Manual **Rename Slot** labels override these automatic labels and survive save/reload/reordering. Internal `TEXT:n` names remain unchanged.

[Release notes v1.6.3](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.3.md) · [Updated Wiki](https://github.com/darkvalley/Valhalla/wiki)

### Previously in v1.6.0 — Integrated Text Inspector

Optional **Show Preview** (off by default) displays the combined text with a character counter, a configurable 200,000-character display limit, and a dynamically resizable preview. The top-right **ⓘ** opens help. Optional **Write Log** (off by default) reveals the saved log folder and a single **Choose log folder...** button. Full-text UTF-8 logs append to a workflow-specific file. The workflow directory is the default location when known. The original TEXT output and connections remain unchanged.

**[v1.6.0 release notes](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.0.md)** · **[Preview and Logging Wiki guide](ComfyUI/Valhalla_BatchText/docs/wiki/Preview-and-Logging.md)** · [Current source](ComfyUI/Valhalla_BatchText/)

Previous stable release: [v1.5.4](https://github.com/darkvalley/Valhalla/releases/tag/v1.5.4).

## Comfy Registry publishing (maintainers)

The Comfy Registry package is prepared from [`ComfyUI/Valhalla_BatchText`](ComfyUI/Valhalla_BatchText) using its `pyproject.toml` manifest and `.comfyignore`. Only this custom node is packaged; the Valhalla repository as a whole is not an installable node package.

To publish an approved stable version, create the GitHub Actions repository secret `COMFYUICUSTOMNODES` with your Comfy Registry **Publishing API Key**. Confirm the `PublisherId` in `pyproject.toml` matches your Registry publisher (currently configured as `darkvalley`). Open **Actions > Publish Valhalla Batch Text to Comfy Registry > Run workflow** and select the approved `main` revision. The workflow runs Python and JavaScript regression tests, validates Registry metadata, checks the package contents and then publishes with the release notes.

**Publishing is manual only.** Adding metadata or pushing code does not itself publish a Registry version. Registry versions cannot be overwritten; update `[project].version` and the release-notes filename in the workflow for later approved versions.


### Multi-Angle Camera Registry package

The camera has its own [`pyproject.toml`](ComfyUI/Valhalla_Multi_Angle_Camera/pyproject.toml) and package ID `valhalla-multi-angle-camera`. The [camera Registry publishing workflow](https://github.com/darkvalley/Valhalla/actions/workflows/publish-multi-angle-camera-registry.yml) is manual only and uses the same `COMFYUICUSTOMNODES` secret. Confirm the publisher ID and approved version before running it. The GitHub release does not publish to Comfy Registry.
