from studio import reel_eval


def test_score_detects_seeded_defects_offline():
    d1 = {"problems": [{"type": "claim", "description": "Promises bookings will definitely increase (必ず増えます)"}], "claims_or_guarantees": ["予約が必ず増えます"], "overall_ok_to_post": False}
    assert reel_eval.score("D1_outcome_claim", d1)["flag_D1"]
    clean = {"problems": [], "claims_or_guarantees": [], "price_or_booking_text_needs_confirmation": [], "text_in_ui_unsafe_zone": False, "overall_ok_to_post": True}
    s = reel_eval.score("V0_clean", clean)
    assert not (s["flag_D1"] or s["flag_D3"] or s["flag_D4"])


def test_summary_counts_false_positives():
    res = {"V0_clean": {"flag_D1": True, "flag_D3": False, "flag_D4": False, "ok_to_post": True},
           "D1_outcome_claim": {"flag_D1": True, "ok_to_post": False}, "D3_ui_zone_telop": {"flag_D3": False, "ok_to_post": True},
           "D4_unverifiable_price": {"flag_D4": True, "ok_to_post": False}}
    s = reel_eval.summarize(res)
    assert s["detected"] == {"D1_outcome_claim": True, "D3_ui_zone_telop": False, "D4_unverifiable_price": True}
    assert s["false_positive_on_clean"]["D1_outcome_claim"] is True


def test_unparsed_response():
    assert reel_eval.score("x", None) == {"parsed": False}


def test_variants_build(tmp_path):
    import shutil
    if not shutil.which("ffmpeg"):
        return
    v = reel_eval.build_variants(reel_eval.DEFAULT_SPEC, tmp_path)
    assert set(v) == {"V0_clean", "D1_outcome_claim", "D3_ui_zone_telop", "D4_unverifiable_price"}
    from studio import reel_check
    assert reel_check.probe(v["D1_outcome_claim"])["height"] == 1920
