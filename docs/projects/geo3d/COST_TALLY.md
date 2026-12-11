# geo3d API費用の集計(2026-12-07、親の訂正指示)
**根拠の区別**: トークン数・検索回数=各artifactの記録(プロバイダの返却値、実測)/ 単価=**仮定**(Geminiは単価表なし→gemini 2.5 Pro級の$1.25入力/$10出力(思考込み)と仮定、Claudeは$3/$15+検索$0.01/回と仮定)/ 円=150円/ドル。**実請求は Gemini(Google AI Studio)とAnthropic Consoleで確認が必要(未確認)**。
使っていないもの: 画像生成API(なし、地形は自作描画)、音声はVOICEVOX(無料・ローカル)、Actions(公開リポジトリ=無料枠の見込み、請求未確認)。

| 区分 | 入力tok | 出力(+思考)tok | 検索 | 推定USD | 推定円 |
|---|---|---|---|---|---|
| Gemini 合計 | 135,379 | 216,762 | - | 2.34 | 351 |
| Claude 合計 | 750,191 | 41,604 | 85 | 3.72 | 559 |
| **総計(推定)** | | | | **6.06** | **909** |

月3,000円の上限に対する割合(推定): 30%。前回報告の『Claude評価一式 約300〜500円』『Gemini 数円〜数十円』との差は、本表が全ての記録を集計した値(前回は一部の概算)。

## 明細
| 項目 | ベンダー | 入力tok | 出力tok | 検索 |
|---|---|---|---|---|
| g1_47292557664/cost.json:script | Gemini | 743 | 9,515 | 0 |
| g1_47292557664/cost.json:review | Gemini | 5,601 | 4,543 | 0 |
| g1_47292875068/cost.json:review | Gemini | 3,838 | 3,325 | 0 |
| g1_47292875068/cost.json:revise | Gemini | 3,859 | 5,913 | 0 |
| g2_47310521443/r0/cost.json:script | Gemini | 815 | 9,312 | 0 |
| g2_47310521443/r0/cost.json:review | Gemini | 5,966 | 7,130 | 0 |
| g3_47450018546/r0/cost.json:script | Gemini | 825 | 6,020 | 0 |
| g3_47450018546/r0/cost.json:review | Gemini | 4,257 | 6,287 | 0 |
| g3_47450018546/r1/cost.json:review | Gemini | 3,347 | 3,404 | 0 |
| g3_47450018546/r1/cost.json:revise | Gemini | 3,450 | 5,523 | 0 |
| g4_47719372120/gen/cost.json:script | Gemini | 834 | 11,242 | 0 |
| g4_47719372120/gen/cost.json:review | Gemini | 4,014 | 3,275 | 0 |
| g1_twovendor_47455899562/loop_log.json:revise r0 | Gemini | 4,712 | 6,683 | 0 |
| g1_twovendor_47455899562/loop_log.json:revise r1 | Gemini | 3,938 | 6,966 | 0 |
| g1_twovendor_47455899562/loop_log.json:revise r2 | Gemini | 3,829 | 7,014 | 0 |
| g2_twovendor_47455899562/loop_log.json:revise r0 | Gemini | 3,958 | 7,915 | 0 |
| g2_twovendor_47455899562/loop_log.json:revise r1 | Gemini | 3,969 | 11,986 | 0 |
| g3_twovendor_47718686495/loop_log.json:revise r0 | Gemini | 3,942 | 11,587 | 0 |
| g3_twovendor_47718686495/loop_log.json:revise r1 | Gemini | 3,687 | 6,158 | 0 |
| g4_47719372120/loop/loop_log.json:revise r0 | Gemini | 4,101 | 6,769 | 0 |
| g4_47719372120/loop/loop_log.json:revise r1 | Gemini | 4,263 | 6,895 | 0 |
| g1_twovendor_47455899562/round0/reviews.json:gemini review | Gemini | 4,059 | 4,667 | 0 |
| g1_twovendor_47455899562/round0/reviews.json:claude review | Claude | 50,934 | 3,467 | 7 |
| g1_twovendor_47455899562/round1/reviews.json:gemini review | Gemini | 4,974 | 5,080 | 0 |
| g1_twovendor_47455899562/round1/reviews.json:claude review | Claude | 50,056 | 2,933 | 5 |
| g1_twovendor_47455899562/round2/reviews.json:gemini review | Gemini | 3,932 | 5,694 | 0 |
| g1_twovendor_47455899562/round2/reviews.json:claude review | Claude | 52,008 | 2,830 | 7 |
| g1_twovendor_47455899562/round3/reviews.json:gemini review | Gemini | 4,423 | 4,767 | 0 |
| g1_twovendor_47455899562/round3/reviews.json:claude review | Claude | 52,873 | 2,561 | 6 |
| g2_twovendor_47455899562/round0/reviews.json:gemini review | Gemini | 4,025 | 4,666 | 0 |
| g2_twovendor_47455899562/round0/reviews.json:claude review | Claude | 35,781 | 2,195 | 4 |
| g2_twovendor_47455899562/round1/reviews.json:gemini review | Gemini | 4,543 | 6,639 | 0 |
| g2_twovendor_47455899562/round1/reviews.json:claude review | Claude | 47,669 | 2,925 | 6 |
| g2_twovendor_47455899562/round2/reviews.json:gemini review | Gemini | 5,029 | 4,508 | 0 |
| g2_twovendor_47455899562/round2/reviews.json:claude review | Claude | 49,863 | 2,126 | 7 |
| g3_twovendor_47718686495/round0/reviews.json:gemini review | Gemini | 6,568 | 7,472 | 0 |
| g3_twovendor_47718686495/round0/reviews.json:claude review | Claude | 47,804 | 2,863 | 6 |
| g3_twovendor_47718686495/round1/reviews.json:gemini review | Gemini | 3,927 | 2,382 | 0 |
| g3_twovendor_47718686495/round1/reviews.json:claude review | Claude | 55,155 | 3,313 | 6 |
| g3_twovendor_47718686495/round2/reviews.json:gemini review | Gemini | 4,399 | 4,429 | 0 |
| g3_twovendor_47718686495/round2/reviews.json:claude review | Claude | 50,935 | 2,521 | 5 |
| g4_47719372120/loop/round0/reviews.json:gemini review | Gemini | 4,954 | 4,549 | 0 |
| g4_47719372120/loop/round0/reviews.json:claude review | Claude | 49,416 | 2,372 | 5 |
| g4_47719372120/loop/round1/reviews.json:gemini review | Gemini | 4,431 | 4,870 | 0 |
| g4_47719372120/loop/round1/reviews.json:claude review | Claude | 50,112 | 2,626 | 5 |
| g4_47719372120/loop/round2/reviews.json:gemini review | Gemini | 5,566 | 5,874 | 0 |
| g4_47719372120/loop/round2/reviews.json:claude review | Claude | 50,161 | 2,046 | 5 |
| g1/claims_check (gemini) | Gemini | 601 | 3,703 | 0 |
| g1/review_claude.json | Claude | 50,406 | 3,577 | 5 |
| g2/review_claude.json | Claude | 33,506 | 2,235 | 2 |
| g1/claims_claude.json | Claude | 23,512 | 1,014 | 4 |
