from studio import audio_check as ac

SCRIPT = {"sections": [{"narration": "あ" * 500}, {"narration": "い" * 500}, {"narration": "う" * 500}]}


def test_cps_flags_too_fast_and_too_slow():
    bad = ac.cps_check(SCRIPT, {"01": 100.0, "02": 60.0, "03": 150.0})        # 5.0 ok, 8.3 fast, 3.3 slow
    assert [b["section"] for b in bad] == [2, 3]


def test_script_ratio_detects_english():
    assert ac.script_ratio("Read the following Japanese text as a narrator") > 0.9
    assert ac.script_ratio("信長の最期として語られてきた場面") == 0.0


def test_similarity_and_asr_check_catch_wrong_language_and_skipped_text():
    sc = {"sections": [{"narration": "信長の最期として語られてきた場面には記録に見当たらないものが含まれています"}] * 2}
    outs = {"a.wav": "Read the following Japanese text 信長の最期として語られてきた場面には記録に見当たらないものが含まれています", "b.wav": "信長の最期"}
    bad = ac.asr_check(sc, ["a.wav", "b.wav"], lambda p: outs[p])
    assert [b["section"] for b in bad] == [1, 2]                                  # 1: English read aloud, 2: text skipped
    good = ac.asr_check({"sections": [sc["sections"][0]]}, ["g.wav"], lambda p: sc["sections"][0]["narration"])
    assert good == []
