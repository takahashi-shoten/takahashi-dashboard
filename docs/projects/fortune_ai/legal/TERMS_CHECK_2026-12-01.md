# 規約・法令確認の記録(出典URL・確認日・該当箇所。不明は「未確認」)。確認日=2026-12-01(Actions run 46605336582。原文抜粋は `docs/projects/fortune_ai/data/probe_46605336582/`)
| 対象 | 出典URL | 確認した事実 | 判定 |
|---|---|---|---|
| ココナラ | `docs/research/ethics_rules_E01_C17_2026-12-01.md`(親が公式原文を確認済み) | 霊視の伝授・呪い・不倫成就/縁切り・病気や妊娠の変化を期待させる出品は禁止、月額払い・外部誘導・無料役務は禁止、AI明示は必須(誤認禁止) | 適合する形のみ可。投稿はオーナー |
| **Stripe(日本語)** | https://stripe.com/ja-jp/legal/restricted-businesses | 表(禁止=P、制限付き=R)に『**サイキックサービス / 占い師 P**』の記載。全文保存(`data/probe_46605743239/stripe_prohibited_{jp,en}_fulltext.txt`)で確認: 『Japan』の節の禁止リストに『Psychic services and fortune tellers』(直前が日本向けのドロップシッピング関連、直後が特商法『Commercial Disclosure』ページ要件)。同語はメキシコ・タイの表にも出現 | **日本でStripeは占い師として禁止(確認済み・2026-12-01)。自前サイト決済にStripeは使えない前提。別の決済会社は未確認** |
| YouTube | https://support.google.com/youtube/answer/2801973?hl=ja | AIで生成・大幅改変したコンテンツは開示が必要。自動化・AIによる類似コンテンツの大量生成は禁止 | 量産せず、開示する |
| TikTok | https://www.tiktok.com/community-guidelines/ja-jp | AIでリアルな人物・場面を描写する場合は明確なラベルが必要(2026-09-24発効版) | 人物を模した映像にはラベル |
| Instagram | https://help.instagram.com/477434105621119 | コミュニティ基準はAI生成コンテンツを含む全コンテンツに適用。占いの個別規定は抜粋に出ず**未確認** | 追加確認 |
| X / Etsy | x.com, etsy.com/legal/* | Actionsからも403で**取得不可**(未確認) | 未確認。別経路で |
| PayPay加盟店 | https://paypay.ne.jp/guidelines/merchant/ | 404。**未確認** | 正しいURLを探す |
| 景表法・特商法・個人情報保護法 | caa.go.jp、no-trouble.caa.go.jp、ppc.go.jp | トップページのみ取得。**条項単位の確認は未了** | 条項の確認が必要 |
**結論(事実)**: 『占い師』は決済会社で禁止されうる業種。販売はまずココナラ内に限り、自前サイト・独自決済は、**決済契約の可否を確認するまで検討しない**。

## 追記 2026-12-02(決済・販売経路。原文 `data/pay_46887573870/`。詳細は `HUMAN_STEPS.md`)
- Paddle: 『Digital services associated with pseudo-science, including clairvoyance, horoscopes, fortune-telling』は販売不可(paddle.com/help/start/intro-to-paddle/what-am-i-not-allowed-to-sell-on-paddle)→不可
- Gumroad(gumroad.com/prohibited『A note on fortune tellers』): 結果を断言する予言・助言として売る鑑定・施術者への継続相談は禁止。占星術・タロット・数秘・出生図の素材、ガイド、チャート生成ツール、作成済みレポート、『内省/娯楽として売り、起こることを具体的に約束しない単発の個別鑑定』は許可→条件付きで可
- PayPal/Square/Lemon Squeezy/Ko-fi/BASE/PAY.JP/Univapay/fincode: 取得本文に占い関連の語なし=許可の根拠にならない→未確認。note/BOOTH/STORES/KOMOJU: 取得不可→未確認
