"""Check that the downloadable films match the website. Requires FFprobe."""

import json
import re
import subprocess
from pathlib import Path

import pytest

FILMS = Path(__file__).resolve().parents[1] / "docs/films"
INDEX = json.loads((FILMS / "index.json").read_text())


def probe(path, *args):
    return json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-of", "json", *args, path],
            text=True,
        )
    )


@pytest.mark.parametrize("key", INDEX)
def test_film(key):
    film = INDEX[key]
    path = FILMS / f"{key}.mp4"
    metadata = probe(path, "-show_streams", "-show_chapters")
    streams = {s["codec_type"]: s for s in metadata["streams"]}
    video = streams["video"]
    assert video["codec_name"] == "h264"
    assert (video["width"], video["height"]) == (1920, 1080)
    assert video["r_frame_rate"] == "30/1"
    assert streams["audio"]["codec_name"] == "aac"
    for track in ("video", "audio"):
        assert abs(float(streams[track]["duration"]) - film["duration"]) < 0.04
    assert streams["subtitle"]["codec_name"] == "mov_text"
    assert streams["subtitle"]["tags"]["language"] == "eng"
    assert [
        [float(chapter["start_time"]), chapter["tags"]["title"]]
        for chapter in metadata["chapters"]
    ] == film["chapters"]

    # Compare every timed MP4 caption with the WebVTT used by the player.
    packets = probe(path, "-select_streams", "s:0", "-show_packets")["packets"]
    subtitles = [
        (float(p["pts_time"]), float(p["duration_time"]))
        for p in packets
        if int(p["size"]) > 2
    ]
    vtt = (FILMS / f"{key}.vtt").read_text()
    times = re.findall(r"00:(\d+):(\d+\.\d+)", vtt)
    assert len(times) == 2 * len(subtitles) > 0
    seconds = [int(m) * 60 + float(s) for m, s in times]
    assert seconds == sorted(seconds)
    assert seconds[-1] <= film["duration"]
    for i, (start, duration) in enumerate(subtitles):
        assert duration > 0
        assert abs(start - seconds[i * 2]) < 0.001
        assert abs(start + duration - seconds[i * 2 + 1]) < 0.001

    with path.open("rb") as source:
        header = source.read(1024)
        assert b"moov" in header and b"mdat" not in header
