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


def test_chunk_text_and_style_override(monkeypatch):
    from studio import voice
    t = "これは一文目です。" * 10 + "これは最後の文です。"
    ch = voice.GeminiVoice.chunk_text(t, 40)
    assert "".join(ch) == t and all(len(c) <= 40 or "。" not in c[:-1] for c in ch) and len(ch) > 1
    assert voice.GeminiVoice.chunk_text(t, 0) == [t]
    v = voice.GeminiVoice(sleep=lambda s: None)
    assert "English" not in v._style("ja") and "Japanese" in v._style("ja")      # default direction unchanged
    monkeypatch.setenv("VOICE_STYLE_JA", "none")
    assert v._style("ja") == ""
    monkeypatch.setenv("VOICE_STYLE_JA", "jp")
    assert "日本語" in v._style("ja")


def test_run_asr_regenerates_failing_section_once_and_passes(tmp_path, monkeypatch):
    import json
    from studio import audio_check as ac
    monkeypatch.setenv("COST_LEDGER", str(tmp_path / "costs.csv"))
    (tmp_path / "COST_CAPS.json").write_text('{"monthly_jpy": 100000, "daily_jpy": 100000}')
    (tmp_path / "voice").mkdir()
    for i in (1, 2):
        (tmp_path / "voice" / f"section_{i:02d}.wav").write_bytes(b"x")
    sc = {"sections": [{"narration": "信長の最期として語られてきた場面には記録に見当たらないものが含まれています"}] * 2}
    state = {"fixed": False}

    def transcribe(p):
        p = str(p)
        if p.endswith("section_01.wav") and not state["fixed"]:
            return "Read the following Japanese text"
        return sc["sections"][0]["narration"]

    def regen(i):
        state["fixed"] = True
    bad = ac.run_asr(tmp_path, sc, {"01": 100.0, "02": 100.0}, transcribe=transcribe, regenerate=regen)
    assert bad == [] and state["fixed"]
