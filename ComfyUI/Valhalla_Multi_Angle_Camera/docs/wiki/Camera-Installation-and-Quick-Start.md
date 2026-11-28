# Camera installation and quick start

1. Download [Valhalla_Multi_Angle_Camera_v1.7.4.zip](https://github.com/darkvalley/Valhalla/releases/download/multi-angle-camera-v1.7.4/Valhalla_Multi_Angle_Camera_v1.7.4.zip).
2. Extract it so that `ComfyUI/custom_nodes/Valhalla_Multi_Angle_Camera/__init__.py` exists. Do not install the entire Valhalla repository inside custom_nodes. Batch Text can remain installed independently.
3. Restart the backend and refresh the ComfyUI frontend. No additional dependencies beyond standard ComfyUI are needed.
4. Add **Valhalla Multi-Angle Camera** from category Valhalla/Camera and connect an IMAGE.
5. Select the matching profile and load its corresponding LoRA separately in your generation workflow.
6. Drag the camera, select framing, and connect `image` and `prompt` to the image-edit node. Or connect `batch_prompt` for a list of poses.

On Windows, optionally unpack the ZIP outside ComfyUI and run the included installer:
```powershell
.\Install-Valhalla-Multi-Angle-Camera.ps1 -ComfyUIPath 'C:\path\to\ComfyUI'
```
It backs up an existing camera folder outside custom_nodes and preserves extra versioned profile JSON files. Stop ComfyUI before upgrading. If migrating from beta before v1.7.0, recreate the camera node or reconnect all outputs: there is no automatic port-index migration.

[Controls](Camera-Controls) · [Workflow examples](Camera-Workflow-Examples)
