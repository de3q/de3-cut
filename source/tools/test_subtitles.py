"""Subtitle pipeline checks that do not need a user database."""
from pathlib import Path

from de3cut import analyze, pipeline, subtitles

WORDS = [
    {"word": "Мы", "start": 1.0, "end": 1.2},
    {"word": "делаем", "start": 1.2, "end": 1.9},
    {"word": "«много»", "start": 1.9, "end": 2.4},
    {"word": "плохих", "start": 2.4, "end": 3.0},
]

# 1. Clip settings carry every key build_ass consumes.
built = pipeline._clip_settings(pipeline.normalize_options({}))
missing = {"sub_free", "sub_position", "sub_size", "sub_font", "sub_speed", "sub_offset"} - set(built)
assert not missing, missing

# 2. Every position renders; a free position is honoured and bad values don't crash.
for position in subtitles.POSITIONS:
    for free in (None, [0.5, 0.4], [], ["x", "y"], "nope"):
        text = subtitles.build_ass(WORDS, 0.5, 3.5, hook="Проверка", position=position,
                                   free_pos=free, font="montserrat")
        lines = [l for l in text.splitlines() if l.startswith("Dialogue:")]
        assert lines and "\\pos(" in lines[-1], (position, free)
        if free == [0.5, 0.4] and position == "middle":
            assert "\\an5\\pos(540,768)" in lines[-1], lines[-1]

# 3. Typography is normalised.
assert subtitles._clean("«Привет» — тест\u2026\u00a0ёлка \U0001F600") == '"Привет" - тест... ёлка'

# 4. Words that start at zero are clip-relative and get the clip offset.
rel = [{"word": "a", "start": 0.0, "end": 0.5}]
assert analyze.clip_words({"start": 40.0, "end": 50.0, "words": rel})[0]["start"] == 40.0
abs_words = [{"word": "a", "start": 40.5, "end": 41.0}]
assert analyze.clip_words({"start": 40.0, "end": 50.0, "words": abs_words}) == abs_words
origin = [{"word": "a", "start": 0.66, "end": 0.76}]
assert analyze.clip_words({"start": 0.36, "end": 16.22, "words": origin}) == origin

# 5. The ASS file for a Russian clip is non-empty and timed to the clip window.
path = Path(r"D:\ViralCut\tools\_ru.ass")
path.write_text(subtitles.build_ass(WORDS, 0.5, 3.5, hook="Хук", position="middle",
                                    free_pos=[0.5, 0.42], font="stalinist"), encoding="utf-8")
assert "\\an5\\pos(540,806)" in path.read_text(encoding="utf-8")
path.unlink()

# 6. Clip speed scales both ASS and SRT timelines.
fast = subtitles.build_ass(WORDS, 0.5, 3.5, clip_speed=2.0, font="montserrat")
first = next(line for line in fast.splitlines() if line.startswith("Dialogue: 0"))
assert "0:00:00.25" in first, first
srt = subtitles.to_srt(WORDS, 0.5, 3.5, clip_speed=2.0)
assert "00:00:00,250 -->" in srt, srt

# 7. Speed/camera settings survive normalization.
opts = pipeline.normalize_options({"speed": 5, "zoom": 9, "focus_x": -1, "focus_y": 7})
assert opts["speed"] == 2.0 and opts["zoom"] == 2.5
assert opts["focus_x"] == 0.0 and opts["focus_y"] == 1.0
settings = pipeline._clip_settings(opts)
assert {"speed", "zoom", "focus_x", "focus_y"} <= set(settings)

print("OK: subtitle regression checks passed")
