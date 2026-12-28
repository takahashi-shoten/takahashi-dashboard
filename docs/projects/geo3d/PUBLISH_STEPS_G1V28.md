# G1 v2.8 公開の最短手順(オーナー画面操作の最小化)2026-12-27
区別: **[実測]**=コード/記録で確認 / **[推定]** / **[未確認]**。★=オーナーのみ。公開(public化)はH4の承認後のみ。
## 逸脱の事前記録(公開前)
- **[実測]** G1 v2.8 のビットレート 2.57 Mbps は事前登録基準 V1(≥3.0 Mbps)に未達(`g1v28/quality.json`: V1 ok=false, pass_all_auto=false)。**事前登録からの逸脱**として記録。他の自動項目(長さ330.9秒・−15.9LUFS・音ズレ/フリーズなし・線連続性0不良)は合格。
- **[推定]** 原因=画面が滑らかになり圧縮が効いた(画質劣化ではない)。実画質は目視(オーナー/親)で確認済みの範囲。基準の扱い(緩和/据置)は親の判断。
## AIが実行できる経路 **[実測: コード確認、実行は未]**
- `studio/studio/youtube.py` に upload_video / set_thumbnail / set_privacy 実装済み(公開は承認記録がないと拒否)。非公開アップロード試験は過去に成功(yt-upload-test/long)。
- 新規 `.github/workflows/geo3d-yt-upload.yml`(手動実行のみ)+ `geo3d/yt_upload.py`: mode=check(接続確認)/upload(**非公開のみ**。成果物 g1v28_package から取得→題名・説明・サムネ・AI利用開示(containsSyntheticMedia)付きでアップロード)/publish(承認参照文字列が必須で public 化)。新チャンネル用トークン `GEO3D_YT_OAUTH_REFRESH_TOKEN` が無ければ停止(別チャンネルのトークンに自動で切り替えない)。
- **[未確認]** 新チャンネルのトークンでの実動作。Secrets は AI が設定できない(gh secrets 403)=★オーナー作業。
- measure(測定)用の2つ目のトークン対応は main の `yt-measure.yml` 変更(PRマージ=オーナー承認)が必要。公開後でも可(それまでは公開データの表示回数のみ)。
## 訂正(2026-12-28、親の事実連絡): 電話認証(H2)は**チャンネル作成の前提**で、反映に約24時間かかる(オーナーは開始済み)。旧記述「H2は必要なときのみ・約3分」は誤り。
## オーナー作業の分解(認証完了後=12-29以降に1回に1つ。新規チャンネル希望=個人用の既存チャンネルは使わない)
| 段 | ★作業 | 所要(推定) | AIが直前までにやること |
|---|---|---|---|
| H2 | 電話認証(**開始済み**、反映待ち約24時間) | 済/待ち | 反映の確認はオーナーの返事待ち |
| H1 | 認証完了後: YouTubeで新チャンネル作成(Brand Account。名前候補「地形でわかる日本」「3D地形ラボ」)+個人名義1行(親が送付済み) | 約5分 | 依頼文A |
| H3 | (Macがある場合)OAuth同意→更新トークンを `GEO3D_YT_OAUTH_REFRESH_TOKEN` に登録: 下の「Macコピペ版」 | 約5〜7分 | `tools/yt_oauth_local.py --refresh-secret-name` を追加済み(他チャンネルのトークンを上書きしない)。Macが無ければ手動アップ版(PUBLISH_MANUAL_IPHONE_G1V28.md) |
| 確認 | (AI) geo3d-yt-upload mode=check で token・チャンネル名を確認 | 0 | 実行 |
| アップ | (AI) mode=upload で**非公開**アップロード+サムネ(電話認証済みなので設定可 [推定])+説明 | 0 | 実行→videoIdと非公開を確認 |
| H4 | 最終承認: 非公開の動画URLを見て「公開してよい」と返信 | 約2分 | 確認用リンク+題名・説明・サムネ |
| 公開 | (AI) mode=publish(approval_ref=H4の返事の原文) | 0 | 実行→公開URL |
- 合計(推定): H1 約5分+H3 約5〜7分+H4 約2分 ≒ **約12〜14分**(H2の待ち除く)。手動版は M1〜M5+H4 約10〜14分。
- 待ち時間中のAI準備(完了/進行): 依頼文の更新、Macコピペ版、G2のv2.8適用、Shorts縦型・G4準備。
## Macコピペ版(トークン取得。画面名はYouTubeの現行画面で変わりうる **[未確認]**。うまくいかなければ画面を撮って送る)
前提: Googleクラウドの `client_secret*.json` が「ダウンロード」フォルダにあること(前回の残りが無い場合のみ、AIが取得手順を別途出す)、`gh auth login` 済み。
1. Macの「ターミナル」を開き、次を1行ずつ貼り付けてEnter(値は表示されない):
   `cd ~ && git clone --depth 1 --branch claude/geo3d-main https://github.com/takahashi-shoten/takahashi-dashboard.git tmp-geo3d && cd tmp-geo3d`
   `python3 tools/yt_oauth_local.py --login-hint <チャンネルを作ったGoogleアカウントのメール> --expect-title "<新チャンネル名>" --refresh-secret-name GEO3D_YT_OAUTH_REFRESH_TOKEN`
2. ブラウザが開く→ログイン→**新しく作ったチャンネルを選ぶ**→「許可」→表示されたアドレス全体をコピー→ターミナルに貼ってEnter。
3. 「GitHubに登録しました」と出れば完了(「Claudeに『登録できた』と伝えて」)。チャンネル名が違うと保存せず中止する(安全)。

## 公開直前チェック(AI、H4前に完了させる)
題名・説明(AI利用開示・出典・VOICEVOXクレジット `VOICEVOX:青山龍星`・縦方向強調と目盛の注記)=`g1v28/title.txt`/`description.txt`(更新済み)。サムネ=`g1v24/thumbs/thumb_b_trough.jpg`(推奨B、旧フレーム由来: 現行v2.8でも内容は一致 **[AI目視]**)。国土地理院データは未使用。
