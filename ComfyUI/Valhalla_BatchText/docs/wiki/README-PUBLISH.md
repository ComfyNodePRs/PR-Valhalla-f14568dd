# Publish the Batch Text Wiki

The GitHub Wiki is a separate repository, https://github.com/darkvalley/Valhalla.wiki.git. The navigation and About page are in [docs/wiki](../../../../docs/wiki/); the Batch Text guide is in this directory. Camera documentation is maintained in its [own Wiki](https://github.com/darkvalley/Valhalla-Multi-Angle-Camera/wiki).

The [Wiki publishing workflow](https://github.com/darkvalley/Valhalla/actions/workflows/publish-batchtext-wiki.yml) synchronizes only Batch Text and the root navigation on main, or via **Run workflow**. It removes exactly the seven migrated camera pages, leaving all unrelated Wiki pages and Git history intact. Batch Text page names and diagram URLs stay unchanged.

An existing Wiki checkout must be accessible. If the workflow cannot clone it, verify permissions and initialize a Home page only if it has never been initialized.

## Local PowerShell alternative

From an up-to-date clone of darkvalley/Valhalla with authenticated Git for Windows, run:

```powershell
.\ComfyUI\Valhalla_BatchText\docs\wiki\Publish-Valhalla-Wiki.ps1
```

The script updates the same explicit Batch Text pages and removes the migrated camera pages; it rejects a dirty checkout and never force-pushes.
