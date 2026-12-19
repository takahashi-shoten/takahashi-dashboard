# YouTube市場調査レポート
生成: 2026-12-19T17:13:07Z (UTC) / 対象: 公開90日以内・50,000再生以上・音楽除外

## 重要な変化

- 仮説ステータスの変化なし

## 累計カウント

| 指標 | 値 |
|---|---|
| 調査テーマ数 | 357 |
| 稼働中テーマ | 357 |
| 停止テーマ(低収穫) | 0 |
| 検索実行回数 | 1,229 |
| 検索結果(延べ) | 57,240 |
| 重複排除件数(延べ) | 30,255 |
| 動画(ユニーク) | 692,248 |
| 再生数スナップショット | 1,459,236 |
| 条件該当動画 | 261,409 |
| チャンネル(ユニーク) | 11,930 |
| 監査済み(確認済み)チャンネル | 7,621 |
| 未監査(未確認)ヒットチャンネル | 737 |
| APIクォータ消費累計 | 224,881 |
| 記録エラー累計 | 102 |

### 今回の実行

```
{
 "searches": 0,
 "search_results": 0,
 "new_videos": 0,
 "duplicate_videos": 0,
 "new_channels": 0,
 "channels_audited": 193,
 "audit_videos": 14679,
 "refreshed": 2500,
 "music_excluded": 0,
 "date_samples": 0,
 "date_sample_videos": 0,
 "errors": 1,
 "stopped_by": null,
 "units_this_run": 1001,
 "quota_remaining_today": 5,
 "expanded_topics": 0
}
```

## データ項目の確認状況

| 項目 | 状態 | 根拠 |
|---|---|---|
| タイトル/ID/チャンネル/公開日時/尺/再生数/取得日時 | 確認済み | YouTube Data API v3 videos.list (取得時点値) |
| 登録者数 | 確認済み(取得時点の現在値のみ) | channels.list。公開時点の登録者数は取得不能 → 未確認 |
| 投稿頻度・直近90日投稿・中央値・5万以上割合 | 監査済みチャンネルのみ確認済み | uploads再生リスト全件 (上限200本、超過時は範囲を記録) |
| Shorts判定 | 推定 | APIにShortsフラグ無し。≤60秒=Shorts濃厚、61-180秒=判定保留 |
| AI制作の可能性 | 推定(シグナルのみ) | status.containsSyntheticMedia(本人申告、返らない場合多い)+タイトル/説明/タグのキーワード |
| 収益化状況 | 未確認 | 公式APIに第三者チャンネルの収益化情報は無い |
| 市場全体の成功確率 | 算出しない | 検索は上位結果の抽出サンプルであり母集団ではない |


## ジャンル別の調査の進み具合(判定には監査済みチャンネル8以上が必要)

| ジャンル | テーマ数 | 実行済み検索 | 監査済みチャンネル | 判定可能まで |
|---|---|---|---|---|
| side_income | 1 | 2 | 2 | あと6チャンネル |
| aga_hair | 1 | 2 | 4 | あと4チャンネル |
| midlife_men | 3 | 4 | 9 | 判定可能 |
| grooming_men | 3 | 5 | 11 | 判定可能 |
| relaxing_visual | 1 | 3 | 15 | 判定可能 |
| sports_story | 1 | 2 | 16 | 判定可能 |
| philosophy | 1 | 3 | 19 | 判定可能 |
| economics | 3 | 5 | 24 | 判定可能 |
| sleep_health | 2 | 4 | 28 | 判定可能 |
| de_misc | 1 | 4 | 29 | 判定可能 |
| asmr_process | 1 | 4 | 39 | 判定可能 |
| cars_machines | 1 | 4 | 44 | 判定可能 |
| personal_finance | 2 | 5 | 47 | 判定可能 |
| korea_misc | 1 | 4 | 57 | 判定可能 |
| relationships_dating | 6 | 14 | 60 | 判定可能 |
| infrastructure | 3 | 9 | 70 | 判定可能 |
| math_logic | 2 | 7 | 72 | 判定可能 |
| health_body | 2 | 6 | 75 | 判定可能 |
| psychology | 2 | 7 | 76 | 判定可能 |
| space | 2 | 7 | 80 | 判定可能 |
| comparison_data | 3 | 8 | 81 | 判定可能 |
| fr_misc | 2 | 7 | 81 | 判定可能 |
| sex_trivia_edu | 12 | 21 | 87 | 判定可能 |
| tech_explain | 3 | 7 | 102 | 判定可能 |
| kids_edu | 5 | 13 | 105 | 判定可能 |
| travel_culture | 8 | 18 | 114 | 判定可能 |
| ai_news_tools | 2 | 8 | 128 | 判定可能 |
| true_crime | 10 | 26 | 138 | 判定可能 |
| language_learning | 5 | 15 | 139 | 判定可能 |
| mens_sexual_health | 8 | 18 | 140 | 判定可能 |
| biology_nature | 5 | 16 | 158 | 判定可能 |
| science | 5 | 17 | 169 | 判定可能 |
| diy_craft | 4 | 14 | 178 | 判定可能 |
| religion_myth | 22 | 40 | 183 | 判定可能 |
| scifi_story | 5 | 15 | 186 | 判定可能 |
| maps_geo | 9 | 26 | 254 | 判定可能 |
| horror_mystery | 8 | 24 | 261 | 判定可能 |
| aviation_military | 8 | 23 | 262 | 判定可能 |
| asset_building | 24 | 49 | 268 | 判定可能 |
| gaming_lore | 10 | 30 | 292 | 判定可能 |
| cozy_life | 9 | 28 | 299 | 判定可能 |
| ai_film | 10 | 29 | 326 | 判定可能 |
| trivia | 20 | 53 | 445 | 判定可能 |
| cooking | 16 | 42 | 458 | 判定可能 |
| drama_story | 33 | 79 | 557 | 判定可能 |
| indonesia_misc | 24 | 70 | 621 | 判定可能 |
| history | 48 | 97 | 653 | 判定可能 |

## ジャンル別 (観測サンプル)

