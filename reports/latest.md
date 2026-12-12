# YouTube市場調査レポート
生成: 2026-12-12T05:58:49Z (UTC) / 対象: 公開90日以内・50,000再生以上・音楽除外

## 重要な変化

- 仮説ステータスの変化なし

## 累計カウント

| 指標 | 値 |
|---|---|
| 調査テーマ数 | 356 |
| 稼働中テーマ | 356 |
| 停止テーマ(低収穫) | 0 |
| 検索実行回数 | 813 |
| 検索結果(延べ) | 37,421 |
| 重複排除件数(延べ) | 15,604 |
| 動画(ユニーク) | 552,780 |
| 再生数スナップショット | 906,348 |
| 条件該当動画 | 223,855 |
| チャンネル(ユニーク) | 9,989 |
| 監査済み(確認済み)チャンネル | 6,359 |
| 未監査(未確認)ヒットチャンネル | 647 |
| APIクォータ消費累計 | 145,929 |
| 記録エラー累計 | 46 |

### 今回の実行

```
{
 "searches": 0,
 "search_results": 0,
 "new_videos": 0,
 "duplicate_videos": 0,
 "new_channels": 0,
 "channels_audited": 175,
 "audit_videos": 15620,
 "refreshed": 2500,
 "music_excluded": 0,
 "date_samples": 0,
 "date_sample_videos": 0,
 "errors": 0,
 "stopped_by": null,
 "units_this_run": 999,
 "quota_remaining_today": 8,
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
| side_income | 1 | 1 | 3 | あと5チャンネル |
| aga_hair | 1 | 2 | 5 | あと3チャンネル |
| grooming_men | 3 | 4 | 9 | 判定可能 |
| midlife_men | 3 | 4 | 10 | 判定可能 |
| relaxing_visual | 1 | 2 | 14 | 判定可能 |
| philosophy | 1 | 2 | 15 | 判定可能 |
| sports_story | 1 | 2 | 17 | 判定可能 |
| de_misc | 1 | 2 | 22 | 判定可能 |
| economics | 3 | 5 | 25 | 判定可能 |
| asmr_process | 1 | 2 | 27 | 判定可能 |
| sleep_health | 2 | 3 | 27 | 判定可能 |
| cars_machines | 1 | 2 | 35 | 判定可能 |
| personal_finance | 2 | 3 | 37 | 判定可能 |
| korea_misc | 1 | 2 | 48 | 判定可能 |
| relationships_dating | 6 | 10 | 52 | 判定可能 |
| math_logic | 2 | 4 | 53 | 判定可能 |
| psychology | 2 | 4 | 56 | 判定可能 |
| fr_misc | 2 | 4 | 59 | 判定可能 |
| health_body | 2 | 4 | 60 | 判定可能 |
| infrastructure | 3 | 6 | 62 | 判定可能 |
| space | 2 | 4 | 70 | 判定可能 |
| comparison_data | 3 | 6 | 74 | 判定可能 |
| tech_explain | 3 | 5 | 78 | 判定可能 |
| sex_trivia_edu | 12 | 17 | 84 | 判定可能 |
| kids_edu | 5 | 7 | 90 | 判定可能 |
| ai_news_tools | 2 | 4 | 98 | 判定可能 |
| travel_culture | 8 | 14 | 103 | 判定可能 |
| mens_sexual_health | 8 | 12 | 107 | 判定可能 |
| language_learning | 5 | 8 | 116 | 判定可能 |
| true_crime | 10 | 16 | 122 | 判定可能 |
| biology_nature | 5 | 9 | 126 | 判定可能 |
| science | 5 | 9 | 132 | 判定可能 |
| diy_craft | 4 | 8 | 141 | 判定可能 |
| religion_myth | 22 | 29 | 146 | 判定可能 |
| scifi_story | 5 | 9 | 165 | 判定可能 |
| maps_geo | 9 | 16 | 194 | 判定可能 |
| horror_mystery | 8 | 15 | 213 | 判定可能 |
| aviation_military | 8 | 16 | 238 | 判定可能 |
| asset_building | 23 | 36 | 249 | 判定可能 |
| cozy_life | 9 | 17 | 256 | 判定可能 |
| gaming_lore | 10 | 18 | 257 | 判定可能 |
| ai_film | 10 | 17 | 274 | 判定可能 |
| trivia | 20 | 28 | 343 | 判定可能 |
| cooking | 16 | 26 | 402 | 判定可能 |
| drama_story | 33 | 53 | 467 | 判定可能 |
| indonesia_misc | 24 | 45 | 507 | 判定可能 |
| history | 48 | 70 | 577 | 判定可能 |

## ジャンル別 (観測サンプル)

| ジャンル | ヒットch | 監査済 | 再現性ch | 再現率 | 新規ch再現 | 小規模ch再現 | 上位3占有 | 長尺中央値の中央値 | 週投稿中央値 | AIシグナルch | 新着標本ch | 新着標本で5万到達ch率 | 新着標本中央値 | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| indonesia_misc | 562 | 507 | 354 | 70% | 101 | 118 | 14% | 72,345 | 3.7 | 1 | 0 | — | — | {'id': 405, 'en': 99, 'hi': 28, 'ms': 7, 'zxx': 7} |
| history | 630 | 577 | 345 | 60% | 97 | 159 | 21% | 31,617 | 3.0 | 3 | 673 | 19% | 1,053 | {'en': 314, 'ja': 124, 'es': 86, 'pt': 46, 'hi': 39} |
| drama_story | 512 | 467 | 311 | 67% | 111 | 156 | 17% | 39,817 | 3.8 | 4 | 104 | 40% | 16,348 | {'en': 166, 'ja': 152, 'es': 91, 'hi': 39, 'pt': 28} |
| cooking | 422 | 402 | 298 | 74% | 21 | 62 | 15% | 51,484 | 3.5 | 1 | 48 | 40% | 28,993 | {'ja': 147, 'en': 135, 'es': 53, 'hi': 37, 'id': 30} |
| trivia | 378 | 343 | 218 | 64% | 39 | 94 | 16% | 36,772 | 3.9 | 1 | 486 | 44% | 7,061 | {'ja': 167, 'en': 101, 'hi': 36, 'es': 33, 'pt': 21} |
| gaming_lore | 278 | 257 | 178 | 69% | 22 | 78 | 19% | 84,392 | 3.0 | 1 | 0 | — | — | {'en': 133, 'ja': 117, 'es': 21, 'zxx': 3, 'pt': 2} |
| asset_building | 273 | 249 | 168 | 67% | 30 | 73 | 19% | 75,827 | 3.6 | 1 | 538 | 20% | 1,914 | {'ja': 248, 'id': 6, 'en': 6, 'de': 4, 'zxx': 4} |
| cozy_life | 280 | 256 | 154 | 60% | 49 | 54 | 15% | 41,665 | 2.3 | 4 | 602 | 19% | 1,441 | {'en': 168, 'zh': 52, 'ja': 24, 'hi': 20, 'zxx': 3} |
| ai_film | 287 | 274 | 134 | 49% | 57 | 77 | 18% | 58,749 | 1.9 | 94 | 82 | 21% | 1,340 | {'en': 170, 'ja': 69, 'hi': 25, 'zxx': 4, 'id': 3} |
| maps_geo | 235 | 194 | 133 | 69% | 40 | 77 | 25% | 5,975 | 4.1 | 1 | 68 | 12% | 1,296 | {'en': 166, 'hi': 35, 'ja': 12, 'te': 3, 'ta': 3} |
| horror_mystery | 233 | 213 | 127 | 60% | 33 | 58 | 38% | 84,382 | 2.6 | 0 | 135 | 10% | 318.0 | {'en': 106, 'ja': 62, 'hi': 49, 'te': 3, 'bn': 3} |
| aviation_military | 281 | 238 | 113 | 47% | 27 | 50 | 17% | 27,689 | 2.8 | 1 | 0 | — | — | {'en': 206, 'hi': 39, 'es': 15, 'id': 5, 'ar': 4} |
| true_crime | 168 | 122 | 87 | 71% | 9 | 15 | 19% | 209,140 | 2.1 | 1 | 0 | — | — | {'en': 134, 'hi': 10, 'fr': 5, 'es': 4, 'ta': 3} |
| diy_craft | 145 | 141 | 81 | 57% | 25 | 31 | 21% | 42,628 | 2.9 | 1 | 83 | 20% | 941 | {'en': 131, 'hi': 10, 'vi': 2, 'zxx': 1, 'bn': 1} |
| religion_myth | 151 | 146 | 78 | 53% | 20 | 33 | 37% | 56,256 | 2.8 | 2 | 0 | — | — | {'en': 58, 'ja': 57, 'hi': 19, 'es': 7, 'bn': 3} |
| kids_edu | 96 | 90 | 72 | 80% | 10 | 13 | 39% | 210,788 | 3.1 | 0 | 0 | — | — | {'en': 85, 'hi': 6, 'zxx': 2, 'ar': 1, 'es': 1} |
| scifi_story | 169 | 165 | 70 | 42% | 33 | 32 | 30% | 20,017 | 3.2 | 17 | 106 | 9% | 328 | {'en': 152, 'hi': 8, 'ja': 2, 'ta': 2, 'ur': 1} |
| travel_culture | 119 | 103 | 64 | 62% | 25 | 44 | 44% | 30,100 | 3.3 | 1 | 0 | — | — | {'ja': 78, 'en': 28, 'hi': 3, 'de': 2, 'zxx': 2} |
| biology_nature | 134 | 126 | 62 | 49% | 26 | 43 | 23% | 12,070 | 5.1 | 1 | 465 | 17% | 1,056 | {'en': 61, 'ja': 47, 'hi': 8, 'es': 7, 'zh': 4} |
| language_learning | 124 | 116 | 57 | 49% | 19 | 22 | 63% | 17,267 | 3.8 | 1 | 45 | 7% | 802.5 | {'en': 85, 'ja': 23, 'hi': 6, 'ar': 3, 'zxx': 2} |
| science | 141 | 132 | 55 | 42% | 15 | 14 | 36% | 4,462 | 3.7 | 0 | 567 | 10% | 709 | {'en': 79, 'hi': 31, 'ja': 23, 'ta': 2, 'te': 2} |
| ai_news_tools | 104 | 98 | 53 | 54% | 1 | 14 | 49% | 52,040 | 2.8 | 15 | 47 | 19% | 1,084 | {'en': 53, 'ja': 36, 'hi': 10, 'ta': 2, 'te': 1} |
| mens_sexual_health | 129 | 107 | 50 | 47% | 5 | 11 | 29% | 48,020 | 4.2 | 0 | 400 | 5% | 379.5 | {'en': 70, 'hi': 23, 'ja': 11, 'pt': 6, 'te': 4} |
| tech_explain | 83 | 78 | 46 | 59% | 9 | 16 | 27% | 18,636 | 4.1 | 2 | 41 | 7% | 110.5 | {'en': 65, 'hi': 9, 'ta': 1, 'de': 1, 'te': 1} |
| space | 72 | 70 | 42 | 60% | 9 | 22 | 34% | 47,816 | 2.8 | 3 | 316 | 8% | 998 | {'en': 36, 'ja': 27, 'hi': 8, 'zxx': 1} |
| fr_misc | 66 | 59 | 40 | 68% | 9 | 15 | 33% | 67,114 | 2.6 | 0 | 0 | — | — | {'fr': 55, 'en': 10, 'ur': 1} |
| comparison_data | 78 | 74 | 33 | 45% | 10 | 21 | 79% | 29,360 | 1.7 | 0 | 0 | — | — | {'en': 75, 'zxx': 2, 'es': 1} |
| sex_trivia_edu | 101 | 84 | 31 | 37% | 8 | 12 | 31% | 12,540 | 3.7 | 1 | 349 | 6% | 483 | {'en': 41, 'ja': 31, 'hi': 13, 'zh': 4, 'id': 2} |
| math_logic | 75 | 53 | 29 | 55% | 4 | 7 | 36% | 22,474 | 5.0 | 0 | 40 | 22% | 1,694 | {'en': 41, 'hi': 31, 'zxx': 1, 'ur': 1, 'mr': 1} |
| health_body | 64 | 60 | 24 | 40% | 10 | 13 | 44% | 11,108 | 4.2 | 0 | 0 | — | — | {'en': 47, 'ja': 14, 'tr': 1, 'hi': 1, 'fr': 1} |
| psychology | 59 | 56 | 24 | 43% | 9 | 7 | 43% | 28,838 | 3.7 | 0 | 341 | 6% | 458 | {'en': 34, 'ja': 21, 'hi': 3, 'zxx': 1} |
| infrastructure | 69 | 62 | 23 | 37% | 8 | 11 | 35% | 4,416 | 3.3 | 0 | 65 | 12% | 1,527 | {'en': 47, 'hi': 12, 'ja': 4, 'te': 3, 'bn': 2} |
| personal_finance | 41 | 37 | 20 | 54% | 1 | 0 | 36% | 45,236 | 4.4 | 1 | 46 | 2% | 181.5 | {'en': 23, 'hi': 12, 'ta': 2, 'te': 2, 'ml': 1} |
| relationships_dating | 62 | 52 | 16 | 31% | 8 | 11 | 27% | 12,000 | 3.6 | 0 | 322 | 8% | 388 | {'ja': 29, 'en': 27, 'hi': 5, 'ur': 1} |
| cars_machines | 37 | 35 | 16 | 46% | 8 | 8 | 45% | 936.0 | 5.4 | 2 | 0 | — | — | {'en': 34, 'hi': 3} |
| sleep_health | 40 | 27 | 15 | 56% | 2 | 10 | 69% | 23,989 | 3.5 | 0 | 114 | 5% | 257 | {'ja': 37, 'zh': 2, 'en': 1} |
| korea_misc | 50 | 48 | 15 | 31% | 5 | 8 | 50% | 18,044 | 2.5 | 0 | 0 | — | — | {'ko': 48, 'en': 2} |
| economics | 31 | 25 | 14 | 56% | 1 | 4 | 41% | 105,350 | 2.5 | 1 | 53 | 6% | 86 | {'ja': 23, 'en': 6, 'hi': 2} |
| de_misc | 24 | 22 | 12 | 55% | 2 | 4 | 43% | 51,914 | 4.5 | 0 | 0 | — | — | {'de': 20, 'en': 3, 'hi': 1} |
| sports_story | 19 | 17 | 12 | 71% | 1 | 4 | 58% | 102,992 | 5.7 | 0 | 0 | — | — | {'en': 16, 'de': 1, 'hi': 1, 'ur': 1} |
| asmr_process | 32 | 27 | 10 | 37% | 5 | 5 | 62% | 964.0 | 5.2 | 1 | 0 | — | — | {'en': 27, 'gu': 1, 'ja': 1, 'hi': 1, 'ur': 1} |
| relaxing_visual | 14 | 14 | 5 | 36% | 1 | 2 | 77% | 9,214 | 2.3 | 0 | 0 | — | — | {'en': 14} |
| midlife_men | 10 | 10 | 5 | 50% | 0 | 2 | 89% | 43,546 | 1.8 | 0 | 68 | 9% | 1,345 | {'ja': 10} |
| grooming_men | 9 | 9 | 4 | 44% | 0 | 2 | 59% | 63,986 | 4.4 | 0 | 106 | 8% | 571.0 | {'ja': 4, 'es': 3, 'en': 2} |
| aga_hair | 6 | 5 | 3 | 60% | 0 | 0 | 96% | 68,820 | 2.1 | 0 | 39 | 5% | 336.0 | {'ja': 6} |
| philosophy | 16 | 15 | 3 | 20% | 0 | 1 | 50% | 4,038 | 3.6 | 0 | 0 | — | — | {'en': 16} |
| side_income | 3 | 3 | 1 | 33% | 0 | 0 | 100% | 27,854 | 0.3 | 0 | 52 | 2% | 330.5 | {'ja': 3} |

再現性の定義: 監査済み・成熟投稿(公開14日以上)5本以上・中央値20,000以上・50,000以上割合30%以上
新着標本: 検索の25%を新着順(公開14〜60日)に充て、伸びなかった投稿も含む典型的な成果を観測(人気順検索だけでは成功例しか見えないため)。

## 再現性のある新興・小規模チャンネル (監査済み)

| チャンネル | ジャンル | 登録者(現在) | 開設日数 | 90日投稿 | 週投稿 | 長尺中央値 | Shorts中央値 | 5万以上割合 | 中央値再生/日 | AIシグナル | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ÓRBITA](https://www.youtube.com/channel/UC0LOe5Jq9jg53hV7ZEnkK4w) | drama_story | 87,000 | 27.1 | 17 | 4.4 | — | — | 100% | 142,269 | 0% | pt |
| [Lorong Sebelas](https://www.youtube.com/channel/UCx5Q6iW9esj4HUOfrD8u32A) | indonesia_misc | 172,000 | 38.6 | 42 | 7.6 | 401,703 | — | 100% | 136,292 | 0% | en |
| [OXPRESS](https://www.youtube.com/channel/UCbYbjEHqUII2-QTG-bboOpg) | drama_story | 162,000 | 105.3 | 37 | 2.9 | 617.0 | 5,541,881 | 90% | 130,313 | 0% | en |
| [Farming Friends ](https://www.youtube.com/channel/UCHSCFGxhRWbiEK_Z2NatwrQ) | history | 486,000 | 270.6 | 13 | 1.0 | — | 5,326,141 | 100% | 103,277 | 0% | en |
| [kliegnode.](https://www.youtube.com/channel/UC_OvFEtyD3fgqDwil4IENVA) | indonesia_misc | 22,400 | 662.6 | 39 | 3.0 | — | 1,323,059 | 100% | 102,923 | 3% | en |
| [CrushTunes Music](https://www.youtube.com/channel/UCc5hNNBEdFh8VoFZAnz9OLQ) | indonesia_misc | 50,900 | 356.5 | 16 | 1.2 | 4,602,602 | 2,750 | 92% | 85,600 | 0% | en |
| [Science Lab Hindi](https://www.youtube.com/channel/UCTmAf6ku6dN8cYRdbHXol0A) | science | 111,000 | 46.1 | 10 | 1.5 | 7,129 | — | 80% | 84,825 | 0% | hi |
| [Jadi Gini Ya](https://www.youtube.com/channel/UCW5KskJhq-fwtuRMHxW4shw) | indonesia_misc | 43,800 | 36.5 | 25 | 4.8 | — | — | 93% | 83,961 | 0% | id |
| [Lam Studio](https://www.youtube.com/channel/UCu0QY539In5OLbkhnouFmBA) | indonesia_misc | 253,000 | 49.4 | 86 | 12.2 | — | 32,378 | 98% | 78,024 | 0% | id |
| [Neural Pictures](https://www.youtube.com/channel/UCS97ctTfb7CxQvUGCAfbu2g) | ai_film | 75,400 | 672.6 | 14 | 1.1 | 2,716,482 | — | 100% | 66,827 | 7% | en |
| [pio the platypus](https://www.youtube.com/channel/UC9WD7bBsWR1r6qwiazpNw3g) | indonesia_misc | 736,000 | 333.0 | 88 | 6.8 | — | 2,439,854 | 100% | 62,008 | 0% | en |
| [Joaquin](https://www.youtube.com/channel/UCghCDxrKdIemWrVXYqRqNSA) | trivia | 34,600 | 1,883 | 39 | 3.0 | — | 1,217,571 | 93% | 61,964 | 0% | en |
| [duly](https://www.youtube.com/channel/UC4vPEeVdWnA4Al_qqP3P3zg) | trivia | 89,800 | 415.7 | 11 | 0.9 | — | 3,263,258 | 100% | 59,006 | 0% | ja |
| [ちゃまはし【アニメ・声優】](https://www.youtube.com/channel/UCM_9oMuHmuJY2l6hzJcvwvw) | drama_story | 80,900 | 705.9 | 10 | 0.8 | — | 2,461,430 | 100% | 56,291 | 0% | ja |
| [Cine Drop ](https://www.youtube.com/channel/UC4SxGZTAzPFbllLRL5ANrzw) | ai_film | 184,000 | 207.8 | 11 | 0.9 | 2,894,758 | — | 100% | 55,214 | 9% | en |
| [𝗨𝗻𝗸𝗻𝗼𝘄𝗻 𝗜𝘁𝗶𝗵𝗮𝗮𝘀](https://www.youtube.com/channel/UCLe1rvgvvNh-DbGM2y0ekEw) | history | 91,800 | 204.0 | 21 | 1.6 | 1,667,848 | — | 100% | 54,732 | 0% | hi |
| [Telugu Mysteries Stories & Hot Topics](https://www.youtube.com/channel/UC22Aq-RP2VKDUtK9biJRKHQ) | scifi_story | 66,700 | 56.6 | 29 | 3.6 | 1,285 | — | 70% | 52,662 | 0% | te |
| [𝐏𝐀𝐑𝐈𝐁𝐇𝐑𝐀𝐌𝐀𝐍
](https://www.youtube.com/channel/UC3FBVOptsNFzWvGQUJPiFGQ) | history | 53,900 | 74.7 | 13 | 1.2 | — | 53,601 | 82% | 52,424 | 0% | en |
| [Weird Little Facts](https://www.youtube.com/channel/UCtzJISwMNR43vnaUJu_VVfw) | trivia | 49,800 | 44.6 | 46 | 7.2 | — | 160,040 | 86% | 51,433 | 0% | es |
| [Psilocybinium](https://www.youtube.com/channel/UCz4iZXMfKBDBQxk40LGxU4g) | biology_nature | 81,600 | 438.8 | 28 | 2.2 | — | — | 100% | 45,268 | 0% | en |
| [FLIP STORIES ](https://www.youtube.com/channel/UC8TUdbEaEAJ7qgEaGms2WLA) | indonesia_misc | 205,000 | 141.8 | 95 | 7.4 | — | 377,150 | 94% | 44,568 | 0% | en |
| [Kip Stories](https://www.youtube.com/channel/UCJHN9Q6_vpQtEcjjiTpIiLg) | horror_mystery | 79,900 | 994.9 | 37 | 2.9 | — | — | 100% | 42,089 | 0% | en |
| [Upin & Ipin Indonesia](https://www.youtube.com/channel/UCWaLBLeUqzZGC8EmGVDkkUg) | indonesia_misc | 202,000 | 131.1 | 50 | 3.9 | 2,563,674 | — | 100% | 41,872 | 0% | ms |
| [manishpedia](https://www.youtube.com/channel/UCvg9dw7JbzQJ34pFQPRbEEg) | history | 256,000 | 182.6 | 31 | 2.4 | — | — | 100% | 40,668 | 0% | en |
| [MapLore](https://www.youtube.com/channel/UC6SMANr0NH7I8wsHGkF-oKw) | aviation_military | 114,000 | 246.6 | 36 | 2.8 | 23,295 | — | 95% | 40,135 | 0% | en |
| [World Ji Ke](https://www.youtube.com/channel/UCJHc62QVT61jSG07fjfswWg) | maps_geo | 105,000 | 216.8 | 19 | 1.5 | — | 1,637,652 | 100% | 38,299 | 0% | en |
| [Milyty](https://www.youtube.com/channel/UC4KFqHylsvG4heP9L8YUbFQ) | indonesia_misc | 55,100 | 4,010 | 19 | 1.5 | — | — | 100% | 38,062 | 0% | id |
| [Glowey / جلوي](https://www.youtube.com/channel/UCxPfD5eFKqZAC2mTxB5eDCA) | horror_mystery | 272,000 | 346.6 | 164 | 12.8 | — | 1,621,964 | 99% | 37,116 | 0% | ar |
| [weme size](https://www.youtube.com/channel/UCNk2Oar1rRo_FDJfCsy_N8Q) | comparison_data | 7,830 | 623.1 | 7 | 0.5 | 11,278 | 1,323,040 | 71% | 36,776 | 0% | en |
| [Wild Beast Docs](https://www.youtube.com/channel/UCG5Lhki8qLTjW306zcit9Cg) | biology_nature | 24,500 | 6,859 | 9 | 0.7 | 1,118,229 | — | 100% | 35,260 | 0% | en |
| [SSK_EDIT](https://www.youtube.com/channel/UCQu_9dOMnyqcNgSl9Fddf6w) | indonesia_misc | 76,800 | 3,212 | 27 | 2.1 | — | — | 96% | 33,699 | 0% | en |
| [Zflix Edits](https://www.youtube.com/channel/UCSIeHS8ogyuMLPsPlIi25ZA) | history | 38,300 | 2,176 | 8 | 0.6 | — | 1,246,021 | 88% | 33,467 | 0% | en |
| [konon](https://www.youtube.com/channel/UChlXXJxfcdo5CEg77T-miFw) | indonesia_misc | 122,000 | 38.7 | 116 | 21.0 | 165,099 | — | 99% | 32,845 | 0% | id |
| [Bang Bang Monkey Song](https://www.youtube.com/channel/UCH8VMfAr2k7R8xVpla10V0w) | kids_edu | 257,000 | 237.9 | 27 | 2.1 | 289,598 | — | 96% | 32,815 | 0% | en |
| [じんわり劇場](https://www.youtube.com/channel/UCFncJjz2MDCCbBgm-uaZVlA) | drama_story | 77,500 | 140.9 | 34 | 2.6 | 3,267 | 103,232 | 97% | 32,289 | 9% | ja |
| [Richy Edits](https://www.youtube.com/channel/UCk-B1Xeziq9OYXK7BYmCm1Q) | scifi_story | 243,000 | 197.7 | 53 | 4.1 | — | 748,739 | 100% | 31,805 | 0% | en |
| [Florss | Dream Frame Academy ♡ ](https://www.youtube.com/channel/UCKDUYbvhGaPZyB-r8Mc83Ug) | ai_film | 25,500 | 66.3 | 17 | 1.8 | — | 872,866 | 100% | 31,441 | 0% | en |
| [Elwin Ranking](https://www.youtube.com/channel/UC1B5kOrsDqNagxw6138qFvQ) | trivia | 49,200 | 293.1 | 12 | 0.9 | — | 1,812,690 | 100% | 31,107 | 0% | en |
| [Why Guy](https://www.youtube.com/channel/UC5epkgKdOu7NolxXuj2yylQ) | aviation_military | 250,000 | 347.5 | 28 | 2.2 | — | 1,303,576 | 100% | 31,083 | 0% | en |
| [RazoGames](https://www.youtube.com/channel/UCg_YbcTvBpnkHhoaHHOY4Pw) | true_crime | 5,970,000 | 207.3 | 27 | 2.1 | 1,625,147 | 2,743,418 | 100% | 30,502 | 0% | es |

## 仮説一覧

| ID | 状態 | 内容 | 根拠 |
|---|---|---|---|
| aga_hair:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 5}` |
| aga_hair:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9609673188133468, "channels_with_hits": 6}` |
| aga_hair:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6, "audited_channels": 5}` |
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
| cooking:llm:2026-11-23T23:57:43Z:0 | insufficient_data | Cooking's strong baseline (0.40 channel-level hit rate from only 48 channels) is a small-sample artifact driven by incumbents. With 100 or more baseline channels, the channel-level hit rate falls to 0.20 or lower. | `{"base_channel_hit_rate": 0.3958333333333333, "base_channels": 48}` |
| cooking:llm:2026-11-24T08:17:19Z:1 | insufficient_data | Cooking's 0.40 channel-level hit rate, measured on only 48 channels, is a small-sample artifact. With 100 or more baseline channels, it falls to 0.20 or below. | `{"base_channel_hit_rate": 0.3958333333333333, "base_channels": 48}` |
| cooking:llm:2026-11-25T18:50:32Z:2 | insufficient_data | Cooking's roughly 29k baseline median comes from a 49-video sample tilted toward incumbents. With 150 or more baseline videos, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| cooking:llm:2026-11-25T21:45:41Z:0 | insufficient_data | Cooking's 0.39 video-level base hit rate rests on only 49 videos, likely drawn from incumbent-heavy queries. With 150 or more baseline videos, the base hit rate falls to 0.20 or below, so typical new cooking uploads rarely reach 50k views. | `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}` |
| cooking:llm:2026-11-26T18:36:22Z:1 | insufficient_data | Cooking's roughly 29k baseline median rests on 49 incumbent-tilted videos. With 150 or more baseline videos, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| cooking:llm:2026-11-26T21:38:51Z:1 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 videos. With 150 or more baseline videos from generic recipe queries, it falls to 0.20 or below, so typical new cooking uploads rarely reach 50k views. | `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}` |
| cooking:llm:2026-11-27T18:23:43Z:1 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 150 or more baseline videos from generic recipe queries, it falls to 0.20 or below. | `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}` |
| cooking:llm:2026-12-05T20:37:00Z:2 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 150 or more baseline videos from generic recipe queries in Japanese and English, it falls to 0.20 or below. | `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}` |
| cooking:llm:2026-12-06T17:23:12Z:2 | insufficient_data | Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 120 or more baseline videos from generic Japanese and English recipe queries, it falls to 0.20 or below. | `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}` |
| cooking:llm:2026-12-06T20:39:21Z:1 | insufficient_data | Cooking's roughly 29k baseline median rests on only 49 incumbent-tilted videos. With 120 or more baseline videos from generic Japanese and English recipe queries, the baseline median falls to 5,000 views or below. | `{"base_median": 28993, "base_videos": 49}` |
| de_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| diy_craft:llm:2026-11-24T22:30:39Z:3 | insufficient_data | DIY/craft's 0.20 base hit rate is a small-sample artifact from 97 videos. With 180 or more baseline videos, it falls to 0.12 or below. | `{"base_hit_rate": 0.1958762886597938, "base_videos": 97}` |
| diy_craft:llm:2026-11-25T18:50:32Z:4 | insufficient_data | DIY/craft's typical upload performs weakly, even though 59 hit channels are replicable. With 180 or more baseline videos, the baseline median falls to 600 views or below. | `{"base_median": 941, "base_videos": 97}` |
| drama_story:llm:2026-11-22T16:20:55Z:3 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by the small sample (100 videos). With more baseline videos, the rate falls to 30% or less. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-22T19:44:52Z:2 | insufficient_data | Drama story's 0.49 channel-level hit rate comes from a small, hit-skewed baseline. With 120 or more baseline channels, it falls to 0.30 or below. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-11-23T08:32:16Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate comes from a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-23T08:34:44Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, removing its status as the most accessible niche. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-23T20:18:13Z:1 | insufficient_data | Drama story's 0.46 base hit rate comes from a small, hit-skewed sample: with 200 or more baseline videos, it falls to 0.25 or lower. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-24T08:17:19Z:0 | insufficient_data | Drama story's 0.46 base hit rate comes from a small sample that skews toward hits. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-24T19:33:10Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) is inflated by hit-skewed queries. With 150 or more baseline channels, it falls to 0.25 or below. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-11-26T18:36:22Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not the most accessible niche. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-11-26T21:38:51Z:0 | insufficient_data | Drama story's 0.39 base hit rate comes from 149 videos drawn by hit-skewed queries. Adding neutral Spanish and Portuguese narrated-story queries to reach 250 or more baseline videos pushes the base hit rate to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_hit_rate": 0.3918918918918919, "base_videos": 148}` |
| drama_story:llm:2026-11-27T18:23:43Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate comes from hit-skewed Japanese narration queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-11-27T21:22:32Z:0 | insufficient_data | Drama story's 16k baseline median comes from hit-skewed Japanese narration queries. With 250 or more baseline videos, including Spanish and Portuguese narrated stories, the baseline median falls to 5,000 views or below. That would mean a typical new drama upload earns little even though the hit rate looks high. | `{"base_median": 16348.0, "base_videos": 148}` |
| drama_story:llm:2026-12-05T20:37:00Z:3 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. Adding neutral Spanish and Japanese narration queries to reach 180 or more baseline channels pushes it to 0.25 or below. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-12-06T17:23:12Z:1 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) is driven by hit-skewed Japanese narration queries. Adding neutral Spanish and Indonesian narrated-story queries to reach 160 or more baseline channels pushes it to 0.25 or below. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:llm:2026-12-06T20:39:21Z:4 | insufficient_data | Drama story's 0.40 channel-level hit rate comes from hit-skewed Japanese narration queries. With 160 or more baseline channels, including Spanish narrated-story uploads, it falls to 0.25 or below. | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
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
| side_income:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 3}` |
| side_income:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 1.0, "channels_with_hits": 3}` |
| side_income:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3333333333333333, "audited_channels": 3}` |
| sports_story:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T08:32:16Z:3 | insufficient_data | Travel/culture's 14 replicable new channels do not generalize. In an unbiased baseline, the channel-level hit rate is 0.10 or less. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T08:34:44Z:4 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise. With 50 or more baseline channels, the channel-level hit rate is 0.10 or below. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-23T20:18:13Z:2 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise: with 50 or more baseline channels, the channel-level hit rate is 0.10 or lower. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| travel_culture:llm:2026-11-24T08:17:19Z:3 | insufficient_data | Travel/culture's 14 replicable new channels do not generalise. With 50 or more baseline channels, the channel-level hit rate is 0.10 or below. | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| trivia:llm:2026-12-06T17:23:12Z:0 | insufficient_data | Trivia's 0.48 base hit rate (436 videos) is inflated by popular Japanese 雑学 queries. With 600 or more baseline videos, including Hindi and Portuguese fact uploads, the base hit rate falls to 0.30 or below. | `{"base_hit_rate": 0.4006677796327212, "base_videos": 599}` |
| trivia:llm:2026-12-06T20:39:21Z:0 | insufficient_data | Trivia's 32k baseline median comes from popular Japanese 雑学 queries. With 600 or more baseline videos, including Spanish and Hindi fact uploads, the baseline median falls to 10,000 views or below. That would mean a typical upload earns far less than the hit rate suggests. | `{"base_median": 7061, "base_videos": 599}` |
| true_crime:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| true_crime:llm:2026-11-24T19:33:10Z:2 | insufficient_data | True crime is closed to newcomers despite its 0.90 replicable rate. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-11-27T18:23:43Z:3 | insufficient_data | True crime's high hit-channel medians (about 317k long-form) hide poor odds for typical uploaders. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-12-05T20:37:00Z:1 | insufficient_data | True crime's 0.72 replicable rate and roughly 243k long-form hit median belong to incumbents. Only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-12-06T20:39:21Z:5 | insufficient_data | True crime is closed to newcomers: only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| aga_hair:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05128205128205128, "base_channels": 39}` |
| ai_film:llm:2026-11-24T22:30:39Z:4 | refuted | AI film's low concentration (top-3 share 0.29) will not hold. With 130 or more hit channels sampled, the top-3 share rises to 0.40 or more as a few AI studios capture the views. | `{"top3_share": 0.18424651953428675, "channels_with_hits": 287}` |
| ai_film:llm:2026-11-25T18:50:32Z:5 | refuted | AI film's replicability is fading as generation tools flood the space. With 200 or more channels audited, the replicable rate falls to 0.40 or below, down from 0.52. | `{"replicable_rate": 0.48905109489051096, "audited_channels": 274}` |
| ai_film:llm:2026-11-27T21:22:32Z:3 | refuted | AI film hits are shrinking as generation tools flood the space. With 260 or more hit channels sampled, the median long-form hit median falls to 30,000 views or below, down from about 67k. | `{"median_long_median": 58749.25, "channels_with_hits": 287}` |
| ai_film:llm:2026-12-05T17:25:40Z:2 | refuted | AI film's replicability is eroding as generation tools spread. With 250 or more audited channels, the replicable rate falls to 0.45 or below, so most AI-film hits are one-offs. | `{"replicable_rate": 0.48905109489051096, "audited_channels": 274}` |
| ai_news_tools:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 98}` |
| asmr_process:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6245057154095612, "channels_with_hits": 32}` |
| asset_building:llm:2026-11-24T22:30:39Z:0 | refuted | Japanese asset-building's 0.79 replicable rate belongs to incumbents. With 80 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 30, "audited_channels": 249}` |
| asset_building:llm:2026-11-25T18:50:32Z:0 | refuted | Japanese asset-building's 0.21 channel-level baseline hit rate (140 channels) is driven by NISA-boom queries. With 250 or more baseline channels, it falls to 0.12 or below, so typical new uploaders rarely hit. | `{"base_channel_hit_rate": 0.20260223048327136, "base_channels": 538}` |
| asset_building:llm:2026-11-26T21:38:51Z:3 | refuted | Japanese asset-building's typical upload is too small to monetise. With 400 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,130. | `{"base_median": 1914, "base_videos": 753}` |
| asset_building:llm:2026-11-27T21:22:32Z:2 | refuted | Japanese asset-building looks open today (top-3 share 0.27), but NISA-era demand is consolidating. With 200 or more hit channels sampled, the top-3 share rises to 0.35 or above. | `{"top3_share": 0.18898597662980712, "channels_with_hits": 273}` |
| asset_building:llm:2026-12-05T17:25:40Z:4 | refuted | Japanese asset-building's 0.22 channel-level hit rate is driven by NISA-boom queries. With 450 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.20260223048327136, "base_channels": 538}` |
| biology_nature:llm:2026-11-24T22:30:39Z:5 | refuted | Biology/nature's 24 replicable new channels sit on low typical demand. With 300 or more baseline videos, the baseline median stays at or below 1,000 views. | `{"base_median": 1056, "base_videos": 643}` |
| biology_nature:llm:2026-11-27T21:22:32Z:5 | refuted | Biology/nature's 21 replicable new channels are survivors. With 300 or more baseline channels, the channel-level hit rate falls to 0.10 or below, down from 0.15. | `{"base_channel_hit_rate": 0.16989247311827957, "base_channels": 465}` |
| comparison_data:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7920638293909589, "channels_with_hits": 78}` |
| cooking:llm:2026-11-23T08:32:16Z:1 | refuted | Cooking's high baseline (hit rate 0.39, median about 29k) reflects incumbents. With more audits, replicable new channels stay at 6 or fewer, meaning new entrants rarely break in. | `{"replicable_new_channels": 21, "audited_channels": 402}` |
| cooking:llm:2026-11-23T08:34:44Z:5 | refuted | Cooking's strong baseline belongs to incumbents. Even with 120 or more channels audited, replicable new channels stay at 8 or fewer, meaning newcomers rarely break in. | `{"replicable_new_channels": 21, "audited_channels": 402}` |
| cozy_life:llm:2026-12-05T17:25:40Z:1 | refuted | Cozy life's 0.20 base hit rate will not hold. With 600 or more baseline videos, including Chinese and Japanese slow-living uploads, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.1880794701986755, "base_videos": 755}` |
| drama_story:llm:2026-11-23T23:57:43Z:4 | refuted | Drama story's high hit rate is already attracting AI-assisted competitors. With 60 or more audited channels, at least 5 show AI signals, eroding the edge for a new AI channel. | `{"ai_signal_channels": 4, "audited_channels": 467}` |
| drama_story:llm:2026-11-25T18:50:32Z:3 | refuted | Drama story's hits are winner-take-most. With 100 or more hit channels sampled, the top-3 share rises to 0.55 or above, eroding the room for a new channel. | `{"top3_share": 0.1701180581239215, "channels_with_hits": 512}` |
| drama_story:llm:2026-11-25T21:45:41Z:3 | refuted | Drama story's 0.80 replicable rate is inflated by a small audit (61 channels). With 100 or more audited channels, the replicable rate falls to 0.65 or below, meaning many hit channels are one-off viral successes. | `{"replicable_rate": 0.6659528907922913, "audited_channels": 467}` |
| economics:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 53}` |
| economics:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 25}` |
| gaming_lore:llm:2026-11-24T19:33:10Z:4 | refuted | Gaming lore's replicable success belongs to incumbents. Even with 100 or more audited channels, replicable new channels stay at 10 or fewer. | `{"replicable_new_channels": 22, "audited_channels": 257}` |
| grooming_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08490566037735849, "base_channels": 106}` |
| grooming_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 9}` |
| history:llm:2026-11-24T22:30:39Z:1 | refuted | History's 56 replicable new channels hide weak typical economics. With 400 or more baseline videos, the baseline median stays at or below 600 views, so a typical new history upload does not monetise. | `{"base_median": 1053, "base_videos": 819}` |
| history:llm:2026-11-25T21:45:41Z:5 | refuted | History's 66 replicable new channels are survivors of a crowded field. With 450 or more baseline channels, the channel-level hit rate falls to 0.12 or below. | `{"base_channel_hit_rate": 0.19167904903417535, "base_channels": 673}` |
| history:llm:2026-11-26T18:36:22Z:3 | refuted | History's 0.20 base hit rate is inflated by popular-topic queries. With 550 or more baseline videos, including obscure-topic and non-English queries, it falls to 0.12 or below. | `{"base_hit_rate": 0.17704517704517705, "base_videos": 819}` |
| history:llm:2026-11-27T21:22:32Z:4 | refuted | History's 259 replicable channels overstate repeatability. With 550 or more audited channels, including Spanish and obscure-topic queries, the replicable rate falls to 0.45 or below, down from 0.58. That would mean many history hits are one-offs. | `{"replicable_rate": 0.5979202772963604, "audited_channels": 577}` |
| history:llm:2026-12-05T17:25:40Z:3 | refuted | History looks fragmented, but its demand is actually concentrated. With 600 or more hit channels sampled, the top-3 share rises to 0.35 or above, leaving less room for a new channel. | `{"top3_share": 0.2136919111903984, "channels_with_hits": 630}` |
| horror_mystery:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0962962962962963, "base_channels": 135}` |
| horror_mystery:llm:2026-11-22T09:49:53Z:4 | refuted | Horror/mystery is a refuted niche for newcomers: even with a larger baseline, the hit rate stays at or below 6%, despite a 0.72 replicable rate among hit channels. | `{"base_hit_rate": 0.08666666666666667, "base_videos": 150}` |
| kids_edu:llm:2026-11-24T19:33:10Z:5 | refuted | Kids education's huge medians belong to incumbents. With 50 or more audited channels, replicable small channels stay at 2 or fewer, making it a closed market. | `{"replicable_small_channels": 13, "audited_channels": 90}` |
| kids_edu:llm:2026-12-05T17:25:40Z:5 | refuted | Kids education's huge medians belong to incumbents. With 90 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 10, "audited_channels": 90}` |
| language_learning:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06666666666666667, "base_channels": 45}` |
| language_learning:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.634852844829399, "channels_with_hits": 124}` |
| maps_geo:llm:2026-11-22T16:20:55Z:5 | refuted | Maps/geo hits are concentrated among a few incumbents. With a broader hit-channel sample, the top-3 share rises to 0.55 or more. | `{"top3_share": 0.24989506461428515, "channels_with_hits": 235}` |
| mens_sexual_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0525, "base_channels": 400}` |
| midlife_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08823529411764706, "base_channels": 68}` |
| midlife_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 10}` |
| midlife_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.8943924720455987, "channels_with_hits": 10}` |
| personal_finance:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.021739130434782608, "base_channels": 46}` |
| personal_finance:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 37}` |
| philosophy:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 15}` |
| philosophy:repl | refuted | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.2, "audited_channels": 15}` |
| psychology:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05865102639296188, "base_channels": 341}` |
| relationships_dating:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08074534161490683, "base_channels": 322}` |
| relaxing_visual:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 14}` |
| relaxing_visual:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7704287344726417, "channels_with_hits": 14}` |
| scifi_story:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09433962264150944, "base_channels": 106}` |
| sex_trivia_edu:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05730659025787966, "base_channels": 349}` |
| side_income:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.019230769230769232, "base_channels": 52}` |
| sleep_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05263157894736842, "base_channels": 114}` |
| sleep_health:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.686123478226659, "channels_with_hits": 40}` |
| space:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07911392405063292, "base_channels": 316}` |
| sports_story:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 17}` |
| tech_explain:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 41}` |
| travel_culture:llm:2026-11-23T23:57:43Z:2 | refuted | Travel/culture looks open (23 replicable small channels), but demand is actually concentrated. With 70 or more hit channels sampled, the top-3 share stays at 0.50 or above. | `{"top3_share": 0.4373313086567662, "channels_with_hits": 119}` |
| trivia:llm:2026-11-22T16:20:55Z:2 | refuted | Japanese trivia's 17 replicable small channels do not generalize. The channel-level baseline hit rate is 10% or less when sampled broadly. | `{"base_channel_hit_rate": 0.4382716049382716, "base_channels": 486}` |
| trivia:llm:2026-11-26T21:38:51Z:2 | refuted | Japanese trivia's 0.25 channel-level baseline hit rate (142 channels) is inflated by popular 雑学 queries. With 220 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.4382716049382716, "base_channels": 486}` |
| trivia:llm:2026-11-27T18:23:43Z:4 | refuted | Trivia's 0.30 channel-level baseline hit rate is inflated by popular Japanese 雑学 queries. With 260 or more baseline channels, including English and Hindi fact channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.4382716049382716, "base_channels": 486}` |
| trivia:llm:2026-11-27T21:22:32Z:1 | refuted | Trivia's 0.26 video-level base hit rate (248 videos) is inflated by popular Japanese 雑学 queries. With 350 or more baseline videos, including Hindi and English fact content, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.4006677796327212, "base_videos": 599}` |
| trivia:llm:2026-12-05T17:25:40Z:0 | refuted | Trivia's 0.42 base hit rate comes from popular Japanese 雑学 queries. With 500 or more baseline videos, including Hindi and English fact uploads, the base hit rate falls to 0.25 or below, so typical trivia uploads rarely hit. | `{"base_hit_rate": 0.4006677796327212, "base_videos": 599}` |
| true_crime:llm:2026-11-22T19:44:52Z:1 | refuted | True crime's 0.94 replicable rate belongs to incumbents. Even with a larger audit, 3 or fewer replicable channels are new, so a new AI-assisted channel faces a closed market. | `{"replicable_new_channels": 9, "audited_channels": 122}` |
| ai_film:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 57, "audited_channels": 274}` |
| ai_film:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18424651953428675, "channels_with_hits": 287}` |
| ai_film:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.48905109489051096, "audited_channels": 274}` |
| ai_news_tools:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19148936170212766, "base_channels": 47}` |
| ai_news_tools:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4882373530999444, "channels_with_hits": 104}` |
| ai_news_tools:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5408163265306123, "audited_channels": 98}` |
| asmr_process:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 27}` |
| asmr_process:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.37037037037037035, "audited_channels": 27}` |
| asset_building:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20260223048327136, "base_channels": 538}` |
| asset_building:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 30, "audited_channels": 249}` |
| asset_building:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18898597662980712, "channels_with_hits": 273}` |
| asset_building:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6746987951807228, "audited_channels": 249}` |
| aviation_military:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 27, "audited_channels": 238}` |
| aviation_military:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1653077645834145, "channels_with_hits": 281}` |
| aviation_military:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.47478991596638653, "audited_channels": 238}` |
| biology_nature:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.16989247311827957, "base_channels": 465}` |
| biology_nature:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 26, "audited_channels": 126}` |
| biology_nature:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.22816925816984207, "channels_with_hits": 134}` |
| biology_nature:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.49206349206349204, "audited_channels": 126}` |
| cars_machines:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 35}` |
| cars_machines:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.45259455372726526, "channels_with_hits": 37}` |
| cars_machines:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.45714285714285713, "audited_channels": 35}` |
| comparison_data:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 74}` |
| comparison_data:llm:2026-11-22T19:44:52Z:3 | supported | Comparison/data videos are winner-take-most. With 60 or more hit channels sampled, the top-3 share stays at 0.70 or above, despite 16 replicable small channels. | `{"top3_share": 0.7920638293909589, "channels_with_hits": 78}` |
| comparison_data:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.44594594594594594, "audited_channels": 74}` |
| cooking:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.3958333333333333, "base_channels": 48}` |
| cooking:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 21, "audited_channels": 402}` |
| cooking:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.14976903087584387, "channels_with_hits": 422}` |
| cooking:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7412935323383084, "audited_channels": 402}` |
| cozy_life:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19435215946843853, "base_channels": 602}` |
| cozy_life:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 49, "audited_channels": 256}` |
| cozy_life:llm:2026-11-22T09:49:53Z:2 | supported | Cozy life's channel-level baseline hit rate stays at or above 0.18 when the baseline is expanded beyond about 100 channels. A drop would mean the 24 replicable new channels are outliers. | `{"base_channel_hit_rate": 0.19435215946843853, "base_channels": 602}` |
| cozy_life:llm:2026-11-22T16:20:55Z:4 | supported | Cozy life's typical views are too low to monetize. The baseline median stays at or below 5,000 views once the sample is expanded. | `{"base_median": 1441, "base_videos": 755}` |
| cozy_life:llm:2026-11-23T08:34:44Z:2 | supported | Cozy life hits are frequent but small. With 250 or more baseline videos, the median view count stays at or below 2,000, too low to monetise an AI-assisted channel. | `{"base_median": 1441, "base_videos": 755}` |
| cozy_life:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1493784850310605, "channels_with_hits": 280}` |
| cozy_life:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6015625, "audited_channels": 256}` |
| de_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 22}` |
| de_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.42806961729267945, "channels_with_hits": 24}` |
| de_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5454545454545454, "audited_channels": 22}` |
| diy_craft:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20481927710843373, "base_channels": 83}` |
| diy_craft:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 141}` |
| diy_craft:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.21349133154038977, "channels_with_hits": 145}` |
| diy_craft:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.574468085106383, "audited_channels": 141}` |
| drama_story:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.40384615384615385, "base_channels": 104}` |
| drama_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 111, "audited_channels": 467}` |
| drama_story:llm:2026-11-22T09:49:53Z:1 | supported | Drama story's high baseline hit rate (0.46) is not driven by a few incumbents: with a larger audit, at least 10 replicable channels are new channels. | `{"replicable_new_channels": 111, "audited_channels": 467}` |
| drama_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1701180581239215, "channels_with_hits": 512}` |
| drama_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6659528907922913, "audited_channels": 467}` |
| economics:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.40928640436502667, "channels_with_hits": 31}` |
| economics:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.56, "audited_channels": 25}` |
| fr_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 59}` |
| fr_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.32886062793449944, "channels_with_hits": 66}` |
| fr_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6779661016949152, "audited_channels": 59}` |
| gaming_lore:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 22, "audited_channels": 257}` |
| gaming_lore:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1872581451240339, "channels_with_hits": 278}` |
| gaming_lore:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6926070038910506, "audited_channels": 257}` |
| grooming_men:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5920770813941643, "channels_with_hits": 9}` |
| grooming_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4444444444444444, "audited_channels": 9}` |
| health_body:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 60}` |
| health_body:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4398276655484809, "channels_with_hits": 64}` |
| health_body:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4, "audited_channels": 60}` |
| history:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19167904903417535, "base_channels": 673}` |
| history:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 97, "audited_channels": 577}` |
| history:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2136919111903984, "channels_with_hits": 630}` |
| history:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5979202772963604, "audited_channels": 577}` |
| horror_mystery:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 33, "audited_channels": 213}` |
| horror_mystery:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3806250353501197, "channels_with_hits": 233}` |
| horror_mystery:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.596244131455399, "audited_channels": 213}` |
| indonesia_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 101, "audited_channels": 507}` |
| indonesia_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.13578216882704258, "channels_with_hits": 562}` |
| indonesia_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6982248520710059, "audited_channels": 507}` |
| infrastructure:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.12307692307692308, "base_channels": 65}` |
| infrastructure:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 62}` |
| infrastructure:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.35451328662740916, "channels_with_hits": 69}` |
| infrastructure:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3709677419354839, "audited_channels": 62}` |
| kids_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 90}` |
| kids_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.38965112528321777, "channels_with_hits": 96}` |
| kids_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.8, "audited_channels": 90}` |
| korea_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 48}` |
| korea_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5042459947927735, "channels_with_hits": 50}` |
| korea_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3125, "audited_channels": 48}` |
| language_learning:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 19, "audited_channels": 116}` |
| language_learning:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.49137931034482757, "audited_channels": 116}` |
| maps_geo:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 40, "audited_channels": 194}` |
| maps_geo:llm:2026-11-22T09:49:53Z:5 | supported | Maps/geo demand is not concentrated: with more hit channels sampled, the top-3 share stays at or below 0.45. | `{"top3_share": 0.24989506461428515, "channels_with_hits": 235}` |
| maps_geo:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.24989506461428515, "channels_with_hits": 235}` |
| maps_geo:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6855670103092784, "audited_channels": 194}` |
| math_logic:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.225, "base_channels": 40}` |
| math_logic:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 53}` |
| math_logic:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3634942116649666, "channels_with_hits": 75}` |
| math_logic:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5471698113207547, "audited_channels": 53}` |
| mens_sexual_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 107}` |
| mens_sexual_health:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.29286037453710095, "channels_with_hits": 129}` |
| mens_sexual_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4672897196261682, "audited_channels": 107}` |
| midlife_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 10}` |
| personal_finance:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3622311133021375, "channels_with_hits": 41}` |
| personal_finance:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5405405405405406, "audited_channels": 37}` |
| philosophy:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.49622651127093526, "channels_with_hits": 16}` |
| psychology:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 56}` |
| psychology:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4274291174781616, "channels_with_hits": 59}` |
| psychology:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.42857142857142855, "audited_channels": 56}` |
| relationships_dating:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 52}` |
| relationships_dating:llm:2026-11-24T08:17:19Z:4 | supported | Relationships/dating's 0.30 channel-level hit rate, measured on 60 channels, is inflated. With 100 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.08074534161490683, "base_channels": 322}` |
| relationships_dating:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.26979220284037275, "channels_with_hits": 62}` |
| relationships_dating:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3076923076923077, "audited_channels": 52}` |
| relaxing_visual:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.35714285714285715, "audited_channels": 14}` |
| religion_myth:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 20, "audited_channels": 146}` |
| religion_myth:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.36680108508670867, "channels_with_hits": 151}` |
| religion_myth:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5342465753424658, "audited_channels": 146}` |
| science:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.10405643738977072, "base_channels": 567}` |
| science:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 15, "audited_channels": 132}` |
| science:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.36038033913097384, "channels_with_hits": 141}` |
| science:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4166666666666667, "audited_channels": 132}` |
| scifi_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 33, "audited_channels": 165}` |
| scifi_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3033378829160005, "channels_with_hits": 169}` |
| scifi_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.42424242424242425, "audited_channels": 165}` |
| sex_trivia_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 84}` |
| sex_trivia_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3089132772737209, "channels_with_hits": 101}` |
| sex_trivia_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.36904761904761907, "audited_channels": 84}` |
| sleep_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 27}` |
| sleep_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5555555555555556, "audited_channels": 27}` |
| space:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 70}` |
| space:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3406676306912897, "channels_with_hits": 72}` |
| space:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6, "audited_channels": 70}` |
| sports_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5844256652638332, "channels_with_hits": 19}` |
| sports_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7058823529411765, "audited_channels": 17}` |
| tech_explain:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 78}` |
| tech_explain:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2704483548192844, "channels_with_hits": 83}` |
| tech_explain:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5897435897435898, "audited_channels": 78}` |
| travel_culture:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 103}` |
| travel_culture:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4373313086567662, "channels_with_hits": 119}` |
| travel_culture:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6213592233009708, "audited_channels": 103}` |
| trivia:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.4382716049382716, "base_channels": 486}` |
| trivia:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 39, "audited_channels": 343}` |
| trivia:llm:2026-11-22T09:49:53Z:3 | supported | Japanese trivia's low concentration and 17 replicable small channels translate into a baseline hit rate of at least 10%. Otherwise, hits are rare among typical uploaders. | `{"base_hit_rate": 0.4006677796327212, "base_videos": 599}` |
| trivia:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16329481199591678, "channels_with_hits": 378}` |
| trivia:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6355685131195336, "audited_channels": 343}` |
| true_crime:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 122}` |
| true_crime:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1892863102300034, "channels_with_hits": 168}` |
| true_crime:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7131147540983607, "audited_channels": 122}` |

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

`{"error": "BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011ChwKV2wihntpFt6c2rqsB, path: /v1/messages, type: invalid_request_error)')"}`

## 直近エラー

- 2026-12-12T05:58:48Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011ChwKV2wihntpFt6c2rqsB, path: /v1/messa
- 2026-12-12T01:44:40Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Chvz72EUt9azWKvpaneEP, path: /v1/messa
- 2026-12-12T01:42:50Z `audit:UCdO-VBmT3zRDSdwt8hVxUvg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-12T01:40:03Z `audit:UCKllaGAK6s2U4fBCo3AADVg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-12T01:38:16Z `audit:UCmWjJrPnN3-9Kby3TNQ8Rcg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-11T05:58:51Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011ChuRgJUcGQGaGDQuUYr8C, path: /v1/messa
- 2026-12-11T01:48:09Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Chu6ZVJL8MVhNpr3DVxHT, path: /v1/messa
- 2026-12-11T01:41:58Z `audit:UC51dm4aNYPINzz_rFJoDoBg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-10T03:14:30Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011ChsKLV74kEdCtyXdmscGR, path: /v1/messa
- 2026-12-09T23:40:32Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Chs32B7DqafRhXHtUr3Cn, path: /v1/messa
