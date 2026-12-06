# E4(桶狭間・2本目) 公開の承認パッケージ(2026-12-05 最終版。公開は未承認・未実行)
**以前のパッケージ(旧版の動画)は無効。これが最新。**
| 項目 | 内容 |
|---|---|
| 動画 | ブランチ `claude/youtube-e4-final` の `preview.mp4`(720p)、`final.srt`、`script.json`、`storyboard.json`、`thumbnail.png` |
| 題名案(AIの推奨は1番) | 1. 【桶狭間の戦い】奇襲説は本当か？敗れた今川軍から見た「運命の午後」
2. 奇襲説は本当か？『信長公記』で読み直す桶狭間の戦い
3. なぜ大軍は崩れたのか？敗者・今川軍の視点で迫る桶狭間の謎 |
| サムネ文言 | 『奇襲説は本当か？大軍崩壊』(文の折り返しで『か』と『?』が分かれている。公開前にAIが改行を直す) |
| 説明欄 | `script.json` の description(AI利用の明記、参考史料、限界の明記) |
| 開示 | 『改変・合成コンテンツ』有効。サムネ設定・アップロードはAIが実施(実測で可) |
| 制作 | 台本: Gemini(検索つき)→Claude(検索つき)+Gemini のQAに沿って修正(2周)→手修正。台割・音声・画像・編集: Gemini単独 |
| 費用 | 実測: Claude(修正・再確認の2周)約$2.1(E1 約$1.1、E4 約$1.0)。初回のClaude QA(2回)は未集計(トークン: 入力約49万・出力約1.6万+検索47回)。Gemini分は単価未登録で金額未確定(旧E1画像の推定$4.92が目安)。月5,000円(約$33)の枠の内数の見込み(推定) |
| 期待値 | 実測(生存者寄り): 登録者<1,000の再生数中央値 約1,400回。同型の足軽視点動画は256,083回・92,145回(登録者約1万)。目的は視聴データの取得。収益はほぼ0の見込み |
| 判定条件 | `experiments/plans/E4.json` / E1の `preregistered_decision_rules`(7日: 表示不足→CTR→冒頭30秒→平均視聴率) |

## 品質確認(正直な記載)

| 確認 | E1(本能寺) | E4(桶狭間) |
|---|---|---|
| Gemini 2系統(検索あり)・修正前 | pass・未確認0件 | pass・未確認0件 |
| Claude(検索あり)・修正前 | needs_human・**未確認14件**+修正提案多数(検索30回) | needs_human・**重大な誤り**(『朝』の枠組み、首巻の位置づけ、謡の語・順序、過剰断定)+未確認6件(検索17回) |
| Claude・1回目修正後 | 未確認3件 | 未確認3件 |
| Claude・2回目修正後 | 未確認4件(+細かな精度7件) | **未確認0件**(細かな精度3件) |
| 最終版 | 2回目の指摘のうち明確な3点を手修正(`script_v3.json`) | 2点を手修正(`script_v2.json`) |
→ **差(実測)**: Geminiは、Claudeが重大な誤りを見つけた台本を、すべて pass とした(感度不足)。Claudeは、毎回何か新しい指摘を出す性質があり、『pass』には到達しない。基準は『誤りがない・未確認が少なく列挙されている』とした。

**残る未確認(Claude QA 2回目後。独立した確認ができていない主張。動画は『とされる』で弱めてある)**
- なし(0件)

**残る指摘(細かな精度。致命的な誤りではない)**
- Section 7 says a Meiji-era grave marker was put up at Kōtoku-in (「明治時代には高徳院に墓碑も建てられた」), but the sources disagree on this. The Matsui Muneyoshi grave dated Meiji 9 (1876) belongs to the Toyoake battlefield site (桶狭間古戦場伝説地) itself, while Kōtoku-in only moved nex
- Section 7 visual_prompt asks for 'uninscribed' stone markers, but the seven markers (七石表) from 1771 that the narration describes are each carved with 「桶峡七石表之一」, and marker No. 1 reads 「今川総介義元戦死所」. Drop 'uninscribed' or describe the markers as weathered and ins
- Small accuracy point in Section 6: the line that Yanada Dewa-no-kami's service was ranked above Mōri Shinsuke's comes from Hoan's writings (甫庵信長記, also 武家事紀 and Hoan's 太閤記). Scholars also note that no contemporary record calls it 'first merit' (勲功第一). The narr

一次史料の原文との照合は未達(この環境で原文に届かない)。2社独立の基準は、Gemini側が感度不足のため、実質『Claude 1社+弱めた表現と限界の明記』。

## オーナーにお願いすること
公開の可否のみ(数分)。AIの意見: 重大な誤りはClaude QAで除去済みで、残りは出典の精度と未確認の弱め済み表現。承認が出れば、AIが非公開アップロード→サムネ設定→公開→測定登録まで行う。

E4はE1の後(数日後)に出す案。1要素ずつ変える原則のため、E4は『題材』のみ変えてCTR差を測る。
