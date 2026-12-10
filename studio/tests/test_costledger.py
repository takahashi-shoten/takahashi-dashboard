from studio import costledger as costlog


def test_append_and_totals(tmp_path):
    p = tmp_path / "c.csv"
    costlog.append(p, run_id="1", module="m", model="x", est_yen=10.5, status="推定")
    costlog.append(p, run_id="2", module="m", model="x", est_yen=4, status="実測")
    costlog.append(p, run_id="3", module="m", model="x", est_yen="", status="未特定", note="cancelled run")
    t, n = costlog.totals(p)
    assert t == {"推定": 10.5, "実測": 4.0} and n == 1
    assert p.read_text(encoding="utf-8").splitlines()[0].startswith("date_utc,run_id")
