"""API unit prices (USD per 1M tokens) with the source URL, date and confidence (PROTOCOL 9c). 'official_search' = read from the search result of the official
pricing page on 2026-12-07 (the page itself could not be fetched here; re-check on https://ai.google.dev/gemini-api/docs/pricing). 'assumed_upper' = NOT an official price; an
upper-bound assumption used only for pre-run estimates and the 'jpy_high' column. Image output tokens are priced as output."""
PAGE = "https://ai.google.dev/gemini-api/docs/pricing"
AS_OF = "2026-12-07"
# model -> (input $/M, output $/M, confidence, note)
PRICES = {
    "gemini-3.1-flash-image": (0.25, 60.0, "official_search", "image output $60/M tokens (footnote). A forum post reports AI Studio showing $0.50 input / $3.00 text out; 1K image=1,120 tokens=$0.067. Input price not confirmed."),
    "gemini-3.1-flash-lite-image": (0.25, 30.0, "official_search", "image output $30/M tokens; 1K image=1,120 tokens=$0.0336. Input price assumed same as flash image (not confirmed)."),
    "gemini-3.1-flash-tts": (1.00, 20.0, "official_search", "Gemini 3.1 Flash TTS Preview, Standard: text input $1.00, audio output $20.00 per 1M tokens (25 audio tokens/s)."),
    "gemini-3.8-flash-tts": (1.00, 20.0, "assumed_upper", "the exact price of gemini-3.8-flash-tts was not found; 3.1 Flash TTS Standard price used as an upper bound (3.8 Flash-Lite TTS $0.50/$6.00 and 3.8 Flash TTS Flex $0.25/$4.50 through 2026-12-31 were listed)."),
    "gemini-pro-latest": (1.25, 10.0, "assumed_upper", "price of the pro-latest alias not found on the official page via search; assumed upper bound, NOT official."),
    "gemini-3.8-flash": (0.30, 2.5, "assumed_upper", "price not found; assumed upper bound, NOT official."),
}
PRICES.update({
    "claude-opus-5-5": (4.00, 20.00, "repo_cached", "Anthropic list price cached in studio/ledger.py (2026-11); web-search tool fees not included."),
    "claude-sonnet-5-5": (2.00, 10.00, "repo_cached", "same"),
    "claude-haiku-5-5": (0.10, 0.50, "repo_cached", "same"),
})
DEFAULT_ASSUMED = (1.25, 10.0, "assumed_upper", "unknown model: assumed upper bound")
IMAGE_TOKENS_PER_IMAGE = 1558          # measured: E1 v4 report.json, 162,023 output tokens / 104 images
JPY_PER_USD = 150


def price(model):
    return PRICES.get(model, DEFAULT_ASSUMED)


def jpy(model, input_tokens, output_tokens):
    pin, pout, conf, _ = price(model)
    return round((input_tokens * pin + output_tokens * pout) / 1e6 * JPY_PER_USD, 2), conf
