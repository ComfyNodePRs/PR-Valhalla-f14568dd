# Valhalla Batch Text — ComfyUI custom node

![Valhalla Batch Text — Darkvalley](ComfyUI/Valhalla_BatchText/docs/branding/batch-text-banner.jpg)

The official production repository for **Valhalla Batch Text**, created by Werner de Jong (Darkvalley / Valhalla’s Calling). Free to use under the MIT License.

[Official release v1.6.5](https://github.com/darkvalley/Valhalla/releases/tag/v1.6.5) · [Wiki](https://github.com/darkvalley/Valhalla/wiki) · [Comfy Registry](https://registry.comfy.org/nodes/valhalla-batch-text) · [Report an issue](https://github.com/darkvalley/Valhalla/issues)

## ComfyUI Batch Text (v1.6.5)

A custom ComfyUI node that concatenates an optional native `STRING` list and unlimited dynamic individual text inputs, with a delimiter dropdown, custom separators, an English help popup, and up/down arrows that control the actual processing order of inputs. **In v1.5.4 the selected input order and its original cables are restored after saving, reloading or restarting ComfyUI**, including on modern link stores.

**[Official v1.6.5 release](https://github.com/darkvalley/Valhalla/releases/tag/v1.6.5)** · [Download ZIP](https://github.com/darkvalley/Valhalla/releases/download/v1.6.5/Valhalla_BatchText_v1.6.5.zip)

**[Source code, installation and English documentation](ComfyUI/Valhalla_BatchText/README.md)**  
**[Illustrated user guide and GitHub Wiki source](ComfyUI/Valhalla_BatchText/docs/README.md)** — diagrams, examples, reorder/cable-following instructions, and Wiki publishing guidance.  
**[Release notes v1.6.0](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.0.md)**

**Created by Werner de Jong.** © 2026 Werner de Jong. MIT License. The node has its own [`LICENSE`](ComfyUI/Valhalla_BatchText/LICENSE).

> **Installation note:** Clone or download the repository outside ComfyUI first. Copy the `ComfyUI/Valhalla_BatchText` folder into your ComfyUI `custom_nodes` directory, or use the included PowerShell installer. Do not clone the entire repository directly into `custom_nodes`.

### New in v1.6.5 — Ko-fi and Manager banner

The English Info popup contains an optional [Ko-fi link](https://ko-fi.com/darkvalley) to support the creator. The node remains free to use under MIT. The artwork is also prepared as a Registry/Manager banner.

[Release notes v1.6.5](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.5.md)

### Previously in v1.6.4 — Input port name separator

Choose **Input port name** (the first dropdown option) to add a heading for each connected input, using its visible automatic or manually renamed port name:

```text
---------------- test123 ----------------

First text

---------------- description ----------------

Second text
```

The first port receives a heading too. The native list has one heading and blank lines between its items. Input order, existing delimiters, preview and logging are preserved.

[Release notes v1.6.4](ComfyUI/Valhalla_BatchText/RELEASE_NOTES_v1.6.4.md) · [Separator guide](https://github.com/darkvalley/Valhalla/wiki/Combining-Inputs-and-Delimiters)

### Previously in v1.6.3 — Daily logs and persistent port labels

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

## Other Valhalla tools

Multi-Angle Camera has moved to its [own production repository](https://github.com/darkvalley/Valhalla-Multi-Angle-Camera). Historical camera releases and closed issues remain available here for existing users; all new camera releases, documentation and issues belong in the separate repository.
