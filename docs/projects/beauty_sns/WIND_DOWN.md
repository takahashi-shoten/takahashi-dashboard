# 停止判定(12-26)の材料と、停止した場合の後始末  — 2026-12-26
判定は親(経営本部)が行う。区分: 事実/推定。

## 判定条件(SELF_EVAL、親が確定した縮小方針)
| 条件 | 12-26時点の事実 |
|---|---|
| 12-26までに市場検証V1を出せたか | **出せていない**(承認は依頼していない。親が12-17に『賭けられない依頼はしない』と判断) |
| 実写素材が届いたか | **届いていない**(0本、25日間。`intake/` に素材なし) |
| 外部の需要の証拠 | ココナラの新規出品は20日で売れない(実測)。直接提案は未検証 |
| 売上 / 費用 / オーナー手間 | 0円 / 約985円[推定](最大約3,100円) / 0分 |
→ 停止条件(『12-26までにV1を出せなければ停止』)に**該当**する。

## 停止した場合に残す資産(再利用先つき。作り直さない)
| 資産 | 場所 | 再利用先 |
|---|---|---|
| 動画の仕上げ(縦型化・テロップ・CTA・カバー・投稿文) | `studio/studio/footage_short.py`(テスト合格) | geo3d・YouTube等の短尺動画 |
| 形式の機械QA(解像度・長さ・テロップ・黒/静止・切替同期) | `studio/studio/reel_check.py` | 動画全般のQA |
| 別AIによる欠陥注入評価(Gemini、検出率の測定の型) | `studio/studio/reel_eval.py`、`REEL_EVAL.md` | 他の成果物の評価の設計 |
| 所要時間の自動計測と実測ログ | `reel_check.run_job`、`experiments/baselines/beauty_finishing_log.csv` | 受注あたり人手の計測 |
| 見どころ選択・終了位置調整 | `reel_moments.py`、`reel_snap.py` | 長尺からの切り出し |
| 費用の再集計(Actionsのログから) | `cost_backfill.py`、`costledger.py`、`costs.csv`、`COSTS.md` | 他の子の費用照合(親の `costlog.py` と統一を提案済み) |
| 公開データの再測定(ココナラ、読み取りのみ) | `.github/workflows/beauty-market-probe.yml`、`commerce_research/beauty_probe_ids.txt` | 他カテゴリの需要の速度の測定(IDリストの差し替えで再利用可) |
| 知識(実測)と使用記録 | `RETURN_TO_PARENT.md`、`knowledge_uses_2026-12-05.jsonl`、`KNOWLEDGE_USED.md`、感情カード `B-01` | 知識DB(親が取り込み) |
| 承認パッケージ・見本リール・撮影依頼文 | `OUTREACH_PACKAGE.md`、`samples/`、`FIRST_FOOTAGE.md` | 再開する場合にそのまま使える(送信・撮影の承認待ち) |

## 停止の実施(親の判断後に実行する内容)
1. 親の定期連絡(日次→停止)を止める(親の操作)。この子は STATUS.json の `progress` を『停止(YYYY-MM-DD)』に更新し、以後の更新は不要。
2. 有料APIは凍結のまま(0円)。再開条件: 実写素材が届く、または外部への提案の承認が出る。
3. `beauty-market-probe.yml` は休眠(IDリストの変更でのみ起動)。残す。
4. 費用の最終: 約985円[推定](最大約3,100円)。実請求との照合は親が実施。
