"""Verify every approved Beta v1.7.7 source blob before release."""
import hashlib
import json
import tomllib
from pathlib import Path

node = Path("ComfyUI/Valhalla_Multi_Angle_Camera")
expected = {'LICENSE': 'd914a08723f02c0c8cce6922ff5a0d5cfae7c2f2', 'README.md': 'fee9dea6f8f827253382059967aea736d5c125ef', '__init__.py': '26deafbfbd2d029f63990845c77cb5983cbb85bc', 'camera_profiles.py': 'f7a21b921eef35334f70019be1a7a601f12f9cbc', 'node.py': 'dc0efc8a912d058bc9ee66bade50282a038c183e', 'package.json': 'e8f9e1d57d1a2178f911a24cd64bcb7524e284bc', 'tests/test_batch_range.mjs': '82853267fa6d772ffda4b19d785d1f71bdf85139', 'tests/test_batch_renderer.mjs': '142ebc8b1fd49e2ea19f1682b800657978fa24f5', 'tests/test_camera_info.mjs': 'd21a96af6d88b1e770505648e3ba5ba2d53b8f7d', 'tests/test_core.mjs': '0fee63fc527b2fa6ad3945ea814948b74de87149', 'tests/test_profiles.py': 'eaf6f19e3ab6e2cf5b925379e443ad0af34d720c', 'tests/test_widget_width.mjs': '4159dc93400998c0150fc03207c42ca12ba0635d', 'tests/test_workflow_ports.mjs': 'a9bb0d3009ab1fd67b27242745306a9c955c45a2', 'web/camera_core.js': 'bd1c9980e9eec138a8191e9f32999a84ab8108c3', 'web/camera_info.js': '5219fb44d86fec8ec5f5ccf7f2427b1508e765c6', 'web/camera_lora_profiles.json': 'bd6c7c7065b54e40a4468b4857eace5dc01e3fc1', 'web/camera_renderer.js': '2b1fbe6b92110694a28afd54dc81156173167492', 'web/camera_workflow.js': '3992f592679e137dd347bad0a784524d0e2c57ff', 'web/valhalla_multi_angle.js': '3a01832e2545c27df40025a41e23446630ce1cc6'}
for name, sha in expected.items():
    data = (node / name).read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert actual == sha, f"Approved source mismatch: {name}"
meta = tomllib.loads((node / "pyproject.toml").read_text(encoding="utf-8"))
assert meta["project"]["version"] == "1.7.7"
assert meta["project"]["name"] == "valhalla-multi-angle-camera"
assert meta["tool"]["comfy"]["PublisherId"] == "darkvalley"
assert json.loads((node / "package.json").read_text())["version"] == "1.7.7"
print(f"Verified {len(expected)} approved Beta source blobs and package identity.")
