# 親子の報告・指示・監視の規約(2026-12-01、オーナー指示。恒久)
目的: オーナーが子プロジェクトを巡回しなくても、**親(経営本部)が最新状況を取得・評価・指示・追跡**できる。実装: `studio/studio/portfolio.py`(テスト `studio/tests/test_portfolio.py`)、登録簿 `docs/projects/REGISTRY.json`。

## 1. 子の義務(共通形式)
各子は、自分のブランチの `docs/projects/<id>/STATUS.json` を、**1日1回以上と、作業の区切りごと**に更新して push する。必須キー:
`project`(ID)/ `updated_at`(ISO、タイムゾーン付き)/ `report_by`(セッションID)/ `progress`(現在の進捗。完了率は書かない)/ `achievements_since_last`(前回以降の具体的な成果)/ `market_results`(市場検証の実測。なければ空で『実測なし』)/ `finance`{`revenue_jpy`,`cost_jpy`,`profit_jpy`,`basis`(実測/推定/未確認)}/ `technical_issues` / `failures_and_fixes` / `in_progress` / `next_actions` / `approvals_needed`(オーナーの承認が必要な事項。**ここに書いたものだけが、親からオーナーへの報告の対象になる**)/ `acked_directives`(実行した親の指示のID)。ひな形: `portfolio.STATUS_TEMPLATE`。
- 実測・推定・未確認を区別。自己評価・作業量ではなく、**事業として何が前進したか**を書く。

## 2. 親の機能(実装済み・テスト済み)
| 機能 | 実装 | 状態 |
|---|---|---|
| 報告収集・統合 | `python -m studio.portfolio collect` → `docs/projects/PORTFOLIO.md` / `.json`。各子のブランチを `git fetch` し、STATUS.json を読む。**要求された時は、保存済みの古い報告を読み上げず、このコマンドで最新を取得してから答える** | 実動作確認済み(下の検証記録) |
| 新規子の自動追加 | `portfolio new ID 名前 ブランチ接頭辞` で、`docs/projects/ID/`(README・TASKS・STATUS.json・INBOX)を作り、REGISTRY.json に登録。さらに、**登録がなくても、`origin/claude/*` に `docs/projects/*/STATUS.json` を置いた子は、自動で発見され UNREGISTERED と表示される** | テスト済み。実動作確認済み(geo3dで) |
| 異常検知 | 報告が古い(STALE。既定36時間)/ 報告なし(MISSING)/ 必須項目欠落(INVALID)/ 未登録(UNREGISTERED)/ 指示の未確認(unacked)/ 費用が上限超過 / 報告が新しいのにコミットがない | テスト済み |
| 指示の伝達 | `portfolio send ID "文"` → `docs/projects/ID/INBOX_FROM_PARENT.md` に D-番号つきで追記。子は実行後 `acked_directives` に書く。**即時の連絡は、親のセッションから `send_message`(実動作確認済み)** | テスト済み |
| 子セッションの生死 | 親のセッションが `list_sessions`/`get_session` で確認(コマンドでは取れない) | 手動(親の手順) |
| 定期実行 | 親・子のセッションを、予定の時刻に起こす scheduled task(下の3) | 実装(下の検証記録で状態を明記) |

## 3. 定期実行(Claude Codeの scheduled task。GitHub Actionsは、mainに無いワークフローは動かない)
- 子: 1日1回、`STATUS.json` を更新して push するよう、子のセッションを起こす。
- 親: 1日1回、`collect` を実行 → 評価(`PORTFOLIO_REVIEW.md`)→ 異常があれば子に指示、オーナーの承認が要る事項は、オーナーへ報告。
- 止め方: scheduled task を無効にする(`update_trigger enabled=false`)。費用: セッションの利用量(月3万円への算入は、オーナー未決のまま)。

## 4. 親の経営判断(`PORTFOLIO_REVIEW.md`)
収集した事実を並べるだけでなく、親が評価する: 事業間の優先順位、費用対効果、予算配分(月3万円は全体)、技術共有(重複開発の防止)、改善・拡大・縮小・撤退。承認済みの権限・予算の範囲で改善指示を出し(`send`)、次の収集で、実行結果まで追跡する。承認が必要なものだけ、オーナーに報告。

## 5. 新規の子を立ち上げる手順(親)
1. `python -m studio.portfolio new ID "名前" claude/ID-`(登録とひな形)。2. README・START_PROMPT・TASKS を書く。3. `create_session`(START_PROMPT を送る)。4. REGISTRY.json に session_id を書く。5. 子のセッションに、日次の scheduled task を作る。6. 最初の STATUS.json が来るまで、collect が MISSING で警告する(=忘れても検知される)。

## 6. 設定済みの定期実行(2026-12-01 作成。トリガーIDは REGISTRY.json の `daily_trigger_id`)
毎日(日本時間)8:41 需要研究 / 8:44 美容SNS / 8:47 YouTube / 8:50 3D地理(各セッションを起こして STATUS.json 更新)→ 9:23 親(収集・評価・指示)。**状態: 作成済み・有効。初回の自動実行は 12-02 の朝。それまでは『定期実行が機能した』とは報告しない**(手動で起こした収集・指示伝達の検証は、下の検証記録)。止め方: `update_trigger enabled=false`。

