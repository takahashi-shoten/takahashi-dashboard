# 親(経営本部)からの指示(新しいものを下に追記。子は、実行したら STATUS.json の acked_directives に ID を書く)

## D-001 (2026-12-01T15:48+09:00)
経営本部の新しい規約です。`docs/projects/PROTOCOL.md` を読み、自分のブランチの `docs/projects/youtube_quiet/STATUS.json` を共通形式で作成して push してください(必須キーはPROTOCOL.md 1章。ひな形は studio/studio/portfolio.py の STATUS_TEMPLATE)。以後、毎日1回以上と作業の区切りごとに更新。実行したら `acked_directives` に、この指示のIDを書く。承認が必要な事項は `approvals_needed` にだけ書けば、親がオーナーへ報告します(オーナーは巡回しません)。

## D-002 (2026-12-02T10:49+09:00)
オーナー承認(12-02、DECISIONS): ①題材方針: 柱=歴史の逆転の瞬間、E1を先に(E3・E2は保留) ②PRのmainへのマージ: 実施済み(PR #20)。測定の定期実行(yt-measure.yml)が、mainで有効になった。動作を確認し、失敗があれば直す(OAuthのSecretsは設定済みの想定。確認)。公開は、動画・題名・説明・サムネの承認パッケージを提示して別途承認。
