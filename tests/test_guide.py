from fraudscope.ui.guide_text import FALLBACK, QUESTIONS, answer, story
from fraudscope.ui.mascot import POSES, grace_svg, guide


def test_grace_svg_poses_render():
    for pose in POSES:
        svg = grace_svg(pose, 100)
        assert svg.startswith("<svg") and svg.endswith("</svg>")
    assert 'scale(-1 1)' in grace_svg("idle", flip=True)


def test_guide_escapes_unless_raw():
    assert "&lt;b&gt;" in guide("<b>hi</b>")
    assert "<b>hi</b>" in guide("<b>hi</b>", raw_html=True)


def test_story_uses_stats():
    chapters = story({"rings": 132, "reviews": 2256, "median_fake_ratio": 0.92, "critical": 122})
    assert len(chapters) >= 4
    assert any("132 groups" in body for _, body in chapters)


def test_answer_matches_preset_and_free_text():
    first = next(iter(QUESTIONS))
    assert answer(first)[0] == first
    assert answer("what are the squares in the picture")[0] == "How do I read the network picture?"
    assert answer("why is some text gibberish")[0] == "Why do some reviews look like gibberish?"
    assert answer("what's the weather")[1] == FALLBACK
    assert answer("")[1] == FALLBACK
