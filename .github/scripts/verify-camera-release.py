"""Verify every approved Beta v1.7.4 source blob before release."""
import hashlib
import json
import tomllib
from pathlib import Path

node = Path("ComfyUI/Valhalla_Multi_Angle_Camera")
expected = {'LICENSE': 'd914a08723f02c0c8cce6922ff5a0d5cfae7c2f2', 'README.md': '8dbace075d48531fce5a1941e3647187321df5c9', '__init__.py': '26deafbfbd2d029f63990845c77cb5983cbb85bc', 'camera_profiles.py': 'f7a21b921eef35334f70019be1a7a601f12f9cbc', 'node.py': 'dc0efc8a912d058bc9ee66bade50282a038c183e', 'package.json': '95ab5dc9ff83e93294539c2922280ba503cdf2eb', 'tests/test_batch_range.mjs': '82853267fa6d772ffda4b19d785d1f71bdf85139', 'tests/test_batch_renderer.mjs': '142ebc8b1fd49e2ea19f1682b800657978fa24f5', 'tests/test_camera_info.mjs': 'd21a96af6d88b1e770505648e3ba5ba2d53b8f7d', 'tests/test_core.mjs': '0fee63fc527b2fa6ad3945ea814948b74de87149', 'tests/test_profiles.py': 'eaf6f19e3ab6e2cf5b925379e443ad0af34d720c', 'web/camera_core.js': 'ad0780831e33748240a5e42391191f3a40909cbe', 'web/camera_info.js': 'd207382717c5e43371a8b74015428f28f885d558', 'web/camera_lora_profiles.json': 'bd6c7c7065b54e40a4468b4857eace5dc01e3fc1', 'web/camera_renderer.js': '2b1fbe6b92110694a28afd54dc81156173167492', 'web/valhalla_multi_angle.js': '36fc078d8e33bd530c6cd7035193415d88575f75'}
for name, sha in expected.items():
    data = (node / name).read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert actual == sha, f"Approved source mismatch: {name}"
meta = tomllib.loads((node / "pyproject.toml").read_text(encoding="utf-8"))
assert meta["project"]["version"] == "1.7.4"
assert meta["project"]["name"] == "valhalla-multi-angle-camera"
assert meta["tool"]["comfy"]["PublisherId"] == "darkvalley"
assert json.loads((node / "package.json").read_text())["version"] == "1.7.4"
print(f"Verified {len(expected)} approved Beta source blobs and package identity.")
