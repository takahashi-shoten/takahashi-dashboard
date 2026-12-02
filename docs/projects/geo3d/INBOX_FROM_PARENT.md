# 親(経営本部)からの指示(新しいものを下に追記。子は、実行したら STATUS.json の acked_directives に ID を書く)

## D-001 (2026-12-01T15:48+09:00)
経営本部の新しい規約です。`docs/projects/PROTOCOL.md` を読み、自分のブランチの `docs/projects/geo3d/STATUS.json` を共通形式で作成して push してください(必須キーはPROTOCOL.md 1章。ひな形は studio/studio/portfolio.py の STATUS_TEMPLATE)。以後、毎日1回以上と作業の区切りごとに更新。実行したら `acked_directives` に、この指示のIDを書く。承認が必要な事項は `approvals_needed` にだけ書けば、親がオーナーへ報告します(オーナーは巡回しません)。

## D-002 (2026-12-02T10:49+09:00)
オーナー承認(12-02、DECISIONS・BUDGET_LEDGER): 月間予算 3,000円(技術試作期。月3万円の内数)。支出は BUDGET_LEDGER に記録、上限に近づいたら報告。PRはmainへマージ済み(PR #20)。公開・チャンネル作成は、承認パッケージ後に別途承認。
