# 実行トリガー(2026-12-07〜)
`.github/triggers/<ワークフロー名>` のファイルを作成・変更してpushすると、対応する yt-*.yml が1回動く。ワークフロー自体の編集では動かない(再生成による費用の事故を防ぐ)。実行前に `docs/projects/youtube_quiet/COST_CAPS.json` の上限と台帳 costs.csv を確認すること(PROTOCOL 9c)。
