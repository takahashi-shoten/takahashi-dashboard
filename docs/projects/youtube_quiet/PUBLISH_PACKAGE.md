# E1(本能寺) 公開の承認パッケージ(2026-12-07 更新=冒頭差し替え版 v4。公開は未承認・未実行)
**以前のパッケージ(旧版の動画)は無効。これが最新。**
| 項目 | 内容 |
|---|---|
| 動画 | ブランチ `claude/youtube-e1-v4` の `preview.mp4`(720p、約22.5分=ナレーション1,350秒、画像104枚。冒頭を差し替えた最新版)、`final.srt`、`script.json`、`storyboard.json`、`thumbnail.png` |
| 題名案(AIの推奨は1番) | 1. 夜明けの本能寺、最期の朝。信長のそばにいた若者は、何を見たのか
2. 「明智が者と見え申し候」本能寺の朝、4つの史料が語る寺の中
3. 黒幕ではなく「現場」を追う。本能寺の変、記録はどこまで語っているのか
4. 敦盛も障子も同時代の記録にない?本能寺の最期を史料で確かめる |
| サムネ | **案C(オーナー指示で確定扱い)** `experiments/E1_thumbs8/thumb_c.png`: 『信長の最期⁉/どこまでが真実なのか⁉/語られなかった史実とは⁉』(A・Bは `thumb_a.png`・`thumb_b.png`)。オーナーが別案を選んだ場合のみ差し替え。旧『本能寺 夜明けの一言』は無効 |
| 冒頭の差し替え(12-07、親・オーナー指示) | 冒頭を『信長の最期として語られてきた場面には、同時代の記録に見当たらないとされるものが含まれています。炎の中で舞う敦盛。静かに閉められる障子。そして、信長自身についての記録そのものが途切れる、納戸の戸の向こう。…四つの史料を並べて、語られてきたことと、史料が語らないことを、確かめられる範囲で分けていきます』に変更(台本内の事実のみ。『とされる』維持)。『明智が者と見え申し候』のやりとりは直後に移動。目的=サムネCの期待と冒頭を合わせ、早期離脱を減らす(仮説・未検証) |
| 説明欄 | `script.json` の description(AI利用の明記、参考史料、限界の明記) |
| 開示 | 『改変・合成コンテンツ』有効。サムネ設定・アップロードはAIが実施(実測で可) |
| 制作 | 台本: Claude(検索つき)+Gemini のQAに沿って修正(2周)→手修正。台割・音声・画像・編集: Gemini単独 |
| 費用 | 実測: Claude(修正・再確認の2周)約$2.1(E1 約$1.1、E4 約$1.0)。初回のClaude QA(2回)は未集計(トークン: 入力約49万・出力約1.6万+検索47回)。Gemini分は単価未登録で金額未確定(旧E1画像の推定$4.92が目安)。月5,000円(約$33)の枠の内数の見込み(推定) |
| 期待値 | 実測(生存者寄り): 登録者<1,000の再生数中央値 約1,400回。同型の足軽視点動画は256,083回・92,145回(登録者約1万)。目的は視聴データの取得。収益はほぼ0の見込み |
| 判定条件 | `experiments/plans/E1.json` / E1の `preregistered_decision_rules`(7日: 表示不足→CTR→冒頭30秒→平均視聴率) |

## 品質確認(正直な記載)

| 確認 | E1(本能寺) | E4(桶狭間) |
|---|---|---|
| Gemini 2系統(検索あり)・修正前 | pass・未確認0件 | pass・未確認0件 |
| Claude(検索あり)・修正前 | needs_human・**未確認14件**+修正提案多数(検索30回) | needs_human・**重大な誤り**(『朝』の枠組み、首巻の位置づけ、謡の語・順序、過剰断定)+未確認6件(検索17回) |
| Claude・1回目修正後 | 未確認3件 | 未確認3件 |
| Claude・2回目修正後 | 未確認4件(+細かな精度7件) | **未確認0件**(細かな精度3件) |
| **v4(冒頭差し替え後、12-07)** | **Claude QAは実行できず**(API 400『残高不足』。再購入・設定変更が必要)。Gemini 2モデルのみ: pass・未確認0件(Geminiは感度不足と実測済み=この結果は独立確認にならない) | 変更なし |
| 最終版 | 2回目の指摘のうち明確な3点を手修正(`script_v3.json`) | 2点を手修正(`script_v2.json`) |
→ **v4の冒頭(約670字、元517字)は、本文の既存の主張(敦盛は信長公記の主な写本で桶狭間前・障子は『確かめた範囲では』3史料に見当たらない・信長自身の記録は納戸で途切れる・四つの史料)の言い換えのみで、新しい事実は足していない**(人手の照合。AI QAは未実施)。
→ **差(実測)**: Geminiは、Claudeが重大な誤りを見つけた台本を、すべて pass とした(感度不足)。Claudeは、毎回何か新しい指摘を出す性質があり、『pass』には到達しない。基準は『誤りがない・未確認が少なく列挙されている』とした。

