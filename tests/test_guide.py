from fraudscope.ui.grace3d import STATES, build_html, still_data_uri
from fraudscope.ui.guide_text import FALLBACK, QUESTIONS, answer, story
from fraudscope.ui.mascot import bubble


def test_live_grace_page_has_model_and_still():
    page = build_html("point")
    assert page.startswith("<!doctype html>")
    assert '"state": "point"' in page
    assert "grace.glb" in page and "three@" in page
    assert still_data_uri() in page
    for state in STATES:
        assert f'"state": "{state}"' in build_html(state)
    assert '"state": "idle"' in build_html("not-a-state")


def test_bubble_escapes_unless_raw():
    assert "&lt;b&gt;" in bubble("<b>hi</b>")
    assert "<b>hi</b>" in bubble("<b>hi</b>", raw_html=True)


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
