"""Decision 0012: the only images in git are generated research charts in docs/results/figures/.

Every tracked image there must be a lowercase `.png` listed in the folder's README, at most 500 KB,
drawn by matplotlib (its `Software` stamp), with a generator that exists in the repo. Any other
image or media file anywhere in the repo stays blocked by CI ("Block media, weights and large
files"). No downloads, no git needed beyond `git ls-files`."""

import re
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG = "docs/results/figures"
ALLOWED = re.compile(rf"^{FIG}/[a-z0-9_]+\.png$")
MEDIA = re.compile(
    r"\.(mp4|avi|mov|mkv|pt|pth|ckpt|onnx|safetensors|npy|npz|h5|zip|tar|gz|jpg|jpeg|png|gif"
    r"|bmp|tif|tiff|webp|heic)$",
    re.I,
)
MAX_BYTES = 500_000


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
    return out.stdout.splitlines()


def png_text(data: bytes) -> dict[str, str]:
    """tEXt chunks of a PNG; raises if the file is not a PNG."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    i, meta = 8, {}
    while i + 8 <= len(data):
        (n,) = struct.unpack(">I", data[i : i + 4])
        kind, body = data[i + 4 : i + 8], data[i + 8 : i + 8 + n]
        if kind == b"tEXt" and b"\0" in body:
            k, v = body.split(b"\0", 1)
            meta[k.decode("latin1")] = v.decode("latin1")
        if kind == b"IEND":
            break
        i += 12 + n
    return meta


def manifest() -> dict[str, str]:
    """File name -> generator path, from the README table of the figures folder."""
    rows = {}
    for line in (ROOT / FIG / "README.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| `([a-z0-9_]+\.png)` \| `([^`]+)`", line)
        if m:
            rows[m[1]] = m[2]
    return rows


def test_media_outside_the_figures_folder_is_still_blocked():
    bad = [f for f in tracked() if MEDIA.search(f) and not ALLOWED.match(f)]
    assert not bad, f"media/weights must not be committed: {bad}"


def test_every_figure_is_a_listed_small_generated_chart():
    figs = [f for f in tracked() if f.startswith(FIG + "/") and f != f"{FIG}/README.md"]
    listed = manifest()
    for f in figs:
        assert ALLOWED.match(f), f"{f}: only lowercase .png charts are allowed in {FIG}"
        name, data = Path(f).name, (ROOT / f).read_bytes()
        assert name in listed, f"{f} is not listed in {FIG}/README.md"
        assert (ROOT / listed[name]).exists(), f"{f}: generator {listed[name]} not in the repo"
        assert len(data) <= MAX_BYTES, f"{f}: {len(data)} bytes > {MAX_BYTES}"
        assert png_text(data).get("Software", "").startswith("Matplotlib"), (
            f"{f}: not drawn by matplotlib (no Software stamp); photos and frames stay out of git"
        )
    assert set(listed) <= {Path(f).name for f in figs}, "README lists a figure that is not in git"


def test_png_checks_reject_a_photo_like_file():
    assert png_text(b"\x89PNG\r\n\x1a\n" + b"\0\0\0\0IEND\xaeB`\x82") == {}
    try:
        png_text(b"\xff\xd8\xff\xe0JFIF")
    except ValueError:
        pass
    else:
        raise AssertionError("a JPEG must not pass as a PNG")
    assert not ALLOWED.match(f"{FIG}/frame_0001.jpg") and not ALLOWED.match("docs/x.png")
    assert not ALLOWED.match(f"{FIG}/sub/p1.png") and not ALLOWED.match(f"{FIG}/P1.PNG")