## 7. 検証記録(2026-12-01、親が実施)
- 指示 D-001(STATUS.json の作成と報告)を、4つの子(需要研究・美容SNS・YouTube・3D地理)に `send_message` で送信 → **4つとも、約15分以内に、自分のブランチに STATUS.json を push し、`acked_directives` に D-001 を記載**。親の `collect` が、4つ全部を最新で取得・統合し、警告0(**実動作確認済み**: 報告収集・統合、指示の伝達と確認、新規の子の登録)。
- 検証中に見つかった不具合: 他の子のブランチに残った空のひな形を読み、3D地理が INVALID と誤判定 → ブランチの解決の順序を修正(登録簿の branch → 接頭辞 → 親以外)、再収集で OK。未来の時刻の報告を検知する規則を追加(テスト4件通過)。
- **未検証**: 日次の定期実行(scheduled task)。初回の自動実行は 2026-12-02 の朝(日本時間 8:41〜9:23)。子セッションの生死の確認は手動。親のGitHub Actions 定期収集は、mainに入るまで不可。
- **12-02 追記**: 日次の定期実行の初回の自動稼働を確認(5つの子のSTATUS.jsonが 8:45〜8:54 JST に、親の定期処理が 9:23 JST に起動。**実動作確認済み(初回)**)。継続の確認は、以後の日次の記録で。

## 8. オーナーへの通知(2026-12-02、オーナー指示)
- 承認・依頼・重大な障害は、**親が PushNotification(Claudeアプリ経由のiPhone通知)で通知**する。200字以内・1行・先頭に、何をすればよいか。**通知するのは、避けられない依頼と重大な障害だけ**(進捗・完了報告では送らない)。窓口は親に一本化(子は通知しない。`approvals_needed` に書く)。
- 状態: 12-02に、テスト通知を1件送信(「送信要求は受理」まで確認。**端末に届いたかは、オーナーの確認待ち**)。通知の設定(iPhone側)は、オーナーが済み。親の日次の定期処理(trig_015QjLV2VTZ3qvcxWm2PhAs3)の手順に、通知を追加した。

## 9b. 題名・サムネの判断(YouTube子。2026-12-05、オーナー指示。恒久)
- 題名もサムネも、大規模データ(研究DB ytr の日本語・歴史/戦国系 長尺1,551本。hit=登録者帯ごとの再生数上位25%、base=下位25%)で判断する。57本の標本は使わない。
- 手順: ①`knowledge.for_task` を引き使用を記録 ②`studio/studio/thumb_bulk.py` の画素測定(無料)+上位/下位のみ Gemini ③統計(リフト・信頼区間・多変量) ④自作案も同じ測定にかける ⑤規則は知識DB(`ytr_thumb_bulk`、status=supported_multi_case、市場未検証)へ登録し、公開後の実測で worked/failed を記録。
- 導いた規則・限界・費用: `docs/projects/youtube_quiet/THUMBNAIL_E1_v4.md`。要点: 2段構成(小さい文脈行+大きい全幅の主見出し)、暗い背景・高彩度・赤黄、文字は中央寄せ、顔は右寄りで文字と重ねない。ただし形だけでは hit/base をほとんど説明できない(疑似R2 0.08)。
- 公開サムネを含むコンタクトシートはリポジトリ本体に入れず side ブランチ(`claude/youtube-thumb-bulk`)のみ。
- 提出前の自動チェック(2026-12-05、オーナー指示): サムネは `python -m studio.thumb_check 画像` で、文字+縁取り占有・枠面積・インク・最大行の高さと横幅・行数が hit 全体の分布(`experiments/thumbs/hit_distribution.json`)の p25 以上であることを確認してから提出する(p25 未満=不合格、p25〜p50=注意)。分布は `studio/studio/thumb_bulk.py` の再実行で更新する。

## 9c. 費用の記録と照合(親・オーナー指示 2026-12-07。恒久。費用の過小申告の再発防止)
- 事実: 12-07、Gemini残高の差(約12,021円)と各子の申告(合計150円)が約80倍ずれた。原因=画像生成費の未計上、推定値の未検証、実請求との照合なし。
- 規則: ①APIを呼ぶスクリプトは、呼び出しごとに『日時・モデル・入出力トークン/画像枚数・推定円』を1つの台帳(各子 costs.csv)に追記する。②STATUSの費用=この台帳の合計(画像・音声・QA含む)。台帳にない費用は『未特定』として別欄に出す。③1回の生成が200円を超える見込みのとき、実行前に見積もり(枚数×単価)を台帳に書く。1日の合計が子の上限の1/5を超える見込みなら、親に確認する。④親が毎週、Gemini残高(オーナーが1つの数字を教える。10秒)と子の台帳合計を照合し、差を報告する。⑤差が10%を超えたら、原因が分かるまで新規生成を止める。

## 9. 成果物の提出前ゲート: 既存の知識・研究の反映(オーナー指示 2026-12-05。恒久)
オーナー指摘: サムネ等で、既存の研究成果を反映せずに成果物を出した(E1の旧サムネ)。**言われなくても反映するのが当たり前**。
- 成果物(動画・サムネ・題名・文面・商品・販売ページ・提案文など)を**作る前**に、`knowledge.for_task`(使用が記録される)と、`docs/research/`・既存の調査出力(visual-style / title-anatomy 等)から、その種類の成果物に関する既存の知識を引く。「関連する既存知識なし」も有効な結果だが、その旨と検索語を記録する。
- 成果物の資料(承認パッケージ等)に、**『使った既存知識・適用/不適用の理由(keep/modify/reject)・反例』**の節を必ず付ける。無い資料は、親が差し戻す。
- 同じ調査・検証を繰り返さない(継承の恒久ルール)。新しい調査は、既存知識で足りない点に限る。
- 親(経営本部)は、各成果物の受け取り時に、この節の有無を確認する。
