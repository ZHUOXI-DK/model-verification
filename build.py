"""Build a reproducible skills-only ZIP from an explicit list of assets."""
from pathlib import Path
import hashlib
import json
import zipfile

FILES = (
    "LICENSE",
    ".codex-plugin/plugin.json", "assets/mark.png", "README.md",
    "skills/model-verification/SKILL.md",
    "skills/model-verification/agents/openai.yaml",
    "skills/model-verification/assets/icon.svg",
    "skills/model-verification/references/model-tests.md",
    "skills/model-verification/references/simulation.md",
    "skills/model-verification/scripts/verification.py",
)


def pack(entries, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        for key, data in sorted(entries.items()):
            meta = zipfile.ZipInfo(key, (2026, 1, 1, 0, 0, 0))
            meta.create_system = 3
            meta.external_attr = 0o100644 << 16
            z.writestr(meta, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(path) as z:
        if z.testzip() or set(z.namelist()) != set(entries):
            raise ValueError("The archive failed the integrity check.")
    print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    plugin = here / "plugins/model-verification"
    data = {key: (plugin / key).read_bytes() for key in FILES}
    version = json.loads(data[".codex-plugin/plugin.json"])["version"]
    pack(data, here / "dist" / f"Model-Verification-v{version}.zip")