**残る未確認(Claude QA 2回目後。独立した確認ができていない主張。動画は『とされる』で弱めてある)**
- Shinchō Kōki says the guards stationed at the front hall (表御堂の番衆) joined the defenders in the main hall. The text found confirms the stable fighters and the 中間 servants' names, but not this sentence.
- Shinchō Kōki has a passage saying the attack was over by 辰の刻. Only secondary sources (Wikipedia and blogs) say this; it was not found in a primary text.
- The 1582 annual-report supplement reports both that Nobunaga cut his belly and that he died in the fire. The 'not a hair left, all turned to ash' passage and the November 5, 1582 date are confirmed, but the claim that the letter reports bot
- Frois was in Kuchinotsu at the time of the incident. The letter is confirmed as sent from Kuchinotsu (Keio column), but no direct source was found for where Frois himself was on June 2.

**残る指摘(細かな精度。致命的な誤りではない)**
- Section 4 says 森可成 died 'when Nobunaga was still far from 天下' (信長がまだ天下に遠かったころ). He died at the Battle of Uzayama in Ōmi in 1570 (元亀元年). That was after Nobunaga had marched into Kyoto in 1568, so the phrase is misleading. Suggest replacing it with '元亀元年(1570年)、
- Section 2 states as fact that '是非もなし' is a rewording of the 信長公記 phrase '是非に及ばず'. That is reasonable but it is an interpretation. Suggest softening it to '〜を言い換えたものと考えられます'.
- All other checked claims in sections 1-4 were confirmed. The Shinchō kōki Wikisource text has the passages 当座之喧嘩を下〳〵之者共仕出し候, 明智か者と見え申候, and 不及是非. It also has 金山よなだ島 森乱 for the 1582 land grant. Sources confirm the 永禄8年 birth, the names 長定 and 成利, father 森可成, th
- Section 5 says the theory that the women who were sent away later told Gyūichi what happened is the narrator's own guess. That labeling is honest, but the idea is already common in secondary writing on Shinchō Kōki. Saying 'some have suggested this' would be m
- Section 6 gives 辰の刻 as the time the attack had ended. The only sources found were secondary, such as Japanese Wikipedia, which says 'before 辰の刻 (about 8 a.m.)'. The exact wording could not be found in a primary text of Shinchō Kōki. Either check it against the
- Section 8: the arrow in the back while Nobunaga was washing, the bullet in the arm and the closed door are confirmed only as they appear in Frois's later Historia de Japam (日本史). The script attributes them generally to 'フロイスの記述' right after naming the November
- Section 8 sets 'shot in the arm' (Frois) against 'spear wound to the elbow' (Shinchō Kōki). This is accurate, but some translations of Historia have Nobunaga fighting with a naginata (長刀) after pulling out the arrow. The current phrase '戦った' is fine. Just don'

一次史料の原文との照合は未達(この環境で原文に届かない)。2社独立の基準は、Gemini側が感度不足のため、実質『Claude 1社+弱めた表現と限界の明記』。

## オーナーにお願いすること
公開の可否のみ(数分)。AIの意見: 重大な誤りはClaude QAで除去済みで、残りは出典の精度と未確認の弱め済み表現。承認が出れば、AIが非公開アップロード→サムネ設定→公開→測定登録まで行う。


## 費用の警告(2026-12-07、実測の記録からの集計。金額は推定)
- 画像生成の記録(各 `report.json` の usd。単価はコード内の画像単価=推定)の合計: 約$41(E1/E4 の制作8回: 5.24+5.30+4.78+5.36+4.85+5.32+4.76+5.50)。E1 初回(v2)の画像分は記録なし(約$5と仮定すると合計約$46)。Claude QA 約$2.1、サムネ分析のGemini(377回)と画像生成(サムネ背景)は少額。
- 150円/ドルで約6,200〜7,400円(推定)。**YouTubeの月5,000円上限(オーナー承認)を超えている可能性がある**。実際の請求額は未確認(Gemini側の請求画面で確認が必要)。
- 今回の再生成(v4)1回で約$5.5(約830円・推定)かかった(親の『数十円』の見込みは誤り: 現在のパイプラインは全編の画像・音声を作り直すため)。以後、承認なしの再制作はしない。