| ジャンル | ヒットch | 監査済 | 再現性ch | 再現率 | 新規ch再現 | 小規模ch再現 | 上位3占有 | 長尺中央値の中央値 | 週投稿中央値 | AIシグナルch | 新着標本ch | 新着標本で5万到達ch率 | 新着標本中央値 | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| indonesia_misc | 687 | 621 | 424 | 68% | 121 | 149 | 11% | 60,719 | 4.0 | 2 | 0 | — | — | {'id': 479, 'en': 135, 'hi': 40, 'zxx': 7, 'ms': 6} |
| history | 711 | 653 | 379 | 58% | 118 | 180 | 20% | 29,666 | 3.1 | 3 | 787 | 17% | 861 | {'en': 346, 'ja': 136, 'es': 102, 'pt': 53, 'hi': 50} |
| drama_story | 606 | 557 | 360 | 65% | 133 | 188 | 16% | 39,414 | 3.9 | 4 | 104 | 41% | 16,358 | {'ja': 186, 'en': 185, 'es': 107, 'hi': 46, 'pt': 37} |
| cooking | 478 | 458 | 341 | 74% | 27 | 73 | 14% | 49,844 | 3.3 | 0 | 48 | 42% | 28,993 | {'ja': 156, 'en': 155, 'es': 64, 'hi': 42, 'id': 33} |
| trivia | 490 | 445 | 262 | 59% | 56 | 117 | 13% | 20,780 | 3.7 | 2 | 776 | 31% | 1,338 | {'ja': 187, 'en': 127, 'es': 56, 'hi': 52, 'pt': 39} |
| gaming_lore | 314 | 292 | 206 | 71% | 23 | 88 | 17% | 80,294 | 3.2 | 1 | 0 | — | — | {'ja': 144, 'en': 136, 'es': 27, 'zxx': 3, 'pt': 2} |
| asset_building | 292 | 268 | 178 | 66% | 33 | 75 | 17% | 71,516 | 3.5 | 0 | 822 | 20% | 1,543 | {'ja': 268, 'id': 6, 'en': 5, 'de': 4, 'zxx': 4} |
| cozy_life | 337 | 299 | 165 | 55% | 50 | 55 | 14% | 36,387 | 2.4 | 4 | 854 | 21% | 1,578 | {'en': 186, 'zh': 81, 'hi': 26, 'ja': 24, 'zxx': 3} |
| maps_geo | 298 | 254 | 158 | 62% | 45 | 92 | 19% | 7,419 | 3.8 | 1 | 68 | 12% | 1,296 | {'en': 222, 'hi': 35, 'ja': 12, 'te': 5, 'ur': 4} |
| horror_mystery | 284 | 261 | 154 | 59% | 44 | 68 | 29% | 75,596 | 3.0 | 1 | 135 | 10% | 318.0 | {'en': 138, 'ja': 72, 'hi': 56, 'te': 3, 'bn': 3} |
| ai_film | 341 | 326 | 150 | 46% | 58 | 89 | 18% | 57,114 | 1.9 | 104 | 82 | 21% | 1,340 | {'en': 199, 'ja': 85, 'hi': 25, 'zxx': 7, 'ur': 6} |
| aviation_military | 309 | 262 | 128 | 49% | 35 | 63 | 15% | 25,466 | 2.9 | 2 | 0 | — | — | {'en': 229, 'hi': 43, 'es': 16, 'id': 5, 'ar': 4} |
| religion_myth | 191 | 183 | 98 | 54% | 22 | 47 | 33% | 51,248 | 2.8 | 1 | 0 | — | — | {'en': 73, 'ja': 64, 'hi': 25, 'es': 16, 'te': 5} |
| diy_craft | 183 | 178 | 98 | 55% | 33 | 37 | 21% | 37,704 | 2.8 | 2 | 83 | 20% | 941 | {'en': 164, 'hi': 11, 'vi': 2, 'bn': 2, 'id': 2} |
| true_crime | 186 | 138 | 96 | 70% | 12 | 19 | 15% | 202,160 | 2.3 | 1 | 0 | — | — | {'en': 150, 'hi': 12, 'fr': 5, 'es': 4, 'ta': 3} |
| kids_edu | 111 | 105 | 82 | 78% | 13 | 13 | 31% | 211,866 | 3.5 | 0 | 0 | — | — | {'en': 96, 'hi': 7, 'zxx': 2, 'ar': 2, 'id': 1} |
| biology_nature | 172 | 158 | 77 | 49% | 30 | 53 | 21% | 10,614 | 4.6 | 2 | 642 | 17% | 1,144 | {'en': 83, 'ja': 58, 'hi': 10, 'es': 8, 'zh': 4} |
| scifi_story | 193 | 186 | 76 | 41% | 35 | 34 | 22% | 17,241 | 3.1 | 17 | 106 | 9% | 328 | {'en': 167, 'hi': 12, 'te': 3, 'ja': 2, 'ta': 2} |
| ai_news_tools | 135 | 128 | 70 | 55% | 1 | 21 | 40% | 48,432 | 3.2 | 16 | 47 | 19% | 1,084 | {'en': 75, 'ja': 42, 'hi': 12, 'ta': 2, 'te': 1} |
| language_learning | 149 | 139 | 70 | 50% | 19 | 24 | 57% | 19,279 | 3.4 | 1 | 45 | 7% | 802.5 | {'en': 102, 'ja': 25, 'hi': 9, 'ar': 4, 'zxx': 2} |
| travel_culture | 130 | 114 | 70 | 61% | 26 | 47 | 39% | 28,990 | 3.8 | 1 | 0 | — | — | {'ja': 88, 'en': 29, 'hi': 4, 'zxx': 3, 'de': 2} |
| science | 178 | 169 | 67 | 40% | 20 | 22 | 31% | 3,076 | 3.5 | 0 | 789 | 10% | 660.5 | {'en': 95, 'hi': 40, 'ja': 33, 'ta': 3, 'te': 3} |
| mens_sexual_health | 162 | 140 | 59 | 42% | 3 | 11 | 29% | 46,845 | 3.7 | 0 | 557 | 6% | 409 | {'en': 85, 'hi': 27, 'ja': 14, 'pt': 8, 'te': 4} |
| tech_explain | 109 | 102 | 58 | 57% | 11 | 17 | 22% | 24,732 | 3.7 | 2 | 41 | 7% | 110.5 | {'en': 85, 'hi': 14, 'id': 2, 'de': 1, 'te': 1} |
| fr_misc | 93 | 81 | 47 | 58% | 9 | 15 | 27% | 77,218 | 2.5 | 0 | 0 | — | — | {'fr': 78, 'en': 13, 'ur': 1, 'hi': 1} |
| space | 82 | 80 | 45 | 56% | 8 | 23 | 33% | 36,804 | 2.8 | 3 | 467 | 7% | 982 | {'en': 38, 'ja': 34, 'hi': 9, 'zxx': 1} |
| comparison_data | 85 | 81 | 39 | 48% | 11 | 26 | 77% | 36,905 | 1.9 | 0 | 0 | — | — | {'en': 81, 'es': 2, 'zxx': 2} |
| math_logic | 94 | 72 | 37 | 51% | 6 | 10 | 34% | 9,905 | 5.7 | 0 | 40 | 22% | 1,694 | {'en': 53, 'hi': 38, 'zxx': 1, 'ur': 1, 'mr': 1} |
| health_body | 78 | 75 | 34 | 45% | 13 | 18 | 37% | 15,227 | 4.0 | 0 | 0 | — | — | {'en': 61, 'ja': 14, 'tr': 1, 'hi': 1, 'fr': 1} |
| sex_trivia_edu | 104 | 87 | 34 | 39% | 9 | 15 | 31% | 7,548 | 4.0 | 1 | 556 | 7% | 431 | {'en': 44, 'ja': 31, 'hi': 13, 'zh': 4, 'id': 2} |
| psychology | 79 | 76 | 33 | 43% | 10 | 11 | 31% | 23,978 | 4.0 | 0 | 503 | 6% | 560 | {'en': 47, 'ja': 25, 'hi': 5, 'zxx': 1, 'ta': 1} |
| infrastructure | 77 | 70 | 31 | 44% | 12 | 15 | 31% | 4,022 | 3.1 | 0 | 65 | 12% | 1,528 | {'en': 51, 'hi': 13, 'ja': 4, 'te': 3, 'bn': 2} |
| personal_finance | 52 | 47 | 22 | 47% | 2 | 3 | 43% | 32,357 | 4.5 | 1 | 46 | 2% | 181.5 | {'en': 27, 'hi': 18, 'te': 3, 'ta': 2, 'ml': 1} |
| korea_misc | 60 | 57 | 20 | 35% | 8 | 13 | 46% | 14,332 | 2.4 | 0 | 0 | — | — | {'ko': 58, 'en': 2} |
| cars_machines | 46 | 44 | 18 | 41% | 10 | 9 | 43% | 859.8 | 4.3 | 2 | 0 | — | — | {'en': 44, 'hi': 2} |
| de_misc | 33 | 29 | 16 | 55% | 2 | 4 | 38% | 100,827 | 4.4 | 0 | 0 | — | — | {'de': 29, 'en': 3, 'hi': 1} |
| relationships_dating | 72 | 60 | 15 | 25% | 7 | 10 | 26% | 8,402 | 3.7 | 0 | 450 | 6% | 377.0 | {'en': 35, 'ja': 28, 'hi': 7, 'ur': 2} |
| sleep_health | 42 | 28 | 15 | 54% | 2 | 10 | 68% | 17,807 | 4.0 | 0 | 159 | 6% | 273.0 | {'ja': 37, 'zh': 3, 'en': 2} |
| economics | 30 | 24 | 12 | 50% | 1 | 2 | 45% | 98,582 | 2.4 | 1 | 53 | 6% | 86 | {'ja': 22, 'en': 6, 'hi': 2} |
| asmr_process | 45 | 39 | 11 | 28% | 5 | 4 | 56% | 498.0 | 5.4 | 1 | 0 | — | — | {'en': 35, 'hi': 5, 'gu': 1, 'ja': 1, 'ur': 1} |
| sports_story | 18 | 16 | 10 | 62% | 0 | 3 | 60% | 81,812 | 5.9 | 0 | 0 | — | — | {'en': 15, 'de': 1, 'hi': 1, 'ur': 1} |
| grooming_men | 11 | 11 | 5 | 45% | 0 | 2 | 58% | 35,372 | 4.4 | 0 | 123 | 7% | 586 | {'en': 4, 'ja': 4, 'es': 3} |
| philosophy | 21 | 19 | 5 | 26% | 0 | 2 | 37% | 7,020 | 3.1 | 0 | 0 | — | — | {'en': 20, 'ta': 1} |
| relaxing_visual | 15 | 15 | 5 | 33% | 1 | 2 | 73% | 10,367 | 2.8 | 0 | 0 | — | — | {'en': 14, 'ase': 1} |
| midlife_men | 9 | 9 | 5 | 56% | 0 | 2 | 92% | 42,522 | 2.1 | 0 | 79 | 8% | 1,308 | {'ja': 9} |
| aga_hair | 5 | 4 | 2 | 50% | 0 | 0 | 99% | 71,995 | 1.5 | 0 | 46 | 7% | 355 | {'ja': 5} |
| side_income | 2 | 2 | 1 | 50% | 0 | 0 | 100% | 41,264 | 1.2 | 0 | 76 | 4% | 338.0 | {'ja': 2} |

再現性の定義: 監査済み・成熟投稿(公開14日以上)5本以上・中央値20,000以上・50,000以上割合30%以上
新着標本: 検索の25%を新着順(公開14〜60日)に充て、伸びなかった投稿も含む典型的な成果を観測(人気順検索だけでは成功例しか見えないため)。

## 再現性のある新興・小規模チャンネル (監査済み)

