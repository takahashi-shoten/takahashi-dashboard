"""Append one row per API run to the project's costs.csv (PROTOCOL 9c). Usage: costlog.append(path, provider, model, purpose, run_id, input_tokens, output_tokens, images=0, price_in_per_m=None, price_out_per_m=None)."""
import csv, datetime, os

KEYS = ["timestamp_utc", "project", "provider", "model", "purpose", "run_id", "input_tokens", "output_tokens_incl_thinking", "images", "jpy_low", "jpy_high", "basis", "source"]


def append(path, provider, model, purpose, run_id, input_tokens, output_tokens, images=0, price_in_per_m=None, price_out_per_m=None, jpy_per_usd=150, project="global_demand", source=""):
    jpy = None if price_in_per_m is None or price_out_per_m is None else round((input_tokens * price_in_per_m + output_tokens * price_out_per_m) / 1e6 * jpy_per_usd, 1)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, KEYS)
        if new:
            w.writeheader()
        w.writerow(dict(timestamp_utc=datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", project=project, provider=provider, model=model, purpose=purpose, run_id=run_id,
                        input_tokens=input_tokens, output_tokens_incl_thinking=output_tokens, images=images, jpy_low=jpy, jpy_high=jpy,
                        basis="tokens=measured; price=" + ("given" if jpy is not None else "unknown"), source=source))
