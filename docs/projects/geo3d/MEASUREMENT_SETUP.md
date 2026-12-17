# 測定接続の手順書(geo3dの新チャンネル、チャンネル作成後すぐ動く形)2026-12-17
区別: **[実測]**=既存の記録・コードで確認 / **[推定]** / **[未確認]**。人のみの作業は★、それ以外はAI。
## 現状(事実)
- **[実測]** 既存の測定基盤は「静かなる逆転劇」のチャンネル用: `.github/workflows/yt-measure.yml`(main、6時間ごと)+ `studio/studio/measure.py`、Secrets `YT_OAUTH_CLIENT_ID / CLIENT_SECRET / REFRESH_TOKEN`、`measure check` で token ok / analytics ok(Actions run 45725655099、11-26)。同意画面は「本番」。
- **[実測]** `measure.py` は 24h/72h/7日/28日の4時点で、再生・視聴時間・平均視聴率・登録者増・インプレッション/CTR(新旧の指標名を順に試す)・流入元・国を取り、`studio-data` ブランチの台帳(experiments.sqlite.gz)に追記する。
- 更新トークンは**チャンネル(アカウント)単位**。新チャンネルを測るには、そのチャンネルを選んだ同意で**新しい更新トークン**が要る **[推定。Brand Accountの場合、同意画面でチャンネルを選ぶ。確認は同意時]**。公開データ(APIキー)だけでは、CTR・維持率は取れない **[公式の仕様に基づく推定]**。
## 手順(チャンネル作成後)
| # | 手順 | 誰 | 所要(推定) | 備考 |
|---|---|---|---|---|
| 1 | ★ チャンネル作成(H1)。**Brand Account(ブランドアカウント)で作成**し、既存の静かなる逆転劇と別チャンネルにする | オーナー | 約5分 | 作成画面の原文は未取得 **[未確認]**。画面を撮って送ってもらえればAIが次の1手を指示 |
| 2 | ★ OAuth同意(H3): 既存クライアントで、**新チャンネルを選んで**許可し、更新トークンを得る(`tools/yt_oauth_local.py` を使う。前回はMacのローカルセッションで実施=クラウドからはMacに接続できない **[実測: youtube_quiet/TASKS.md]**) | オーナー(ブラウザの同意)+ローカルセッション | 約3〜5分 | 認証コード・長い文字列はチャット/スクリーンショットに貼らない |
| 3 | ★ 更新トークンをGitHub Secretsへ登録: 名前 `GEO3D_YT_OAUTH_REFRESH_TOKEN`(クライアントIDとシークレットは既存を共用) | オーナー | 約2分 | 値は表示・記録しない。AIはSecretsを設定できない **[実測: gh api secrets はこの環境で403]** |
| 4 | AI: 接続確認(`measure check`)で token ok / analytics ok / チャンネル名が新チャンネルであることを確認 | AI | 0 | 失敗時のみ人に連絡 |
| 5 | AI: 公開後に `measure publish <実験ID> <videoId> <公開日時>` を実行し、G1/G2/G4の実験計画(`experiments/plans/G1.json` 等)を登録 | AI | 0 | 計画は下記テンプレに沿って作成済み(登録は公開後) |
## mainに必要な1回の変更(PRマージ=オーナー承認事項。親の次回PRに同梱する案)
`yt-measure.yml` は main で動く(スケジュール実行は main のみ)。新チャンネル用に、**2つ目のトークンを使うジョブ(または `channel` 入力)を追加**する必要がある:
```yaml
env:
  YT_OAUTH_REFRESH_TOKEN: ${{ github.event.inputs.channel == 'geo3d' && secrets.GEO3D_YT_OAUTH_REFRESH_TOKEN || secrets.YT_OAUTH_REFRESH_TOKEN }}
# 定期実行は matrix(quiet / geo3d)にして、Secretsが無いチャンネルは「no-op」で終了(既存の挙動と同じ)
```
台帳は同じ `studio-data` を使い、実験IDで区別する(静かなる逆転劇=E*、geo3d=G*)。この変更が済むまでは、公開後の測定は**公開データの表示回数のみ**(AIが手動取得)になる。
## 測る値と判定
`POST_PUBLISH_ANALYSIS_TEMPLATE.md` を参照(CTR・維持率・流入元・題材比較、事前登録の判定)。
## オーナーの手間(事前宣言、PROTOCOL 9e)
H1 約5分 + H2(電話確認、必要な場合のみ)約3分 + H3 約3〜5分 + Secrets登録 約2分 = **約13〜15分(1回限り)**。以降は0分/週(目標)。「公開OK」が出るまで依頼しない。
