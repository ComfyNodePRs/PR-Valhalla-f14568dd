# Publish the shared Valhalla Wiki

The GitHub Wiki is a separate repository, https://github.com/darkvalley/Valhalla.wiki.git. The source is split across the shared [Home and sidebar](../../../../docs/wiki/), the Batch Text guide in this directory, and [Multi-Angle Camera](../../../Valhalla_Multi_Angle_Camera/docs/wiki/).

The existing [Wiki publishing workflow](https://github.com/darkvalley/Valhalla/actions/workflows/publish-batchtext-wiki.yml), now named **Publish Valhalla Wiki**, synchronizes both nodes and the central navigation on main, or via **Run workflow**. Existing Batch Text page names and diagram URLs are preserved. The old local Home and sidebar files are historical sources and are no longer published. No pages outside the explicit list are deleted.

An existing Wiki checkout must be accessible; if the workflow cannot clone it, check permissions and initialize a Home page in the Wiki tab only if it has never been initialized. Rerun after resolving the problem.

## Local PowerShell alternative

From an up-to-date clone of darkvalley/Valhalla with authenticated Git for Windows, run:

```powershell
.\ComfyUI\Valhalla_BatchText\docs\wiki\Publish-Valhalla-Wiki.ps1
```

The script updates both nodes' explicit pages and never force-pushes. It refuses to publish from a dirty Wiki checkout.