| チャンネル | ジャンル | 登録者(現在) | 開設日数 | 90日投稿 | 週投稿 | 長尺中央値 | Shorts中央値 | 5万以上割合 | 中央値再生/日 | AIシグナル | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Maya](https://www.youtube.com/channel/UCZxaBVA68d8LRb64Qw2ha5g) | trivia | 75,500 | 4,043 | 5 | 0.4 | — | 56,664,124 | 60% | 1,542,599 | 0% | en |
| [ÓRBITA](https://www.youtube.com/channel/UC0LOe5Jq9jg53hV7ZEnkK4w) | drama_story | 134,000 | 34.5 | 20 | 4.1 | — | — | 100% | 171,773 | 0% | pt |
| [Alin Dan Luna](https://www.youtube.com/channel/UCpgnhBfBzE2HRbzPJKYYWAg) | indonesia_misc | 73,000 | 391.1 | 5 | 0.4 | 10,411,636 | — | 100% | 163,433 | 0% | id |
| [kliegnode.](https://www.youtube.com/channel/UC_OvFEtyD3fgqDwil4IENVA) | indonesia_misc | 36,100 | 670.1 | 61 | 4.7 | — | 2,029,932 | 100% | 136,358 | 2% | en |
| [Lorong Sebelas](https://www.youtube.com/channel/UCx5Q6iW9esj4HUOfrD8u32A) | indonesia_misc | 252,000 | 46.1 | 51 | 7.7 | 754,854 | — | 100% | 127,753 | 0% | en |
| [Voile Steps](https://www.youtube.com/channel/UCyKN8cFVOIEgeOGPDeBXNNA) | diy_craft | 10,200 | 33.9 | 7 | 1.4 | — | 3,487,354 | 83% | 115,459 | 0% | en |
| [CrushTunes Music](https://www.youtube.com/channel/UCc5hNNBEdFh8VoFZAnz9OLQ) | indonesia_misc | 57,600 | 364.0 | 17 | 1.3 | 5,028,230 | 3,079 | 93% | 81,383 | 0% | en |
| [OXPRESS](https://www.youtube.com/channel/UCbYbjEHqUII2-QTG-bboOpg) | drama_story | 180,000 | 112.7 | 42 | 3.3 | 617.0 | 4,623,988 | 91% | 80,401 | 0% | en |
| [Lam Studio](https://www.youtube.com/channel/UCu0QY539In5OLbkhnouFmBA) | indonesia_misc | 284,000 | 56.9 | 102 | 12.6 | — | 35,808 | 99% | 79,847 | 0% | id |
| [DetectiveCbi](https://www.youtube.com/channel/UCjxBG7lvYuCyKwoxEOQZnUg) | psychology | 55,700 | 370.3 | 14 | 1.1 | 3,701 | 3,556,451 | 93% | 74,475 | 0% | en |
| [Farming Friends ](https://www.youtube.com/channel/UCHSCFGxhRWbiEK_Z2NatwrQ) | history | 508,000 | 278.1 | 11 | 0.9 | — | 5,414,711 | 100% | 70,416 | 0% | en |
| [pio the platypus](https://www.youtube.com/channel/UC9WD7bBsWR1r6qwiazpNw3g) | indonesia_misc | 775,000 | 340.5 | 87 | 6.8 | — | 2,538,514 | 100% | 62,261 | 0% | en |
| [Little Caesars Pizza](https://www.youtube.com/channel/UCN6BqkKGqcvUkMF8Z8sgasA) | horror_mystery | 86,500 | 6,751 | 16 | 1.2 | — | 3,349,537 | 75% | 59,547 | 0% | en |
| [DiamanteX](https://www.youtube.com/channel/UCvO-DXlPGZN6-w_oI-ZRoqw) | trivia | 45,400 | 84.1 | 45 | 3.7 | — | 120,264 | 86% | 59,281 | 0% | es |
| [𝐏𝐀𝐑𝐈𝐁𝐇𝐑𝐀𝐌𝐀𝐍
](https://www.youtube.com/channel/UC3FBVOptsNFzWvGQUJPiFGQ) | history | 61,000 | 82.2 | 13 | 1.1 | — | 57,116 | 85% | 58,406 | 0% | hi |
| [Joaquin](https://www.youtube.com/channel/UCghCDxrKdIemWrVXYqRqNSA) | trivia | 39,400 | 1,890 | 43 | 3.3 | — | 1,220,134 | 92% | 56,936 | 0% | en |
| [Science Lab Hindi](https://www.youtube.com/channel/UCTmAf6ku6dN8cYRdbHXol0A) | science | 134,000 | 53.5 | 13 | 1.7 | 8,143 | — | 90% | 54,812 | 0% | hi |
| [Jadi Gini Ya](https://www.youtube.com/channel/UCW5KskJhq-fwtuRMHxW4shw) | indonesia_misc | 57,900 | 44.0 | 31 | 4.9 | — | — | 96% | 52,281 | 0% | id |
| [Telugu Mysteries Stories & Hot Topics](https://www.youtube.com/channel/UC22Aq-RP2VKDUtK9biJRKHQ) | scifi_story | 81,900 | 64.1 | 36 | 3.9 | 1,443 | — | 74% | 51,608 | 0% | te |
| [ちゃまはし【アニメ・声優】](https://www.youtube.com/channel/UCM_9oMuHmuJY2l6hzJcvwvw) | drama_story | 81,600 | 713.4 | 11 | 0.9 | — | 2,577,143 | 100% | 50,556 | 0% | ja |
| [Recetas Luz](https://www.youtube.com/channel/UCz5moH-Vgt5GdSimPeO3iig) | cooking | 35,600 | 17.8 | 19 | 7.5 | — | 904,678 | 75% | 48,055 | 0% | es |
| [Wild Beast Docs](https://www.youtube.com/channel/UCG5Lhki8qLTjW306zcit9Cg) | biology_nature | 27,400 | 6,867 | 10 | 0.8 | 1,308,812 | — | 100% | 47,721 | 0% | en |
| [𝗨𝗻𝗸𝗻𝗼𝘄𝗻 𝗜𝘁𝗶𝗵𝗮𝗮𝘀](https://www.youtube.com/channel/UCLe1rvgvvNh-DbGM2y0ekEw) | history | 96,700 | 211.4 | 21 | 1.6 | 1,794,650 | — | 100% | 47,652 | 5% | hi |
| [Upin & Ipin Indonesia](https://www.youtube.com/channel/UCWaLBLeUqzZGC8EmGVDkkUg) | indonesia_misc | 216,000 | 138.6 | 52 | 4.0 | 2,312,886 | — | 100% | 42,450 | 0% | ms |
| [eiei.edit2](https://www.youtube.com/channel/UCVF36S4mi_pku_-UEa7J3_g) | indonesia_misc | 218,000 | 278.2 | 44 | 3.4 | — | — | 95% | 41,716 | 0% | en |
| [電脳パレード](https://www.youtube.com/channel/UCKpaOI71Yms-VOUkRlNhlKg) | drama_story | 6,970 | 46.4 | 41 | 6.2 | — | — | 100% | 40,986 | 0% | ja |
| [Anant Gatha](https://www.youtube.com/channel/UCs4f9NfsDd0RLwzu9Of0hYA) | ai_film | 70,100 | 280.9 | 6 | 0.5 | 2,446,056 | — | 100% | 40,948 | 0% | hi |
| [Reality Glitch](https://www.youtube.com/channel/UCysnejym_zNfgny-Cf6bvVA) | health_body | 35,600 | 194.9 | 33 | 2.6 | 192,546 | — | 100% | 40,375 | 0% | en |
| [duly](https://www.youtube.com/channel/UC4vPEeVdWnA4Al_qqP3P3zg) | trivia | 90,100 | 423.2 | 10 | 0.8 | — | 2,031,115 | 100% | 40,335 | 0% | ja |
| [Neural Pictures](https://www.youtube.com/channel/UCS97ctTfb7CxQvUGCAfbu2g) | ai_film | 77,400 | 680.0 | 16 | 1.2 | 1,880,104 | — | 100% | 40,245 | 31% | en |
| [Timmy](https://www.youtube.com/channel/UCqW95xAEy9nb7dy3M5JL3vg) | infrastructure | 50,800 | 52.6 | 23 | 3.1 | — | — | 100% | 40,176 | 0% | en |
| [Psilocybinium](https://www.youtube.com/channel/UCz4iZXMfKBDBQxk40LGxU4g) | biology_nature | 89,200 | 446.3 | 30 | 2.3 | — | — | 96% | 40,005 | 0% | en |
| [Weird Little Facts](https://www.youtube.com/channel/UCtzJISwMNR43vnaUJu_VVfw) | trivia | 70,100 | 52.1 | 63 | 8.5 | — | 207,322 | 85% | 39,662 | 0% | es |
| [Bang Bang Monkey - Español](https://www.youtube.com/channel/UCWyh8BpasXgSHzUGIr6bXvQ) | history | 104,000 | 245.3 | 14 | 1.1 | 17,587,610 | — | 77% | 38,227 | 0% | es |
| [Hao Thì Giờ](https://www.youtube.com/channel/UCg4_hSf3ihljPpnI_D6OYRg) | cooking | 115,000 | 70.5 | 119 | 11.8 | — | 764,719 | 99% | 36,298 | 0% | vi |
| [Glowey / جلوي](https://www.youtube.com/channel/UCxPfD5eFKqZAC2mTxB5eDCA) | horror_mystery | 279,000 | 354.0 | 156 | 12.1 | — | 1,401,614 | 98% | 35,733 | 0% | en |
| [FLIP STORIES ](https://www.youtube.com/channel/UC8TUdbEaEAJ7qgEaGms2WLA) | indonesia_misc | 238,000 | 149.3 | 116 | 9.0 | — | 573,256 | 96% | 35,006 | 0% | en |
| [Cine Drop ](https://www.youtube.com/channel/UC4SxGZTAzPFbllLRL5ANrzw) | history | 189,000 | 215.3 | 14 | 1.1 | 2,991,810 | — | 100% | 34,850 | 7% | en |
| [Florss | Dream Frame Academy ♡ ](https://www.youtube.com/channel/UCKDUYbvhGaPZyB-r8Mc83Ug) | ai_film | 30,600 | 73.8 | 18 | 1.7 | — | 1,046,220 | 100% | 33,701 | 0% | en |
| [世界のマイクラ【日本語】](https://www.youtube.com/channel/UCvbrW_M_oV8L7vop9tAFPcQ) | trivia | 115,000 | 346.4 | 53 | 4.1 | — | 1,012,862 | 100% | 33,611 | 0% | ja |

## 仮説一覧

| ID | 状態 | 内容 | 根拠 |
|---|---|---|---|
| aga_hair:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 4}` |
| aga_hair:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9936253574303602, "channels_with_hits": 5}` |
| aga_hair:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 4}` |
| ai_film:llm:2026-11-22T19:44:52Z:4 | insufficient_data | AI film is saturating as AI generation tools spread. With a baseline of 200 or more videos, the base hit rate drops to 10% or less, from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-11-23T08:34:44Z:1 | insufficient_data | AI film is saturating as generation tools spread. Once the baseline covers 150 or more channels, the channel-level hit rate falls to 0.10 or below, so the 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T20:18:13Z:5 | insufficient_data | AI film is saturating: with 150 or more baseline channels, the channel-level hit rate falls to 0.10 or lower. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T23:57:43Z:3 | insufficient_data | AI film is flooded with low-performing AI uploads. With 200 or more baseline videos, the baseline median falls to 800 views or fewer, so typical uploads do not monetise. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-24T08:17:19Z:5 | insufficient_data | AI film is saturating. With 150 or more baseline channels, the channel-level hit rate falls to 0.10 or below, so its 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-24T19:33:10Z:3 | insufficient_data | AI film's typical upload does not monetise. With 150 or more baseline videos, the baseline median falls to 800 views or fewer, down from about 1,340. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-26T18:36:22Z:4 | insufficient_data | AI film is flooded with low-effort uploads. With 160 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,340, so typical AI film uploads do not monetise. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-26T21:38:51Z:5 | insufficient_data | AI film is flooding with generated uploads. With 180 or more baseline videos, including Japanese and Hindi AI short films, the base hit rate falls to 0.12 or below, down from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-12-06T17:23:12Z:5 | insufficient_data | AI film is already crowded with AI-assisted competitors (73 AI-signal channels). Its typical upload does not monetise: with 150 or more baseline videos, the baseline median falls to 800 views or below. | `{"base_median": 1340.5, "base_videos": 98}` |
| asmr_process:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| aviation_military:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| aviation_military:llm:2026-11-22T19:44:52Z:0 | insufficient_data | Aviation/military's 40 replicable hit channels are survivorship bias. In a random baseline of recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| aviation_military:llm:2026-11-23T08:32:16Z:4 | insufficient_data | Aviation/military's low concentration and 59 replicable channels are survivorship bias. A random baseline gives a base hit rate of 0.07 or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| aviation_military:llm:2026-11-23T20:18:13Z:3 | insufficient_data | Aviation/military's low concentration hides poor odds for typical uploaders: with 60 or more baseline videos, the base hit rate is 0.07 or lower. | `{"base_hit_rate": null, "base_videos": 0}` |
| cars_machines:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| comparison_data:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| cooking:llm:2026-11-23T23:57:43Z:0 | insufficient_data | Cooking's strong baseline (0.40 channel-level hit rate from only 48 channels) is a small-sample artifact driven by incumbents. With 100 or more baseline channels, the channel-level hit rate falls to 0.20 or lower. | `{"base_channel_hit_rate": 0.4166666666666667, "base_channels": 48}` |
| cooking:llm:2026-11-24T08:17:19Z:1 | insufficient_data | Cooking's 0.40 channel-level hit rate, measured on only 48 channels, is a small-sample artifact. With 100 or more baseline channels, it falls to 0.20 or below. | `{"base_channel_hit_rate": 0.4166666666666667, "base_channels": 48}` |
| cooking:llm:2026-11-25T18:50:32Z:2 | insufficient_data | Cooking's roughly 29k baseline median comes from a 49-video sample tilted toward incumbents. With 150 or more baseline videos, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| cooking:llm:2026-11-25T21:45:41Z:0 | insufficient_data | Cooking's 0.39 video-level base hit rate rests on only 49 videos, likely drawn from incumbent-heavy queries. With 150 or more baseline videos, the base hit rate falls to 0.20 or below, so typical new cooking uploads rarely reach 50k views. | `{"base_hit_rate": 0.40816326530612246, "base_videos": 49}` |
| cooking:llm:2026-11-26T18:36:22Z:1 | insufficient_data | Cooking's roughly 29k baseline median rests on 49 incumbent-tilted videos. With 150 or more baseline videos, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| cooking:llm:2026-11-26T21:38:51Z:1 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 videos. With 150 or more baseline videos from generic recipe queries, it falls to 0.20 or below, so typical new cooking uploads rarely reach 50k views. | `{"base_hit_rate": 0.40816326530612246, "base_videos": 49}` |
| cooking:llm:2026-11-27T18:23:43Z:1 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 150 or more baseline videos from generic recipe queries, it falls to 0.20 or below. | `{"base_hit_rate": 0.40816326530612246, "base_videos": 49}` |
| cooking:llm:2026-12-05T20:37:00Z:2 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 150 or more baseline videos from generic recipe queries in Japanese and English, it falls to 0.20 or below. | `{"base_hit_rate": 0.40816326530612246, "base_videos": 49}` |
| cooking:llm:2026-12-06T17:23:12Z:2 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 120 or more baseline videos from generic Japanese and English recipe queries, it falls to 0.20 or below. | `{"base_hit_rate": 0.40816326530612246, "base_videos": 49}` |
| cooking:llm:2026-12-06T20:39:21Z:1 | insufficient_data | Cooking's roughly 29k baseline median rests on only 49 incumbent-tilted videos. With 120 or more baseline videos from generic Japanese and English recipe queries, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| de_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| diy_craft:llm:2026-11-24T22:30:39Z:3 | insufficient_data | DIY/craft's 0.20 base hit rate is a small-sample artifact from 97 videos. With 180 or more baseline videos, it falls to 0.12 or below. | `{"base_hit_rate": 0.1958762886597938, "base_videos": 97}` |
| diy_craft:llm:2026-11-25T18:50:32Z:4 | insufficient_data | DIY/craft's typical upload performs weakly, even though 59 hit channels are replicable. With 180 or more baseline videos, the baseline median falls to 600 views or below. | `{"base_median": 941, "base_videos": 97}` |
| drama_story:llm:2026-11-22T16:20:55Z:3 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by the small sample (100 videos). With more baseline videos, the rate falls to 30% or less. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-22T19:44:52Z:2 | insufficient_data | Drama story's 0.49 channel-level hit rate comes from a small, hit-skewed baseline. With 120 or more baseline channels, it falls to 0.30 or below. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-11-23T08:32:16Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate comes from a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-23T08:34:44Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, removing its status as the most accessible niche. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-23T20:18:13Z:1 | insufficient_data | Drama story's 0.46 base hit rate comes from a small, hit-skewed sample: with 200 or more baseline videos, it falls to 0.25 or lower. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-24T08:17:19Z:0 | insufficient_data | Drama story's 0.46 base hit rate comes from a small sample that skews toward hits. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-24T19:33:10Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) is inflated by hit-skewed queries. With 150 or more baseline channels, it falls to 0.25 or below. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-11-26T18:36:22Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not the most accessible niche. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-11-26T21:38:51Z:0 | insufficient_data | Drama story's 0.39 base hit rate comes from 149 videos drawn by hit-skewed queries. Adding neutral Spanish and Portuguese narrated-story queries to reach 250 or more baseline videos pushes the base hit rate to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_hit_rate": 0.40540540540540543, "base_videos": 148}` |
| drama_story:llm:2026-11-27T18:23:43Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate comes from hit-skewed Japanese narration queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-11-27T21:22:32Z:0 | insufficient_data | Drama story's 16k baseline median comes from hit-skewed Japanese narration queries. With 250 or more baseline videos, including Spanish and Portuguese narrated stories, the baseline median falls to 5,000 views or below. That would mean a typical new drama upload earns little even though the hit rate looks high. | `{"base_median": 16358.5, "base_videos": 148}` |
| drama_story:llm:2026-12-05T20:37:00Z:3 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. Adding neutral Spanish and Japanese narration queries to reach 180 or more baseline channels pushes it to 0.25 or below. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-12-06T17:23:12Z:1 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) is driven by hit-skewed Japanese narration queries. Adding neutral Spanish and Indonesian narrated-story queries to reach 160 or more baseline channels pushes it to 0.25 or below. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:llm:2026-12-06T20:39:21Z:4 | insufficient_data | Drama story's 0.40 channel-level hit rate comes from hit-skewed Japanese narration queries. With 160 or more baseline channels, including Spanish narrated-story uploads, it falls to 0.25 or below. | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| fr_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| fr_misc:llm:2026-11-22T19:44:52Z:5 | insufficient_data | French content's 0.84 replicable rate reflects established creators only. In a random baseline of recent French uploads, 8% or fewer reach 50k views. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| gaming_lore:llm:2026-11-22T09:49:53Z:0 | insufficient_data | Gaming lore's strong replicability (51 channels, 27 small) holds up in an unbiased baseline: at least 12% of randomly sampled recent gaming-lore uploads reach 50k views in 90 days. If the rate is lower, the hit-channel sample is survivorship bias. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-22T16:20:55Z:0 | insufficient_data | Gaming lore's replicability among hit channels is survivorship bias. In a random baseline sample of recent uploads, fewer than 10% of videos reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-23T08:32:16Z:2 | insufficient_data | Gaming lore's strong hit-channel replicability (58 channels) is survivorship bias. A random baseline of recent uploads yields a base hit rate of 0.08 or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-23T08:34:44Z:3 | insufficient_data | Gaming lore's 58 replicable hit channels are survivorship bias. A random baseline of at least 60 recent uploads gives a base hit rate of 0.08 or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-23T20:18:13Z:0 | insufficient_data | Gaming lore's 58 replicable hit channels (31 small) are survivorship bias: in a random baseline of at least 60 recent uploads, the base hit rate is 0.08 or lower. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-24T08:17:19Z:2 | insufficient_data | Gaming lore's 57 replicable hit channels reflect survivorship bias. In a random baseline of 60 or more recent uploads, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-25T21:45:41Z:1 | insufficient_data | Gaming lore's 70 replicable hit channels (39 small) may be survivors. With 50 or more baseline channels, the channel-level hit rate is 0.10 or below, meaning most lore uploaders never get a hit. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| gaming_lore:llm:2026-11-26T18:36:22Z:2 | insufficient_data | Gaming lore's 85 replicable hit channels (43 small) are survivors. With 60 or more baseline videos from neutral lore queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-11-27T18:23:43Z:2 | insufficient_data | Gaming lore's 136 replicable hit channels are survivors. In a baseline of 60 or more recent uploads from neutral lore queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-12-05T20:37:00Z:0 | insufficient_data | Gaming lore's 134 replicable hit channels (56 small) may be survivors. With 60 or more baseline videos from neutral English and Japanese lore queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-12-06T17:23:12Z:4 | insufficient_data | Gaming lore's 132 replicable hit channels are survivors. With 60 or more baseline videos from neutral English and Japanese lore and 考察 queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| gaming_lore:llm:2026-12-06T20:39:21Z:2 | insufficient_data | Gaming lore's 133 replicable hit channels are survivors. With 60 or more baseline videos from neutral English and Japanese lore queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| health_body:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| indonesia_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| indonesia_misc:llm:2026-11-22T16:20:55Z:1 | insufficient_data | Indonesian content's 0.87 replicable rate reflects only established channels. Unbiased baseline uploads rarely hit, giving a base hit rate of 8% or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-23T08:32:16Z:5 | insufficient_data | Indonesian content's 0.89 replicable rate belongs to established channels. Baseline uploads hit 50k at a rate of 0.08 or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-24T19:33:10Z:1 | insufficient_data | Indonesian content's 0.89 replicable rate reflects established channels only. In a random baseline of 60 or more recent uploads, 10% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-25T21:45:41Z:2 | insufficient_data | Indonesian content's huge hit-channel medians (about 333k long-form) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-27T18:23:43Z:5 | insufficient_data | Indonesian content's huge hit-channel medians (about 200k long-form) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-12-05T20:37:00Z:5 | insufficient_data | Indonesian content's large hit-channel medians (about 77k long-form, 87k short) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-12-06T17:23:12Z:3 | insufficient_data | Indonesian content's high replicability (287 channels) belongs to established channels. In a baseline of 60 or more recent Indonesian uploads, 10% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-12-06T20:39:21Z:3 | insufficient_data | Indonesian content's 287 replicable channels belong to established players. In a baseline of 60 or more recent Indonesian uploads, 10% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| kids_edu:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| kids_edu:llm:2026-11-25T21:45:41Z:4 | insufficient_data | Kids education's huge medians (about 480k long-form) belong to a few incumbents. In a random baseline of 60 or more recent uploads, the base hit rate is 0.10 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| kids_edu:llm:2026-12-05T20:37:00Z:4 | insufficient_data | Kids education's huge medians (about 220k long-form) belong to a few incumbents. Only 8 of its replicable channels are new. In a random baseline of 60 or more recent uploads, the base hit rate is 0.10 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| korea_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| maps_geo:llm:2026-11-23T23:57:43Z:5 | insufficient_data | Maps/geo's 19 replicable small channels hide poor odds for typical uploaders. With 120 or more baseline channels, the channel-level hit rate is 0.08 or lower. | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:llm:2026-11-26T18:36:22Z:5 | insufficient_data | Maps/geo's 55 replicable small channels hide poor odds for typical uploaders. With 120 or more baseline channels, the channel-level hit rate is 0.08 or below. | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:llm:2026-11-26T21:38:51Z:4 | insufficient_data | Maps/geo's 55 replicable small channels hide poor odds for typical uploaders. With 180 or more baseline videos, including Hindi and other non-English queries, the base hit rate is 0.08 or below. | `{"base_hit_rate": 0.12121212121212122, "base_videos": 99}` |
| math_logic:llm:2026-11-25T18:50:32Z:1 | insufficient_data | Math/logic's 0.20 base hit rate rests on only 50 videos, and its hits are concentrated (top-3 share 0.69). With 120 or more baseline videos, the base hit rate falls to 0.10 or below. | `{"base_hit_rate": 0.2, "base_videos": 50}` |
| philosophy:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| relaxing_visual:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| religion_myth:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| religion_myth:llm:2026-11-23T20:18:13Z:4 | insufficient_data | Religion/myth's 18 replicable small channels are survivors: with 60 or more baseline videos, the base hit rate is 0.07 or lower. | `{"base_hit_rate": null, "base_videos": 0}` |
| religion_myth:llm:2026-11-23T23:57:43Z:1 | insufficient_data | Religion/myth's 18 replicable small channels are survivors. With 50 or more baseline channels, 8% or fewer channels reach 50k views in 90 days. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| scifi_story:llm:2026-11-24T22:30:39Z:2 | insufficient_data | AI-assisted sci-fi stories (17 AI-signal channels, 13 replicable new) look open, but typical uploads fail. With 200 or more baseline videos, the base hit rate stays at or below 0.08. | `{"base_hit_rate": 0.08270676691729323, "base_videos": 133}` |
| side_income:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 2}` |
| side_income:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 1.0, "channels_with_hits": 2}` |
| side_income:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 2}` |
| sports_story:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T08:32:16Z:3 | insufficient_data | Travel/culture's 14 replicable new channels do not generalize. In an unbiased baseline, the channel-level hit rate is 0.10 or less. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T08:34:44Z:4 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise. With 50 or more baseline channels, the channel-level hit rate is 0.10 or below. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T20:18:13Z:2 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise: with 50 or more baseline channels, the channel-level hit rate is 0.10 or lower. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-24T08:17:19Z:3 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise. With 50 or more baseline channels, the channel-level hit rate is 0.10 or below. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| true_crime:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| true_crime:llm:2026-11-24T19:33:10Z:2 | insufficient_data | True crime is closed to newcomers despite its 0.90 replicable rate. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-11-27T18:23:43Z:3 | insufficient_data | True crime's high hit-channel medians (about 317k long-form) hide poor odds for typical uploaders. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-12-05T20:37:00Z:1 | insufficient_data | True crime's 0.72 replicable rate and roughly 243k long-form hit median belong to incumbents. Only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-12-06T20:39:21Z:5 | insufficient_data | True crime is closed to newcomers: only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| aga_hair:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06521739130434782, "base_channels": 46}` |
| ai_film:llm:2026-11-24T22:30:39Z:4 | refuted | AI film's low concentration (top-3 share 0.29) will not hold. With 130 or more hit channels sampled, the top-3 share rises to 0.40 or more as a few AI studios capture the views. | `{"top3_share": 0.1764483747681087, "channels_with_hits": 341}` |
| ai_film:llm:2026-11-25T18:50:32Z:5 | refuted | AI film's replicability is fading as generation tools flood the space. With 200 or more channels audited, the replicable rate falls to 0.40 or below, down from 0.52. | `{"replicable_rate": 0.4601226993865031, "audited_channels": 326}` |
| ai_film:llm:2026-11-27T21:22:32Z:3 | refuted | AI film hits are shrinking as generation tools flood the space. With 260 or more hit channels sampled, the median long-form hit median falls to 30,000 views or below, down from about 67k. | `{"median_long_median": 57113.5, "channels_with_hits": 341}` |
| ai_film:llm:2026-12-05T17:25:40Z:2 | refuted | AI film's replicability is eroding as generation tools spread. With 250 or more audited channels, the replicable rate falls to 0.45 or below, so most AI-film hits are one-offs. | `{"replicable_rate": 0.4601226993865031, "audited_channels": 326}` |
| ai_news_tools:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 128}` |
| asset_building:llm:2026-11-24T22:30:39Z:0 | refuted | Japanese asset-building's 0.79 replicable rate belongs to incumbents. With 80 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 33, "audited_channels": 268}` |
| asset_building:llm:2026-11-25T18:50:32Z:0 | refuted | Japanese asset-building's 0.21 channel-level baseline hit rate (140 channels) is driven by NISA-boom queries. With 250 or more baseline channels, it falls to 0.12 or below, so typical new uploaders rarely hit. | `{"base_channel_hit_rate": 0.20194647201946472, "base_channels": 822}` |
| asset_building:llm:2026-11-26T21:38:51Z:3 | refuted | Japanese asset-building's typical upload is too small to monetise. With 400 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,130. | `{"base_median": 1543, "base_videos": 1133}` |
| asset_building:llm:2026-11-27T21:22:32Z:2 | refuted | Japanese asset-building looks open today (top-3 share 0.27), but NISA-era demand is consolidating. With 200 or more hit channels sampled, the top-3 share rises to 0.35 or above. | `{"top3_share": 0.17246448858074748, "channels_with_hits": 292}` |
| asset_building:llm:2026-12-05T17:25:40Z:4 | refuted | Japanese asset-building's 0.22 channel-level hit rate is driven by NISA-boom queries. With 450 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.20194647201946472, "base_channels": 822}` |
| biology_nature:llm:2026-11-24T22:30:39Z:5 | refuted | Biology/nature's 24 replicable new channels sit on low typical demand. With 300 or more baseline videos, the baseline median stays at or below 1,000 views. | `{"base_median": 1144, "base_videos": 933}` |
| biology_nature:llm:2026-11-27T21:22:32Z:5 | refuted | Biology/nature's 21 replicable new channels are survivors. With 300 or more baseline channels, the channel-level hit rate falls to 0.10 or below, down from 0.15. | `{"base_channel_hit_rate": 0.17133956386292834, "base_channels": 642}` |
| comparison_data:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7705965169509852, "channels_with_hits": 85}` |
| cooking:llm:2026-11-23T08:32:16Z:1 | refuted | Cooking's high baseline (hit rate 0.39, median about 29k) reflects incumbents. With more audits, replicable new channels stay at 6 or fewer, meaning new entrants rarely break in. | `{"replicable_new_channels": 27, "audited_channels": 458}` |
| cooking:llm:2026-11-23T08:34:44Z:5 | refuted | Cooking's strong baseline belongs to incumbents. Even with 120 or more channels audited, replicable new channels stay at 8 or fewer, meaning newcomers rarely break in. | `{"replicable_new_channels": 27, "audited_channels": 458}` |
| cozy_life:llm:2026-12-05T17:25:40Z:1 | refuted | Cozy life's 0.20 base hit rate will not hold. With 600 or more baseline videos, including Chinese and Japanese slow-living uploads, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.20291173794358508, "base_videos": 1099}` |
| drama_story:llm:2026-11-23T23:57:43Z:4 | refuted | Drama story's high hit rate is already attracting AI-assisted competitors. With 60 or more audited channels, at least 5 show AI signals, eroding the edge for a new AI channel. | `{"ai_signal_channels": 4, "audited_channels": 557}` |
| drama_story:llm:2026-11-25T18:50:32Z:3 | refuted | Drama story's hits are winner-take-most. With 100 or more hit channels sampled, the top-3 share rises to 0.55 or above, eroding the room for a new channel. | `{"top3_share": 0.1589309188204432, "channels_with_hits": 606}` |
| economics:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 53}` |
| economics:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 24}` |
| gaming_lore:llm:2026-11-24T19:33:10Z:4 | refuted | Gaming lore's replicable success belongs to incumbents. Even with 100 or more audited channels, replicable new channels stay at 10 or fewer. | `{"replicable_new_channels": 23, "audited_channels": 292}` |
| grooming_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 123}` |
| grooming_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 11}` |
| history:llm:2026-11-24T22:30:39Z:1 | refuted | History's 56 replicable new channels hide weak typical economics. With 400 or more baseline videos, the baseline median stays at or below 600 views, so a typical new history upload does not monetise. | `{"base_median": 861, "base_videos": 993}` |
| history:llm:2026-11-25T21:45:41Z:5 | refuted | History's 66 replicable new channels are survivors of a crowded field. With 450 or more baseline channels, the channel-level hit rate falls to 0.12 or below. | `{"base_channel_hit_rate": 0.17153748411689962, "base_channels": 787}` |
| history:llm:2026-11-26T18:36:22Z:3 | refuted | History's 0.20 base hit rate is inflated by popular-topic queries. With 550 or more baseline videos, including obscure-topic and non-English queries, it falls to 0.12 or below. | `{"base_hit_rate": 0.15508559919436052, "base_videos": 993}` |
| history:llm:2026-11-27T21:22:32Z:4 | refuted | History's 259 replicable channels overstate repeatability. With 550 or more audited channels, including Spanish and obscure-topic queries, the replicable rate falls to 0.45 or below, down from 0.58. That would mean many history hits are one-offs. | `{"replicable_rate": 0.5803981623277182, "audited_channels": 653}` |
| history:llm:2026-12-05T17:25:40Z:3 | refuted | History looks fragmented, but its demand is actually concentrated. With 600 or more hit channels sampled, the top-3 share rises to 0.35 or above, leaving less room for a new channel. | `{"top3_share": 0.19791559365663186, "channels_with_hits": 711}` |
| horror_mystery:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0962962962962963, "base_channels": 135}` |
| horror_mystery:llm:2026-11-22T09:49:53Z:4 | refuted | Horror/mystery is a refuted niche for newcomers: even with a larger baseline, the hit rate stays at or below 6%, despite a 0.72 replicable rate among hit channels. | `{"base_hit_rate": 0.08666666666666667, "base_videos": 150}` |
| kids_edu:llm:2026-11-24T19:33:10Z:5 | refuted | Kids education's huge medians belong to incumbents. With 50 or more audited channels, replicable small channels stay at 2 or fewer, making it a closed market. | `{"replicable_small_channels": 13, "audited_channels": 105}` |
| kids_edu:llm:2026-12-05T17:25:40Z:5 | refuted | Kids education's huge medians belong to incumbents. With 90 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 13, "audited_channels": 105}` |
| language_learning:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06666666666666667, "base_channels": 45}` |
| maps_geo:llm:2026-11-22T16:20:55Z:5 | refuted | Maps/geo hits are concentrated among a few incumbents. With a broader hit-channel sample, the top-3 share rises to 0.55 or more. | `{"top3_share": 0.18792075855366974, "channels_with_hits": 298}` |
| mens_sexual_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05565529622980251, "base_channels": 557}` |
| midlife_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0759493670886076, "base_channels": 79}` |
| midlife_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 9}` |
| midlife_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9220792069436686, "channels_with_hits": 9}` |
| personal_finance:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.021739130434782608, "base_channels": 46}` |
| philosophy:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 19}` |
| psychology:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05765407554671968, "base_channels": 503}` |
| relationships_dating:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06444444444444444, "base_channels": 450}` |
| relaxing_visual:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 15}` |
| relaxing_visual:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7295517296931279, "channels_with_hits": 15}` |
| scifi_story:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09433962264150944, "base_channels": 106}` |
| sex_trivia_edu:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07014388489208633, "base_channels": 556}` |
| side_income:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.039473684210526314, "base_channels": 76}` |
| sleep_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 159}` |
| sleep_health:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.684664645930035, "channels_with_hits": 42}` |
| space:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07494646680942184, "base_channels": 467}` |
| sports_story:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 16}` |
| sports_story:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6041487632490056, "channels_with_hits": 18}` |
| tech_explain:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 41}` |
| travel_culture:llm:2026-11-23T23:57:43Z:2 | refuted | Travel/culture looks open (23 replicable small channels), but demand is actually concentrated. With 70 or more hit channels sampled, the top-3 share stays at 0.50 or above. | `{"top3_share": 0.3913273196406977, "channels_with_hits": 130}` |
| trivia:llm:2026-11-22T16:20:55Z:2 | refuted | Japanese trivia's 17 replicable small channels do not generalize. The channel-level baseline hit rate is 10% or less when sampled broadly. | `{"base_channel_hit_rate": 0.30927835051546393, "base_channels": 776}` |
| trivia:llm:2026-11-26T21:38:51Z:2 | refuted | Japanese trivia's 0.25 channel-level baseline hit rate (142 channels) is inflated by popular 雑学 queries. With 220 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.30927835051546393, "base_channels": 776}` |
| trivia:llm:2026-11-27T18:23:43Z:4 | refuted | Trivia's 0.30 channel-level baseline hit rate is inflated by popular Japanese 雑学 queries. With 260 or more baseline channels, including English and Hindi fact channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.30927835051546393, "base_channels": 776}` |
| trivia:llm:2026-11-27T21:22:32Z:1 | refuted | Trivia's 0.26 video-level base hit rate (248 videos) is inflated by popular Japanese 雑学 queries. With 350 or more baseline videos, including Hindi and English fact content, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.2762096774193548, "base_videos": 992}` |
| trivia:llm:2026-12-05T17:25:40Z:0 | refuted | Trivia's 0.42 base hit rate comes from popular Japanese 雑学 queries. With 500 or more baseline videos, including Hindi and English fact uploads, the base hit rate falls to 0.25 or below, so typical trivia uploads rarely hit. | `{"base_hit_rate": 0.2762096774193548, "base_videos": 992}` |
| true_crime:llm:2026-11-22T19:44:52Z:1 | refuted | True crime's 0.94 replicable rate belongs to incumbents. Even with a larger audit, 3 or fewer replicable channels are new, so a new AI-assisted channel faces a closed market. | `{"replicable_new_channels": 12, "audited_channels": 138}` |
| ai_film:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 58, "audited_channels": 326}` |
| ai_film:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1764483747681087, "channels_with_hits": 341}` |
| ai_film:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4601226993865031, "audited_channels": 326}` |
| ai_news_tools:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19148936170212766, "base_channels": 47}` |
| ai_news_tools:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4043725131124198, "channels_with_hits": 135}` |
| ai_news_tools:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.546875, "audited_channels": 128}` |
| asmr_process:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 39}` |
| asmr_process:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5595258459583021, "channels_with_hits": 45}` |
| asmr_process:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.28205128205128205, "audited_channels": 39}` |
| asset_building:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20194647201946472, "base_channels": 822}` |
| asset_building:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 33, "audited_channels": 268}` |
| asset_building:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.17246448858074748, "channels_with_hits": 292}` |
| asset_building:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.664179104477612, "audited_channels": 268}` |
| aviation_military:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 35, "audited_channels": 262}` |
| aviation_military:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.15396425174499861, "channels_with_hits": 309}` |
| aviation_military:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.48854961832061067, "audited_channels": 262}` |
| biology_nature:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.17133956386292834, "base_channels": 642}` |
| biology_nature:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 30, "audited_channels": 158}` |
| biology_nature:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2105105604695937, "channels_with_hits": 172}` |
| biology_nature:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4873417721518987, "audited_channels": 158}` |
| cars_machines:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 44}` |
| cars_machines:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.43432496857953806, "channels_with_hits": 46}` |
| cars_machines:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4090909090909091, "audited_channels": 44}` |
| comparison_data:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 11, "audited_channels": 81}` |
| comparison_data:llm:2026-11-22T19:44:52Z:3 | supported | Comparison/data videos are winner-take-most. With 60 or more hit channels sampled, the top-3 share stays at 0.70 or above, despite 16 replicable small channels. | `{"top3_share": 0.7705965169509852, "channels_with_hits": 85}` |
| comparison_data:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.48148148148148145, "audited_channels": 81}` |
| cooking:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.4166666666666667, "base_channels": 48}` |
| cooking:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 27, "audited_channels": 458}` |
| cooking:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.13879099803872105, "channels_with_hits": 478}` |
| cooking:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7445414847161572, "audited_channels": 458}` |
| cozy_life:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2107728337236534, "base_channels": 854}` |
| cozy_life:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 50, "audited_channels": 299}` |
| cozy_life:llm:2026-11-22T09:49:53Z:2 | supported | Cozy life's channel-level baseline hit rate stays at or above 0.18 when the baseline is expanded beyond about 100 channels. A drop would mean the 24 replicable new channels are outliers. | `{"base_channel_hit_rate": 0.2107728337236534, "base_channels": 854}` |
| cozy_life:llm:2026-11-22T16:20:55Z:4 | supported | Cozy life's typical views are too low to monetize. The baseline median stays at or below 5,000 views once the sample is expanded. | `{"base_median": 1578, "base_videos": 1099}` |
| cozy_life:llm:2026-11-23T08:34:44Z:2 | supported | Cozy life hits are frequent but small. With 250 or more baseline videos, the median view count stays at or below 2,000, too low to monetise an AI-assisted channel. | `{"base_median": 1578, "base_videos": 1099}` |
| cozy_life:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.13608051367612004, "channels_with_hits": 337}` |
| cozy_life:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5518394648829431, "audited_channels": 299}` |
| de_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 29}` |
| de_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.38213121481211393, "channels_with_hits": 33}` |
| de_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5517241379310345, "audited_channels": 29}` |
| diy_craft:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20481927710843373, "base_channels": 83}` |
| diy_craft:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 33, "audited_channels": 178}` |
| diy_craft:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.20796524008007752, "channels_with_hits": 183}` |
| diy_craft:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.550561797752809, "audited_channels": 178}` |
| drama_story:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 133, "audited_channels": 557}` |
| drama_story:llm:2026-11-22T09:49:53Z:1 | supported | Drama story's high baseline hit rate (0.46) is not driven by a few incumbents: with a larger audit, at least 10 replicable channels are new channels. | `{"replicable_new_channels": 133, "audited_channels": 557}` |
| drama_story:llm:2026-11-25T21:45:41Z:3 | supported | Drama story's 0.80 replicable rate is inflated by a small audit (61 channels). With 100 or more audited channels, the replicable rate falls to 0.65 or below, meaning many hit channels are one-off viral successes. | `{"replicable_rate": 0.6463195691202872, "audited_channels": 557}` |
| drama_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1589309188204432, "channels_with_hits": 606}` |
| drama_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6463195691202872, "audited_channels": 557}` |
| economics:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4491335028897903, "channels_with_hits": 30}` |
| economics:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 24}` |
| fr_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 81}` |
| fr_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2656680591047053, "channels_with_hits": 93}` |
| fr_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5802469135802469, "audited_channels": 81}` |
| gaming_lore:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 292}` |
| gaming_lore:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16883934662974218, "channels_with_hits": 314}` |
| gaming_lore:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7054794520547946, "audited_channels": 292}` |
| grooming_men:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5779964492155538, "channels_with_hits": 11}` |
| grooming_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.45454545454545453, "audited_channels": 11}` |
| health_body:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 75}` |
| health_body:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.36969328197638096, "channels_with_hits": 78}` |
| health_body:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4533333333333333, "audited_channels": 75}` |
| history:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.17153748411689962, "base_channels": 787}` |
| history:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 118, "audited_channels": 653}` |
| history:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.19791559365663186, "channels_with_hits": 711}` |
| history:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5803981623277182, "audited_channels": 653}` |
| horror_mystery:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 44, "audited_channels": 261}` |
| horror_mystery:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.29427119632379817, "channels_with_hits": 284}` |
| horror_mystery:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5900383141762452, "audited_channels": 261}` |
| indonesia_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 121, "audited_channels": 621}` |
| indonesia_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.10919596432968892, "channels_with_hits": 687}` |
| indonesia_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6827697262479872, "audited_channels": 621}` |
| infrastructure:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.12307692307692308, "base_channels": 65}` |
| infrastructure:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 12, "audited_channels": 70}` |
| infrastructure:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3096791976864894, "channels_with_hits": 77}` |
| infrastructure:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.44285714285714284, "audited_channels": 70}` |
| kids_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 105}` |
| kids_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3091777456531747, "channels_with_hits": 111}` |
| kids_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.780952380952381, "audited_channels": 105}` |
| korea_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 57}` |
| korea_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.45612100068910727, "channels_with_hits": 60}` |
| korea_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3508771929824561, "audited_channels": 57}` |
| language_learning:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 19, "audited_channels": 139}` |
| language_learning:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5720373428789935, "channels_with_hits": 149}` |
| language_learning:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5035971223021583, "audited_channels": 139}` |
| maps_geo:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 45, "audited_channels": 254}` |
| maps_geo:llm:2026-11-22T09:49:53Z:5 | supported | Maps/geo demand is not concentrated: with more hit channels sampled, the top-3 share stays at or below 0.45. | `{"top3_share": 0.18792075855366974, "channels_with_hits": 298}` |
| maps_geo:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18792075855366974, "channels_with_hits": 298}` |
| maps_geo:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6220472440944882, "audited_channels": 254}` |
| math_logic:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.225, "base_channels": 40}` |
| math_logic:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 72}` |
| math_logic:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3419875704059328, "channels_with_hits": 94}` |
| math_logic:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5138888888888888, "audited_channels": 72}` |
| mens_sexual_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 140}` |
| mens_sexual_health:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.28745597512051935, "channels_with_hits": 162}` |
| mens_sexual_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.42142857142857143, "audited_channels": 140}` |
| midlife_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5555555555555556, "audited_channels": 9}` |
| personal_finance:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 47}` |
| personal_finance:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4341354495206676, "channels_with_hits": 52}` |
| personal_finance:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.46808510638297873, "audited_channels": 47}` |
| philosophy:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.37415234622095295, "channels_with_hits": 21}` |
| philosophy:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.2631578947368421, "audited_channels": 19}` |
| psychology:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 76}` |
| psychology:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3074988763469533, "channels_with_hits": 79}` |
| psychology:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4342105263157895, "audited_channels": 76}` |
| relationships_dating:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 7, "audited_channels": 60}` |
| relationships_dating:llm:2026-11-24T08:17:19Z:4 | supported | Relationships/dating's 0.30 channel-level hit rate, measured on 60 channels, is inflated. With 100 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.06444444444444444, "base_channels": 450}` |
| relationships_dating:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2589525294157818, "channels_with_hits": 72}` |
| relationships_dating:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.25, "audited_channels": 60}` |
| relaxing_visual:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3333333333333333, "audited_channels": 15}` |
| religion_myth:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 22, "audited_channels": 183}` |
| religion_myth:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.328722073102022, "channels_with_hits": 191}` |
| religion_myth:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5355191256830601, "audited_channels": 183}` |
| science:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.10139416983523447, "base_channels": 789}` |
| science:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 20, "audited_channels": 169}` |
| science:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3146695487160194, "channels_with_hits": 178}` |
| science:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.39644970414201186, "audited_channels": 169}` |
| scifi_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 35, "audited_channels": 186}` |
| scifi_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2248476135220651, "channels_with_hits": 193}` |
| scifi_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.40860215053763443, "audited_channels": 186}` |
| sex_trivia_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 87}` |
| sex_trivia_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.31122358695360075, "channels_with_hits": 104}` |
| sex_trivia_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.39080459770114945, "audited_channels": 87}` |
| sleep_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 28}` |
| sleep_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5357142857142857, "audited_channels": 28}` |
| space:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 80}` |
| space:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3308943452277214, "channels_with_hits": 82}` |
| space:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5625, "audited_channels": 80}` |
| sports_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.625, "audited_channels": 16}` |
| tech_explain:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 11, "audited_channels": 102}` |
| tech_explain:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2165931200311084, "channels_with_hits": 109}` |
| tech_explain:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5686274509803921, "audited_channels": 102}` |
| travel_culture:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 26, "audited_channels": 114}` |
| travel_culture:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3913273196406977, "channels_with_hits": 130}` |
| travel_culture:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6140350877192983, "audited_channels": 114}` |
| trivia:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.30927835051546393, "base_channels": 776}` |
| trivia:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 56, "audited_channels": 445}` |
| trivia:llm:2026-11-22T09:49:53Z:3 | supported | Japanese trivia's low concentration and 17 replicable small channels translate into a baseline hit rate of at least 10%. Otherwise, hits are rare among typical uploaders. | `{"base_hit_rate": 0.2762096774193548, "base_videos": 992}` |
| trivia:llm:2026-12-06T17:23:12Z:0 | supported | Trivia's 0.48 base hit rate (436 videos) is inflated by popular Japanese 雑学 queries. With 600 or more baseline videos, including Hindi and Portuguese fact uploads, the base hit rate falls to 0.30 or below. | `{"base_hit_rate": 0.2762096774193548, "base_videos": 992}` |
| trivia:llm:2026-12-06T20:39:21Z:0 | supported | Trivia's 32k baseline median comes from popular Japanese 雑学 queries. With 600 or more baseline videos, including Spanish and Hindi fact uploads, the baseline median falls to 10,000 views or below. That would mean a typical upload earns far less than the hit rate suggests. | `{"base_median": 1337.5, "base_videos": 992}` |
| trivia:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.13325244307691125, "channels_with_hits": 490}` |
| trivia:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5887640449438202, "audited_channels": 445}` |
| true_crime:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 12, "audited_channels": 138}` |
| true_crime:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.14669256431094313, "channels_with_hits": 186}` |
| true_crime:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6956521739130435, "audited_channels": 138}` |

## 過去事例の公式API再検証

| 動画ID | 事例 | 過去報告値 | API確認結果 |
|---|---|---|---|
| [kiqiQzn12rc](https://www.youtube.com/watch?v=kiqiQzn12rc) | The Curious Stick: Roman army camp | 4.16M-4.30M | views=4,396,188 published=2026-10-10 age_days=41 channel='The Curious Stick' subs_now=12300 |
| [fRQL6LEjwFg](https://www.youtube.com/watch?v=fRQL6LEjwFg) | GoDocs: Saudi Arabia water | 6.77M | views=7,724,212 published=2026-10-11 age_days=41 channel='GoDocs' subs_now=76200 |
| [q2E23sEfMIo](https://www.youtube.com/watch?v=q2E23sEfMIo) | Paper Borders: Roman Empire | 318K | views=348,815 published=2026-10-04 age_days=48 channel='Paper Borders' subs_now=447 |
| [8l-dxq3zwhs](https://www.youtube.com/watch?v=8l-dxq3zwhs) | SimplyTold: why humans wear clothes | 324K | views=325,052 published=2026-10-14 age_days=38 channel='SimplyTold' subs_now=945 |
| [BZkPquCm6v8](https://www.youtube.com/watch?v=BZkPquCm6v8) | Causality: world after WW3 | 4.586M | views=8,897,218 published=2026-11-11 age_days=10 channel='Causality' subs_now=84700 |
| [c2n4WUniQfE](https://www.youtube.com/watch?v=c2n4WUniQfE) | Phantom Expedition: crow language | 739K | views=849,765 published=2026-11-09 age_days=11 channel='Phantom Expedition' subs_now=44300 |
| [BQ6SjJ_VzoQ](https://www.youtube.com/watch?v=BQ6SjJ_VzoQ) | Vicky Qubes: bride cooking | 1.006M | views=2,088,955 published=2026-11-14 age_days=7 channel='Vicky Qubes' subs_now=93500 |
| [95EGhuiNAIk](https://www.youtube.com/watch?v=95EGhuiNAIk) | Cozy Village Tales: small rural house | 170.47M | views=174,794,260 published=2026-09-09 age_days=73 channel='Cozy Village Tales' subs_now=369000 |
| [qT4MQLhUt2k](https://www.youtube.com/watch?v=qT4MQLhUt2k) | Colin@NYC: helping AI short | 2.68M | views=3,048,425 published=2026-11-06 age_days=15 channel='Colin@NYC' subs_now=16800 |
| [TlrjGqHhplc](https://www.youtube.com/watch?v=TlrjGqHhplc) | Lumz Cinema: protecting alien child | 14.1M | views=14,977,144 published=2026-10-02 age_days=49 channel='Lumz Cinema' subs_now=102000 |

## Claude API 仮説生成

`{"error": "BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiBTZoELhN6Co2MVLNWQW, path: /v1/messages, type: invalid_request_error)')"}`

## 直近エラー

- 2026-12-19T17:13:07Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiBTZoELhN6Co2MVLNWQW, path: /v1/messa
- 2026-12-19T17:09:20Z `audit:UCdO-VBmT3zRDSdwt8hVxUvg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-19T14:25:16Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiBEmQvUUEKPhCuyDwkJC, path: /v1/messa
- 2026-12-19T14:23:29Z `audit:UC3tHTNavYzsPQ2KJhQoBPoA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-19T14:20:44Z `audit:UCKllaGAK6s2U4fBCo3AADVg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-19T14:20:37Z `audit:UCZDEjOPQygCDYs2-VeFK3zQ` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-19T14:20:21Z `audit:UCohob5H0iZMP32i25d0d7SA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-19T14:18:33Z `audit:UCmWjJrPnN3-9Kby3TNQ8Rcg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-18T17:48:23Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Ci9cStzTaGU1CynLqwhwg, path: /v1/messa
- 2026-12-18T15:15:22Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Ci9Qn5Amhrjg1NfvTvFPK, path: /v1/messa
