# YouTube市場調査レポート
生成: 2026-12-05T20:37:00Z (UTC) / 対象: 公開90日以内・50,000再生以上・音楽除外

## 重要な変化

- **gaming_lore:llm:2026-12-05T20:37:00Z:0**: untested → **insufficient_data** — Gaming lore's 134 replicable hit channels (56 small) may be survivors. With 60 or more baseline videos from neutral English and Japanese lore queries, the base hit rate is 0.08 or below. `{"base_hit_rate": null, "base_videos": 0}`
- **true_crime:llm:2026-12-05T20:37:00Z:1**: untested → **insufficient_data** — True crime's 0.72 replicable rate and roughly 243k long-form hit median belong to incumbents. Only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. `{"base_hit_rate": null, "base_videos": 0}`
- **cooking:llm:2026-12-05T20:37:00Z:2**: untested → **insufficient_data** — Cooking's 0.39 base hit rate rests on only 49 incumbent-tilted videos. With 150 or more baseline videos from generic recipe queries in Japanese and English, it falls to 0.20 or below. `{"base_hit_rate": 0.3877551020408163, "base_videos": 49}`
- **drama_story:llm:2026-12-05T20:37:00Z:3**: untested → **insufficient_data** — Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. Adding neutral Spanish and Japanese narration queries to reach 180 or more baseline channels pushes it to 0.25 or below. `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}`
- **kids_edu:llm:2026-12-05T20:37:00Z:4**: untested → **insufficient_data** — Kids education's huge medians (about 220k long-form) belong to a few incumbents. Only 8 of its replicable channels are new. In a random baseline of 60 or more recent uploads, the base hit rate is 0.10 or below. `{"base_hit_rate": null, "base_videos": 0}`
- **indonesia_misc:llm:2026-12-05T20:37:00Z:5**: untested → **insufficient_data** — Indonesian content's large hit-channel medians (about 77k long-form, 87k short) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. `{"base_median": null, "base_videos": 0}`

## 累計カウント

| 指標 | 値 |
|---|---|
| 調査テーマ数 | 349 |
| 稼働中テーマ | 349 |
| 停止テーマ(低収穫) | 0 |
| 検索実行回数 | 501 |
| 検索結果(延べ) | 22,471 |
| 重複排除件数(延べ) | 5,945 |
| 動画(ユニーク) | 373,597 |
| 再生数スナップショット | 469,875 |
| 条件該当動画 | 157,502 |
| チャンネル(ユニーク) | 7,657 |
| 監査済み(確認済み)チャンネル | 4,880 |
| 未監査(未確認)ヒットチャンネル | 454 |
| APIクォータ消費累計 | 85,970 |
| 記録エラー累計 | 20 |

### 今回の実行

```
{
 "searches": 0,
 "search_results": 0,
 "new_videos": 0,
 "duplicate_videos": 0,
 "new_channels": 0,
 "channels_audited": 221,
 "audit_videos": 12819,
 "refreshed": 2500,
 "music_excluded": 0,
 "date_samples": 0,
 "date_sample_videos": 0,
 "errors": 0,
 "stopped_by": null,
 "units_this_run": 1001,
 "quota_remaining_today": 6,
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
| aga_hair | 1 | 1 | 4 | あと4チャンネル |
| grooming_men | 3 | 3 | 9 | 判定可能 |
| midlife_men | 3 | 3 | 10 | 判定可能 |
| philosophy | 1 | 1 | 10 | 判定可能 |
| relaxing_visual | 1 | 1 | 12 | 判定可能 |
| sports_story | 1 | 1 | 15 | 判定可能 |
| asmr_process | 1 | 1 | 16 | 判定可能 |
| de_misc | 1 | 1 | 16 | 判定可能 |
| cars_machines | 1 | 1 | 22 | 判定可能 |
| economics | 3 | 3 | 23 | 判定可能 |
| sleep_health | 2 | 2 | 26 | 判定可能 |
| korea_misc | 1 | 1 | 31 | 判定可能 |
| personal_finance | 2 | 2 | 31 | 判定可能 |
| math_logic | 2 | 2 | 35 | 判定可能 |
| health_body | 2 | 2 | 37 | 判定可能 |
| psychology | 2 | 2 | 43 | 判定可能 |
| relationships_dating | 6 | 6 | 44 | 判定可能 |
| fr_misc | 2 | 2 | 45 | 判定可能 |
| tech_explain | 3 | 3 | 52 | 判定可能 |
| infrastructure | 3 | 5 | 56 | 判定可能 |
| space | 2 | 2 | 57 | 判定可能 |
| comparison_data | 3 | 3 | 59 | 判定可能 |
| kids_edu | 5 | 3 | 60 | 判定可能 |
| ai_news_tools | 2 | 2 | 69 | 判定可能 |
| sex_trivia_edu | 12 | 12 | 71 | 判定可能 |
| mens_sexual_health | 8 | 8 | 81 | 判定可能 |
| travel_culture | 8 | 8 | 86 | 判定可能 |
| language_learning | 5 | 5 | 100 | 判定可能 |
| science | 5 | 5 | 100 | 判定可能 |
| true_crime | 9 | 9 | 101 | 判定可能 |
| biology_nature | 5 | 5 | 103 | 判定可能 |
| diy_craft | 4 | 4 | 112 | 判定可能 |
| religion_myth | 22 | 22 | 118 | 判定可能 |
| scifi_story | 5 | 5 | 119 | 判定可能 |
| maps_geo | 9 | 11 | 153 | 判定可能 |
| aviation_military | 8 | 8 | 169 | 判定可能 |
| horror_mystery | 8 | 8 | 173 | 判定可能 |
| cozy_life | 9 | 8 | 176 | 判定可能 |
| gaming_lore | 9 | 9 | 185 | 判定可能 |
| ai_film | 10 | 9 | 193 | 判定可能 |
| asset_building | 23 | 22 | 207 | 判定可能 |
| trivia | 17 | 16 | 245 | 判定可能 |
| cooking | 15 | 14 | 297 | 判定可能 |
| drama_story | 33 | 30 | 379 | 判定可能 |
| indonesia_misc | 23 | 23 | 405 | 判定可能 |
| history | 48 | 53 | 471 | 判定可能 |

## ジャンル別 (観測サンプル)

| ジャンル | ヒットch | 監査済 | 再現性ch | 再現率 | 新規ch再現 | 小規模ch再現 | 上位3占有 | 長尺中央値の中央値 | 週投稿中央値 | AIシグナルch | 新着標本ch | 新着標本で5万到達ch率 | 新着標本中央値 | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| indonesia_misc | 449 | 405 | 288 | 71% | 76 | 89 | 11% | 77,349 | 3.5 | 2 | 0 | — | — | {'id': 330, 'en': 79, 'hi': 17, 'ms': 5, 'zxx': 4} |
| history | 510 | 471 | 276 | 59% | 71 | 119 | 29% | 32,309 | 3.0 | 3 | 525 | 23% | 1,238 | {'en': 240, 'ja': 117, 'es': 78, 'pt': 34, 'hi': 28} |
| drama_story | 408 | 379 | 258 | 68% | 90 | 122 | 19% | 45,889 | 4.0 | 2 | 104 | 39% | 16,348 | {'en': 139, 'ja': 127, 'es': 71, 'hi': 28, 'pt': 20} |
| cooking | 305 | 297 | 217 | 73% | 17 | 44 | 18% | 61,832 | 3.3 | 1 | 48 | 40% | 28,993 | {'ja': 126, 'en': 108, 'id': 24, 'hi': 23, 'es': 13} |
| trivia | 267 | 245 | 161 | 66% | 25 | 72 | 20% | 49,054 | 3.5 | 1 | 298 | 48% | 12,391 | {'ja': 145, 'en': 81, 'hi': 16, 'es': 6, 'ko': 5} |
| asset_building | 227 | 207 | 144 | 70% | 25 | 65 | 20% | 78,840 | 3.0 | 1 | 369 | 22% | 1,554 | {'ja': 209, 'en': 5, 'de': 4, 'id': 3, 'zxx': 2} |
| gaming_lore | 198 | 185 | 134 | 72% | 16 | 56 | 23% | 81,537 | 2.6 | 0 | 0 | — | — | {'en': 93, 'ja': 83, 'es': 19, 'zxx': 1, 'pt': 1} |
| cozy_life | 190 | 176 | 112 | 64% | 41 | 41 | 19% | 47,936 | 2.3 | 2 | 406 | 20% | 1,898 | {'en': 124, 'zh': 32, 'hi': 13, 'ja': 8, 'zxx': 3} |
| maps_geo | 183 | 153 | 110 | 72% | 28 | 67 | 31% | 10,328 | 4.0 | 0 | 68 | 12% | 1,296 | {'en': 124, 'hi': 30, 'ja': 12, 'te': 3, 'ur': 3} |
| horror_mystery | 190 | 173 | 101 | 58% | 23 | 39 | 36% | 97,668 | 2.5 | 0 | 135 | 10% | 318.0 | {'en': 84, 'ja': 52, 'hi': 39, 'te': 3, 'bn': 3} |
| ai_film | 198 | 193 | 100 | 52% | 39 | 59 | 20% | 60,267 | 1.5 | 67 | 82 | 21% | 1,340 | {'en': 117, 'ja': 47, 'hi': 17, 'id': 2, 'zxx': 2} |
| aviation_military | 199 | 169 | 91 | 54% | 21 | 39 | 17% | 44,780 | 2.5 | 2 | 0 | — | — | {'en': 145, 'hi': 28, 'es': 11, 'id': 4, 'ar': 4} |
| true_crime | 140 | 101 | 73 | 72% | 7 | 10 | 21% | 242,985 | 2.2 | 1 | 0 | — | — | {'en': 113, 'hi': 10, 'es': 4, 'fr': 3, 'fil': 2} |
| religion_myth | 121 | 118 | 68 | 58% | 18 | 32 | 43% | 51,608 | 2.6 | 1 | 0 | — | — | {'ja': 50, 'en': 43, 'hi': 15, 'es': 6, 'bn': 3} |
| diy_craft | 115 | 112 | 62 | 55% | 13 | 19 | 24% | 48,231 | 2.2 | 1 | 83 | 20% | 941 | {'en': 106, 'hi': 7, 'vi': 1, 'zxx': 1} |
| science | 104 | 100 | 53 | 53% | 13 | 14 | 42% | 13,194 | 3.5 | 0 | 369 | 11% | 956.0 | {'en': 57, 'hi': 29, 'ja': 13, 'ml': 1, 'ta': 1} |
| travel_culture | 95 | 86 | 52 | 60% | 18 | 37 | 47% | 24,634 | 3.0 | 1 | 0 | — | — | {'ja': 63, 'en': 23, 'de': 2, 'zxx': 2, 'da': 1} |
| biology_nature | 111 | 103 | 49 | 48% | 22 | 36 | 28% | 12,597 | 4.4 | 1 | 329 | 14% | 1,042 | {'en': 54, 'ja': 40, 'hi': 8, 'zh': 4, 'bn': 2} |
| scifi_story | 121 | 119 | 47 | 39% | 23 | 24 | 46% | 15,976 | 3.2 | 13 | 106 | 9% | 328 | {'en': 109, 'hi': 6, 'ja': 2, 'ta': 2, 'ur': 1} |
| kids_edu | 62 | 60 | 46 | 77% | 8 | 9 | 44% | 220,592 | 3.6 | 0 | 0 | — | — | {'en': 54, 'hi': 5, 'ar': 2, 'zxx': 1} |
| language_learning | 107 | 100 | 44 | 44% | 16 | 16 | 64% | 20,041 | 3.4 | 1 | 45 | 7% | 802.5 | {'en': 73, 'ja': 21, 'hi': 5, 'zxx': 2, 'ar': 2} |
| ai_news_tools | 73 | 69 | 40 | 58% | 1 | 9 | 59% | 58,372 | 2.5 | 12 | 47 | 19% | 1,084 | {'en': 32, 'ja': 29, 'hi': 9, 'ta': 2, 'te': 1} |
| mens_sexual_health | 95 | 81 | 38 | 47% | 3 | 8 | 34% | 47,654 | 3.9 | 0 | 228 | 4% | 307 | {'en': 56, 'hi': 12, 'ja': 11, 'ur': 3, 'pt': 3} |
| space | 58 | 57 | 33 | 58% | 4 | 15 | 38% | 56,403 | 2.3 | 2 | 202 | 7% | 1,020 | {'en': 30, 'ja': 21, 'hi': 6, 'zxx': 1} |
| comparison_data | 62 | 59 | 33 | 56% | 10 | 21 | 78% | 31,574 | 1.5 | 0 | 0 | — | — | {'en': 61, 'zxx': 1} |
| fr_misc | 50 | 45 | 33 | 73% | 6 | 11 | 35% | 86,318 | 2.3 | 0 | 0 | — | — | {'fr': 40, 'en': 9, 'ur': 1} |
| sex_trivia_edu | 83 | 71 | 29 | 41% | 8 | 9 | 34% | 17,694 | 3.3 | 1 | 252 | 6% | 702.5 | {'en': 31, 'ja': 23, 'hi': 13, 'zh': 4, 'ta': 2} |
| tech_explain | 55 | 52 | 25 | 48% | 6 | 14 | 46% | 7,143 | 4.0 | 2 | 41 | 7% | 110.5 | {'en': 44, 'hi': 4, 'ta': 1, 'de': 1, 'te': 1} |
| infrastructure | 61 | 56 | 24 | 43% | 8 | 11 | 33% | 11,413 | 3.3 | 0 | 65 | 12% | 1,527 | {'en': 40, 'hi': 11, 'ja': 5, 'bn': 2, 'te': 2} |
| psychology | 45 | 43 | 18 | 42% | 5 | 3 | 57% | 42,785 | 3.7 | 0 | 233 | 6% | 453.0 | {'en': 28, 'ja': 14, 'hi': 2, 'zxx': 1} |
| math_logic | 49 | 35 | 16 | 46% | 1 | 2 | 48% | 8,310 | 5.3 | 1 | 40 | 22% | 1,694 | {'en': 26, 'hi': 22, 'zxx': 1} |
| health_body | 41 | 37 | 16 | 43% | 6 | 9 | 47% | 6,714 | 4.3 | 0 | 0 | — | — | {'en': 26, 'ja': 13, 'tr': 1, 'hi': 1} |
| relationships_dating | 51 | 44 | 15 | 34% | 9 | 10 | 32% | 12,621 | 3.6 | 0 | 211 | 12% | 492.5 | {'ja': 26, 'en': 21, 'hi': 3, 'ur': 1} |
| sleep_health | 34 | 26 | 15 | 58% | 2 | 9 | 69% | 33,214 | 3.8 | 0 | 91 | 3% | 257 | {'ja': 32, 'zh': 1, 'en': 1} |
| personal_finance | 35 | 31 | 15 | 48% | 0 | 0 | 41% | 57,037 | 3.7 | 0 | 46 | 2% | 181.5 | {'en': 19, 'hi': 11, 'ta': 2, 'te': 2, 'ml': 1} |
| economics | 28 | 23 | 13 | 57% | 1 | 3 | 42% | 102,110 | 2.4 | 1 | 53 | 6% | 86 | {'ja': 21, 'en': 5, 'hi': 2} |
| cars_machines | 24 | 22 | 12 | 55% | 6 | 7 | 59% | 659.0 | 4.4 | 0 | 0 | — | — | {'en': 24} |
| sports_story | 17 | 15 | 11 | 73% | 1 | 4 | 57% | 96,640 | 5.6 | 0 | 0 | — | — | {'en': 14, 'de': 1, 'hi': 1, 'ur': 1} |
| de_misc | 19 | 16 | 9 | 56% | 1 | 3 | 53% | 52,192 | 3.7 | 0 | 0 | — | — | {'de': 17, 'en': 1, 'hi': 1} |
| korea_misc | 33 | 31 | 9 | 29% | 3 | 5 | 61% | 16,324 | 2.9 | 0 | 0 | — | — | {'ko': 32, 'en': 1} |
| asmr_process | 19 | 16 | 5 | 31% | 1 | 1 | 81% | 1,252 | 4.4 | 0 | 0 | — | — | {'en': 18, 'gu': 1} |
| midlife_men | 10 | 10 | 5 | 50% | 0 | 2 | 81% | 46,012 | 1.2 | 0 | 60 | 8% | 1,301 | {'ja': 10} |
| grooming_men | 9 | 9 | 4 | 44% | 0 | 2 | 61% | 49,510 | 4.1 | 0 | 87 | 8% | 704 | {'ja': 4, 'es': 3, 'en': 2} |
| aga_hair | 5 | 4 | 3 | 75% | 0 | 0 | 98% | 76,561 | 2.8 | 0 | 31 | 6% | 355 | {'ja': 5} |
| relaxing_visual | 12 | 12 | 3 | 25% | 0 | 1 | 76% | 15,798 | 2.0 | 0 | 0 | — | — | {'en': 12} |
| side_income | 3 | 3 | 1 | 33% | 0 | 0 | 100% | 43,695 | 0.3 | 0 | 41 | 2% | 322 | {'ja': 3} |
| philosophy | 12 | 10 | 1 | 10% | 0 | 1 | 70% | 1,084 | 2.5 | 0 | 0 | — | — | {'en': 12} |

再現性の定義: 監査済み・成熟投稿(公開14日以上)5本以上・中央値20,000以上・50,000以上割合30%以上
新着標本: 検索の25%を新着順(公開14〜60日)に充て、伸びなかった投稿も含む典型的な成果を観測(人気順検索だけでは成功例しか見えないため)。

## 再現性のある新興・小規模チャンネル (監査済み)

| チャンネル | ジャンル | 登録者(現在) | 開設日数 | 90日投稿 | 週投稿 | 長尺中央値 | Shorts中央値 | 5万以上割合 | 中央値再生/日 | AIシグナル | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Kota Kotak](https://www.youtube.com/channel/UCWxochcS6ZbW6_txXXzy9mg) | indonesia_misc | 88,200 | 4,712 | 43 | 3.3 | — | — | 100% | 293,386 | 0% | id |
| [OXPRESS](https://www.youtube.com/channel/UCbYbjEHqUII2-QTG-bboOpg) | trivia | 140,000 | 98.9 | 32 | 2.5 | 617.0 | 10,492,661 | 89% | 151,847 | 0% | en |
| [Custki](https://www.youtube.com/channel/UCieWWOnmFlS6HGIz9vz0fOg) | drama_story | 1,060,000 | 239.5 | 136 | 10.6 | 591,546 | — | 100% | 149,473 | 0% | pt |
| [Lorong Sebelas](https://www.youtube.com/channel/UCx5Q6iW9esj4HUOfrD8u32A) | indonesia_misc | 96,600 | 32.3 | 33 | 7.2 | 136,552 | — | 100% | 119,013 | 0% | en |
| [Farming Friends ](https://www.youtube.com/channel/UCHSCFGxhRWbiEK_Z2NatwrQ) | history | 477,000 | 264.3 | 13 | 1.0 | — | 5,279,518 | 100% | 100,994 | 0% | en |
| [Joaquin](https://www.youtube.com/channel/UCghCDxrKdIemWrVXYqRqNSA) | trivia | 25,600 | 1,876 | 29 | 2.3 | — | 261,270 | 91% | 84,149 | 0% | en |
| [Itik Films](https://www.youtube.com/channel/UCvsf_fhzRRhyV4e6lWeTgAA) | indonesia_misc | 91,600 | 578.1 | 42 | 3.3 | — | 94,265 | 100% | 78,596 | 0% | id |
| [Cine Drop ](https://www.youtube.com/channel/UC4SxGZTAzPFbllLRL5ANrzw) | ai_film | 170,000 | 201.4 | 8 | 0.6 | 2,076,380 | — | 100% | 66,766 | 12% | en |
| [duly](https://www.youtube.com/channel/UC4vPEeVdWnA4Al_qqP3P3zg) | trivia | 86,700 | 409.3 | 10 | 0.8 | — | 3,232,336 | 100% | 63,378 | 0% | ja |
| [𝐏𝐀𝐑𝐈𝐁𝐇𝐑𝐀𝐌𝐀𝐍
](https://www.youtube.com/channel/UC3FBVOptsNFzWvGQUJPiFGQ) | history | 46,300 | 68.3 | 10 | 1.0 | — | 48,651 | 78% | 63,292 | 0% | en |
| [ちゃまはし【アニメ・声優】](https://www.youtube.com/channel/UCM_9oMuHmuJY2l6hzJcvwvw) | drama_story | 80,200 | 699.5 | 10 | 0.8 | — | 2,377,240 | 100% | 61,613 | 0% | ja |
| [Anant Gatha](https://www.youtube.com/channel/UCs4f9NfsDd0RLwzu9Of0hYA) | ai_film | 65,400 | 267.1 | 5 | 0.4 | 3,104,936 | — | 100% | 59,803 | 0% | hi |
| [konon](https://www.youtube.com/channel/UChlXXJxfcdo5CEg77T-miFw) | indonesia_misc | 101,000 | 32.3 | 76 | 16.5 | 84,237 | — | 98% | 58,163 | 0% | id |
| [Milyty](https://www.youtube.com/channel/UC4KFqHylsvG4heP9L8YUbFQ) | indonesia_misc | 45,700 | 4,003 | 9 | 0.7 | — | — | 100% | 55,534 | 0% | id |
| [weme size](https://www.youtube.com/channel/UCNk2Oar1rRo_FDJfCsy_N8Q) | comparison_data | 7,830 | 616.7 | 7 | 0.5 | 11,278 | 1,323,040 | 71% | 52,439 | 0% | en |
| [War From Above](https://www.youtube.com/channel/UC8fHc_-udAcgXP03OaWmxAw) | history | 11,400 | 31.9 | 9 | 2.0 | — | 815,992 | 83% | 52,118 | 0% | en |
| [MapLore](https://www.youtube.com/channel/UC6SMANr0NH7I8wsHGkF-oKw) | aviation_military | 103,000 | 240.2 | 13 | 1.0 | 20,962 | — | 92% | 42,932 | 0% | en |
| [Verzen](https://www.youtube.com/channel/UCaLi86B4gWe0f_eoQJtf9Bg) | gaming_lore | 59,700 | 329.0 | 180 | 14.0 | — | 1,128,197 | 95% | 38,477 | 0% | en |
| [manishpedia](https://www.youtube.com/channel/UCvg9dw7JbzQJ34pFQPRbEEg) | history | 223,000 | 176.2 | 28 | 2.2 | — | — | 100% | 37,737 | 0% | en |
| [DSP WCNM](https://www.youtube.com/channel/UCPEli8cAabN8Y9dpNMSsURA) | scifi_story | 954,000 | 337.3 | 40 | 3.1 | — | — | 97% | 37,001 | 0% | en |
| [pio the platypus](https://www.youtube.com/channel/UC9WD7bBsWR1r6qwiazpNw3g) | indonesia_misc | 560,000 | 326.6 | 77 | 6.0 | — | 1,688,128 | 100% | 36,699 | 0% | en |
| [Neural Pictures](https://www.youtube.com/channel/UCS97ctTfb7CxQvUGCAfbu2g) | ai_film | 44,200 | 666.2 | 11 | 0.9 | 885,344 | — | 100% | 36,565 | 9% | en |
| [じんわり劇場](https://www.youtube.com/channel/UCFncJjz2MDCCbBgm-uaZVlA) | drama_story | 72,400 | 134.6 | 30 | 2.3 | 2,944 | 91,767 | 97% | 36,094 | 3% | ja |
| [Glowey / جلوي](https://www.youtube.com/channel/UCxPfD5eFKqZAC2mTxB5eDCA) | horror_mystery | 253,000 | 340.2 | 160 | 12.4 | — | 1,692,908 | 98% | 35,039 | 0% | ar |
| [Minecraft Khmer](https://www.youtube.com/channel/UC71XrQAOO-P6irNKjjaQKGA) | history | 61,200 | 500.3 | 11 | 0.9 | 1,466 | — | 78% | 34,780 | 0% | en |
| [BoNaNu Kids Show Indonesia](https://www.youtube.com/channel/UCIQPlMOqVdfGIdWwI6W-5BQ) | indonesia_misc | 16,500 | 68.6 | 13 | 1.3 | 1,203,134 | — | 100% | 34,587 | 0% | id |
| [Jadi Gini Ya](https://www.youtube.com/channel/UCW5KskJhq-fwtuRMHxW4shw) | indonesia_misc | 21,300 | 30.1 | 13 | 3.0 | — | — | 60% | 33,629 | 0% | id |
| [Arsip Konflik](https://www.youtube.com/channel/UC64vnGs6-2OpV00vRS-65_w) | indonesia_misc | 78,900 | 190.7 | 15 | 1.2 | — | — | 100% | 33,255 | 0% | id |
| [PurpleHat](https://www.youtube.com/channel/UCdifZWvFfOCVhrLSJuT0RkA) | drama_story | 839,000 | 162.1 | 163 | 12.7 | — | 6,395,376 | 100% | 33,171 | 0% | en |
| [SSK_EDIT](https://www.youtube.com/channel/UCQu_9dOMnyqcNgSl9Fddf6w) | indonesia_misc | 75,000 | 3,206 | 29 | 2.3 | — | — | 96% | 32,963 | 0% | en |
| [Upin & Ipin Indonesia](https://www.youtube.com/channel/UCWaLBLeUqzZGC8EmGVDkkUg) | indonesia_misc | 176,000 | 124.7 | 46 | 3.6 | 1,917,884 | — | 100% | 32,423 | 0% | ms |
| [Bang Bang Monkey Song](https://www.youtube.com/channel/UCH8VMfAr2k7R8xVpla10V0w) | kids_edu | 191,000 | 231.5 | 26 | 2.0 | 185,153 | — | 96% | 32,268 | 0% | en |
| [Why Guy](https://www.youtube.com/channel/UC5epkgKdOu7NolxXuj2yylQ) | aviation_military | 237,000 | 341.1 | 25 | 1.9 | — | 1,490,595 | 100% | 30,352 | 0% | en |
| [𝗨𝗻𝗸𝗻𝗼𝘄𝗻 𝗜𝘁𝗶𝗵𝗮𝗮𝘀](https://www.youtube.com/channel/UCLe1rvgvvNh-DbGM2y0ekEw) | history | 74,700 | 197.6 | 20 | 1.6 | 949,629 | — | 83% | 30,212 | 0% | hi |
| [RazoGames](https://www.youtube.com/channel/UCg_YbcTvBpnkHhoaHHOY4Pw) | true_crime | 5,810,000 | 200.9 | 28 | 2.2 | 1,482,929 | 3,467,400 | 100% | 29,248 | 0% | es |
| [World Ji Ke](https://www.youtube.com/channel/UCJHc62QVT61jSG07fjfswWg) | maps_geo | 90,600 | 210.4 | 16 | 1.2 | — | 1,170,998 | 100% | 27,851 | 0% | en |
| [FLIP STORIES ](https://www.youtube.com/channel/UC8TUdbEaEAJ7qgEaGms2WLA) | indonesia_misc | 147,000 | 135.4 | 73 | 5.7 | — | 332,433 | 91% | 27,754 | 0% | en |
| [Hidden Ops India](https://www.youtube.com/channel/UCRKosUcTVIsh5_-tQOynHSg) | ai_film | 118,000 | 259.2 | 10 | 0.8 | 1,247,981 | — | 100% | 27,670 | 0% | hi |
| [Born in Lore](https://www.youtube.com/channel/UCBV6H_ZzQHW8O1h7NoiaW_w) | gaming_lore | 50,800 | 38.8 | 10 | 1.8 | 877,270 | 21,852 | 78% | 26,202 | 0% | en |
| [Pointy](https://www.youtube.com/channel/UCELxG3jPs5m76TSU02qhBFg) | gaming_lore | 78,000 | 1,174 | 9 | 0.7 | — | — | 100% | 26,137 | 0% | en |

## 仮説一覧

| ID | 状態 | 内容 | 根拠 |
|---|---|---|---|
| aga_hair:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 4}` |
| aga_hair:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9776492749679534, "channels_with_hits": 5}` |
| aga_hair:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.75, "audited_channels": 4}` |
| ai_film:llm:2026-11-22T19:44:52Z:4 | insufficient_data | AI film is saturating as AI generation tools spread. With a baseline of 200 or more videos, the base hit rate drops to 10% or less, from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-11-23T08:34:44Z:1 | insufficient_data | AI film is saturating as generation tools spread. Once the baseline covers 150 or more channels, the channel-level hit rate falls to 0.10 or below, so the 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T20:18:13Z:5 | insufficient_data | AI film is saturating: with 150 or more baseline channels, the channel-level hit rate falls to 0.10 or lower. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T23:57:43Z:3 | insufficient_data | AI film is flooded with low-performing AI uploads. With 200 or more baseline videos, the baseline median falls to 800 views or fewer, so typical uploads do not monetise. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-24T08:17:19Z:5 | insufficient_data | AI film is saturating. With 150 or more baseline channels, the channel-level hit rate falls to 0.10 or below, so its 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-24T19:33:10Z:3 | insufficient_data | AI film's typical upload does not monetise. With 150 or more baseline videos, the baseline median falls to 800 views or fewer, down from about 1,340. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-25T18:50:32Z:5 | insufficient_data | AI film's replicability is fading as generation tools flood the space. With 200 or more channels audited, the replicable rate falls to 0.40 or below, down from 0.52. | `{"replicable_rate": 0.5181347150259067, "audited_channels": 193}` |
| ai_film:llm:2026-11-26T18:36:22Z:4 | insufficient_data | AI film is flooded with low-effort uploads. With 160 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,340, so typical AI film uploads do not monetise. | `{"base_median": 1340.5, "base_videos": 98}` |
| ai_film:llm:2026-11-26T21:38:51Z:5 | insufficient_data | AI film is flooding with generated uploads. With 180 or more baseline videos, including Japanese and Hindi AI short films, the base hit rate falls to 0.12 or below, down from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-11-27T21:22:32Z:3 | insufficient_data | AI film hits are shrinking as generation tools flood the space. With 260 or more hit channels sampled, the median long-form hit median falls to 30,000 views or below, down from about 67k. | `{"median_long_median": 60267.0, "channels_with_hits": 198}` |
| ai_film:llm:2026-12-05T17:25:40Z:2 | insufficient_data | AI film's replicability is eroding as generation tools spread. With 250 or more audited channels, the replicable rate falls to 0.45 or below, so most AI-film hits are one-offs. | `{"replicable_rate": 0.5181347150259067, "audited_channels": 193}` |
| asmr_process:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| asset_building:llm:2026-12-05T17:25:40Z:4 | insufficient_data | Japanese asset-building's 0.22 channel-level hit rate is driven by NISA-boom queries. With 450 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.22493224932249323, "base_channels": 369}` |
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
| cozy_life:llm:2026-12-05T17:25:40Z:1 | insufficient_data | Cozy life's 0.20 base hit rate will not hold. With 600 or more baseline videos, including Chinese and Japanese slow-living uploads, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.20042194092827004, "base_videos": 474}` |
| de_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| diy_craft:llm:2026-11-24T22:30:39Z:3 | insufficient_data | DIY/craft's 0.20 base hit rate is a small-sample artifact from 97 videos. With 180 or more baseline videos, it falls to 0.12 or below. | `{"base_hit_rate": 0.1958762886597938, "base_videos": 97}` |
| diy_craft:llm:2026-11-25T18:50:32Z:4 | insufficient_data | DIY/craft's typical upload performs weakly, even though 59 hit channels are replicable. With 180 or more baseline videos, the baseline median falls to 600 views or below. | `{"base_median": 941, "base_videos": 97}` |
| drama_story:llm:2026-11-22T16:20:55Z:3 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by the small sample (100 videos). With more baseline videos, the rate falls to 30% or less. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-22T19:44:52Z:2 | insufficient_data | Drama story's 0.49 channel-level hit rate comes from a small, hit-skewed baseline. With 120 or more baseline channels, it falls to 0.30 or below. | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
| drama_story:llm:2026-11-23T08:32:16Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate comes from a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-23T08:34:44Z:0 | insufficient_data | Drama story's 0.46 baseline hit rate is inflated by a small, hit-skewed sample. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, removing its status as the most accessible niche. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-23T20:18:13Z:1 | insufficient_data | Drama story's 0.46 base hit rate comes from a small, hit-skewed sample: with 200 or more baseline videos, it falls to 0.25 or lower. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-24T08:17:19Z:0 | insufficient_data | Drama story's 0.46 base hit rate comes from a small sample that skews toward hits. With 200 or more baseline videos, the base hit rate falls to 0.25 or below, refuting its status as the most accessible niche. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-24T19:33:10Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) is inflated by hit-skewed queries. With 150 or more baseline channels, it falls to 0.25 or below. | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
| drama_story:llm:2026-11-26T18:36:22Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not the most accessible niche. | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
| drama_story:llm:2026-11-26T21:38:51Z:0 | insufficient_data | Drama story's 0.39 base hit rate comes from 149 videos drawn by hit-skewed queries. Adding neutral Spanish and Portuguese narrated-story queries to reach 250 or more baseline videos pushes the base hit rate to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_hit_rate": 0.38513513513513514, "base_videos": 148}` |
| drama_story:llm:2026-11-27T18:23:43Z:0 | insufficient_data | Drama story's 0.39 channel-level hit rate comes from hit-skewed Japanese narration queries. With 180 or more baseline channels, it falls to 0.25 or below, so drama is not reliably accessible to a new channel. | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
| drama_story:llm:2026-11-27T21:22:32Z:0 | insufficient_data | Drama story's 16k baseline median comes from hit-skewed Japanese narration queries. With 250 or more baseline videos, including Spanish and Portuguese narrated stories, the baseline median falls to 5,000 views or below. That would mean a typical new drama upload earns little even though the hit rate looks high. | `{"base_median": 16348.0, "base_videos": 148}` |
| drama_story:llm:2026-12-05T20:37:00Z:3 | insufficient_data | Drama story's 0.39 channel-level hit rate (104 channels) comes from hit-skewed queries. Adding neutral Spanish and Japanese narration queries to reach 180 or more baseline channels pushes it to 0.25 or below. | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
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
| health_body:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| history:llm:2026-11-27T21:22:32Z:4 | insufficient_data | History's 259 replicable channels overstate repeatability. With 550 or more audited channels, including Spanish and obscure-topic queries, the replicable rate falls to 0.45 or below, down from 0.58. That would mean many history hits are one-offs. | `{"replicable_rate": 0.5859872611464968, "audited_channels": 471}` |
| history:llm:2026-12-05T17:25:40Z:3 | insufficient_data | History looks fragmented, but its demand is actually concentrated. With 600 or more hit channels sampled, the top-3 share rises to 0.35 or above, leaving less room for a new channel. | `{"top3_share": 0.28795305069281224, "channels_with_hits": 510}` |
| indonesia_misc:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| indonesia_misc:llm:2026-11-22T16:20:55Z:1 | insufficient_data | Indonesian content's 0.87 replicable rate reflects only established channels. Unbiased baseline uploads rarely hit, giving a base hit rate of 8% or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-23T08:32:16Z:5 | insufficient_data | Indonesian content's 0.89 replicable rate belongs to established channels. Baseline uploads hit 50k at a rate of 0.08 or less. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-24T19:33:10Z:1 | insufficient_data | Indonesian content's 0.89 replicable rate reflects established channels only. In a random baseline of 60 or more recent uploads, 10% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-25T21:45:41Z:2 | insufficient_data | Indonesian content's huge hit-channel medians (about 333k long-form) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-11-27T18:23:43Z:5 | insufficient_data | Indonesian content's huge hit-channel medians (about 200k long-form) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| indonesia_misc:llm:2026-12-05T20:37:00Z:5 | insufficient_data | Indonesian content's large hit-channel medians (about 77k long-form, 87k short) hide weak typical economics. With 80 or more baseline videos, the baseline median is 2,000 views or below. | `{"base_median": null, "base_videos": 0}` |
| kids_edu:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| kids_edu:llm:2026-11-25T21:45:41Z:4 | insufficient_data | Kids education's huge medians (about 480k long-form) belong to a few incumbents. In a random baseline of 60 or more recent uploads, the base hit rate is 0.10 or below. | `{"base_hit_rate": null, "base_videos": 0}` |
| kids_edu:llm:2026-12-05T17:25:40Z:5 | insufficient_data | Kids education's huge medians belong to incumbents. With 90 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 8, "audited_channels": 60}` |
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
| trivia:llm:2026-12-05T17:25:40Z:0 | insufficient_data | Trivia's 0.42 base hit rate comes from popular Japanese 雑学 queries. With 500 or more baseline videos, including Hindi and English fact uploads, the base hit rate falls to 0.25 or below, so typical trivia uploads rarely hit. | `{"base_hit_rate": 0.4241645244215938, "base_videos": 389}` |
| true_crime:base | insufficient_data | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": null, "base_channels": 0}` |
| true_crime:llm:2026-11-24T19:33:10Z:2 | insufficient_data | True crime is closed to newcomers despite its 0.90 replicable rate. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-11-27T18:23:43Z:3 | insufficient_data | True crime's high hit-channel medians (about 317k long-form) hide poor odds for typical uploaders. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| true_crime:llm:2026-12-05T20:37:00Z:1 | insufficient_data | True crime's 0.72 replicable rate and roughly 243k long-form hit median belong to incumbents. Only 7 of its replicable channels are new. In a baseline of 60 or more recent uploads, 8% or fewer reach 50k views in 90 days. | `{"base_hit_rate": null, "base_videos": 0}` |
| aga_hair:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06451612903225806, "base_channels": 31}` |
| ai_film:llm:2026-11-24T22:30:39Z:4 | refuted | AI film's low concentration (top-3 share 0.29) will not hold. With 130 or more hit channels sampled, the top-3 share rises to 0.40 or more as a few AI studios capture the views. | `{"top3_share": 0.19829222119222648, "channels_with_hits": 198}` |
| ai_news_tools:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 69}` |
| asmr_process:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 16}` |
| asmr_process:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.806043621572775, "channels_with_hits": 19}` |
| asset_building:llm:2026-11-24T22:30:39Z:0 | refuted | Japanese asset-building's 0.79 replicable rate belongs to incumbents. With 80 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 25, "audited_channels": 207}` |
| asset_building:llm:2026-11-25T18:50:32Z:0 | refuted | Japanese asset-building's 0.21 channel-level baseline hit rate (140 channels) is driven by NISA-boom queries. With 250 or more baseline channels, it falls to 0.12 or below, so typical new uploaders rarely hit. | `{"base_channel_hit_rate": 0.22493224932249323, "base_channels": 369}` |
| asset_building:llm:2026-11-26T21:38:51Z:3 | refuted | Japanese asset-building's typical upload is too small to monetise. With 400 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,130. | `{"base_median": 1554, "base_videos": 477}` |
| asset_building:llm:2026-11-27T21:22:32Z:2 | refuted | Japanese asset-building looks open today (top-3 share 0.27), but NISA-era demand is consolidating. With 200 or more hit channels sampled, the top-3 share rises to 0.35 or above. | `{"top3_share": 0.20114737396762852, "channels_with_hits": 227}` |
| biology_nature:llm:2026-11-24T22:30:39Z:5 | refuted | Biology/nature's 24 replicable new channels sit on low typical demand. With 300 or more baseline videos, the baseline median stays at or below 1,000 views. | `{"base_median": 1042.5, "base_videos": 442}` |
| biology_nature:llm:2026-11-27T21:22:32Z:5 | refuted | Biology/nature's 21 replicable new channels are survivors. With 300 or more baseline channels, the channel-level hit rate falls to 0.10 or below, down from 0.15. | `{"base_channel_hit_rate": 0.13677811550151975, "base_channels": 329}` |
| comparison_data:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.78126239284509, "channels_with_hits": 62}` |
| cooking:llm:2026-11-23T08:32:16Z:1 | refuted | Cooking's high baseline (hit rate 0.39, median about 29k) reflects incumbents. With more audits, replicable new channels stay at 6 or fewer, meaning new entrants rarely break in. | `{"replicable_new_channels": 17, "audited_channels": 297}` |
| cooking:llm:2026-11-23T08:34:44Z:5 | refuted | Cooking's strong baseline belongs to incumbents. Even with 120 or more channels audited, replicable new channels stay at 8 or fewer, meaning newcomers rarely break in. | `{"replicable_new_channels": 17, "audited_channels": 297}` |
| de_misc:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 16}` |
| drama_story:llm:2026-11-23T23:57:43Z:4 | refuted | Drama story's high hit rate is already attracting AI-assisted competitors. With 60 or more audited channels, at least 5 show AI signals, eroding the edge for a new AI channel. | `{"ai_signal_channels": 2, "audited_channels": 379}` |
| drama_story:llm:2026-11-25T18:50:32Z:3 | refuted | Drama story's hits are winner-take-most. With 100 or more hit channels sampled, the top-3 share rises to 0.55 or above, eroding the room for a new channel. | `{"top3_share": 0.19012817522233, "channels_with_hits": 408}` |
| drama_story:llm:2026-11-25T21:45:41Z:3 | refuted | Drama story's 0.80 replicable rate is inflated by a small audit (61 channels). With 100 or more audited channels, the replicable rate falls to 0.65 or below, meaning many hit channels are one-off viral successes. | `{"replicable_rate": 0.6807387862796834, "audited_channels": 379}` |
| economics:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 53}` |
| economics:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 23}` |
| gaming_lore:llm:2026-11-24T19:33:10Z:4 | refuted | Gaming lore's replicable success belongs to incumbents. Even with 100 or more audited channels, replicable new channels stay at 10 or fewer. | `{"replicable_new_channels": 16, "audited_channels": 185}` |
| grooming_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08045977011494253, "base_channels": 87}` |
| grooming_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 9}` |
| grooming_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6102162429143035, "channels_with_hits": 9}` |
| history:llm:2026-11-24T22:30:39Z:1 | refuted | History's 56 replicable new channels hide weak typical economics. With 400 or more baseline videos, the baseline median stays at or below 600 views, so a typical new history upload does not monetise. | `{"base_median": 1238, "base_videos": 607}` |
| history:llm:2026-11-25T21:45:41Z:5 | refuted | History's 66 replicable new channels are survivors of a crowded field. With 450 or more baseline channels, the channel-level hit rate falls to 0.12 or below. | `{"base_channel_hit_rate": 0.23047619047619047, "base_channels": 525}` |
| history:llm:2026-11-26T18:36:22Z:3 | refuted | History's 0.20 base hit rate is inflated by popular-topic queries. With 550 or more baseline videos, including obscure-topic and non-English queries, it falls to 0.12 or below. | `{"base_hit_rate": 0.21911037891268534, "base_videos": 607}` |
| horror_mystery:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0962962962962963, "base_channels": 135}` |
| horror_mystery:llm:2026-11-22T09:49:53Z:4 | refuted | Horror/mystery is a refuted niche for newcomers: even with a larger baseline, the hit rate stays at or below 6%, despite a 0.72 replicable rate among hit channels. | `{"base_hit_rate": 0.08666666666666667, "base_videos": 150}` |
| kids_edu:llm:2026-11-24T19:33:10Z:5 | refuted | Kids education's huge medians belong to incumbents. With 50 or more audited channels, replicable small channels stay at 2 or fewer, making it a closed market. | `{"replicable_small_channels": 9, "audited_channels": 60}` |
| korea_misc:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6139475277970919, "channels_with_hits": 33}` |
| language_learning:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06666666666666667, "base_channels": 45}` |
| language_learning:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6386011977458012, "channels_with_hits": 107}` |
| maps_geo:llm:2026-11-22T16:20:55Z:5 | refuted | Maps/geo hits are concentrated among a few incumbents. With a broader hit-channel sample, the top-3 share rises to 0.55 or more. | `{"top3_share": 0.31229127139885593, "channels_with_hits": 183}` |
| math_logic:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 35}` |
| mens_sexual_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.039473684210526314, "base_channels": 228}` |
| midlife_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08333333333333333, "base_channels": 60}` |
| midlife_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 10}` |
| midlife_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.8062734466754673, "channels_with_hits": 10}` |
| personal_finance:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.021739130434782608, "base_channels": 46}` |
| personal_finance:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 31}` |
| philosophy:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 10}` |
| philosophy:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6966607892048743, "channels_with_hits": 12}` |
| philosophy:repl | refuted | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.1, "audited_channels": 10}` |
| psychology:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.060085836909871244, "base_channels": 233}` |
| relaxing_visual:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 12}` |
| relaxing_visual:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7562412451322557, "channels_with_hits": 12}` |
| scifi_story:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09433962264150944, "base_channels": 106}` |
| sex_trivia_edu:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05952380952380952, "base_channels": 252}` |
| side_income:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.024390243902439025, "base_channels": 41}` |
| sleep_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.03296703296703297, "base_channels": 91}` |
| sleep_health:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6876458509587411, "channels_with_hits": 34}` |
| space:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07425742574257425, "base_channels": 202}` |
| sports_story:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 15}` |
| tech_explain:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 41}` |
| travel_culture:llm:2026-11-23T23:57:43Z:2 | refuted | Travel/culture looks open (23 replicable small channels), but demand is actually concentrated. With 70 or more hit channels sampled, the top-3 share stays at 0.50 or above. | `{"top3_share": 0.4666743085554007, "channels_with_hits": 95}` |
| trivia:llm:2026-11-22T16:20:55Z:2 | refuted | Japanese trivia's 17 replicable small channels do not generalize. The channel-level baseline hit rate is 10% or less when sampled broadly. | `{"base_channel_hit_rate": 0.47651006711409394, "base_channels": 298}` |
| trivia:llm:2026-11-26T21:38:51Z:2 | refuted | Japanese trivia's 0.25 channel-level baseline hit rate (142 channels) is inflated by popular 雑学 queries. With 220 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.47651006711409394, "base_channels": 298}` |
| trivia:llm:2026-11-27T18:23:43Z:4 | refuted | Trivia's 0.30 channel-level baseline hit rate is inflated by popular Japanese 雑学 queries. With 260 or more baseline channels, including English and Hindi fact channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.47651006711409394, "base_channels": 298}` |
| trivia:llm:2026-11-27T21:22:32Z:1 | refuted | Trivia's 0.26 video-level base hit rate (248 videos) is inflated by popular Japanese 雑学 queries. With 350 or more baseline videos, including Hindi and English fact content, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.4241645244215938, "base_videos": 389}` |
| true_crime:llm:2026-11-22T19:44:52Z:1 | refuted | True crime's 0.94 replicable rate belongs to incumbents. Even with a larger audit, 3 or fewer replicable channels are new, so a new AI-assisted channel faces a closed market. | `{"replicable_new_channels": 7, "audited_channels": 101}` |
| ai_film:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 39, "audited_channels": 193}` |
| ai_film:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.19829222119222648, "channels_with_hits": 198}` |
| ai_film:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5181347150259067, "audited_channels": 193}` |
| ai_news_tools:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19148936170212766, "base_channels": 47}` |
| ai_news_tools:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5895394031139543, "channels_with_hits": 73}` |
| ai_news_tools:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5797101449275363, "audited_channels": 69}` |
| asmr_process:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3125, "audited_channels": 16}` |
| asset_building:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.22493224932249323, "base_channels": 369}` |
| asset_building:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 207}` |
| asset_building:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.20114737396762852, "channels_with_hits": 227}` |
| asset_building:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6956521739130435, "audited_channels": 207}` |
| aviation_military:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 21, "audited_channels": 169}` |
| aviation_military:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1664862052668206, "channels_with_hits": 199}` |
| aviation_military:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5384615384615384, "audited_channels": 169}` |
| biology_nature:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.13677811550151975, "base_channels": 329}` |
| biology_nature:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 22, "audited_channels": 103}` |
| biology_nature:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2784870540143173, "channels_with_hits": 111}` |
| biology_nature:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.47572815533980584, "audited_channels": 103}` |
| cars_machines:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 22}` |
| cars_machines:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5917366273073322, "channels_with_hits": 24}` |
| cars_machines:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5454545454545454, "audited_channels": 22}` |
| comparison_data:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 59}` |
| comparison_data:llm:2026-11-22T19:44:52Z:3 | supported | Comparison/data videos are winner-take-most. With 60 or more hit channels sampled, the top-3 share stays at 0.70 or above, despite 16 replicable small channels. | `{"top3_share": 0.78126239284509, "channels_with_hits": 62}` |
| comparison_data:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.559322033898305, "audited_channels": 59}` |
| cooking:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.3958333333333333, "base_channels": 48}` |
| cooking:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 17, "audited_channels": 297}` |
| cooking:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18336710006669252, "channels_with_hits": 305}` |
| cooking:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7306397306397306, "audited_channels": 297}` |
| cozy_life:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2044334975369458, "base_channels": 406}` |
| cozy_life:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 41, "audited_channels": 176}` |
| cozy_life:llm:2026-11-22T09:49:53Z:2 | supported | Cozy life's channel-level baseline hit rate stays at or above 0.18 when the baseline is expanded beyond about 100 channels. A drop would mean the 24 replicable new channels are outliers. | `{"base_channel_hit_rate": 0.2044334975369458, "base_channels": 406}` |
| cozy_life:llm:2026-11-22T16:20:55Z:4 | supported | Cozy life's typical views are too low to monetize. The baseline median stays at or below 5,000 views once the sample is expanded. | `{"base_median": 1898.0, "base_videos": 474}` |
| cozy_life:llm:2026-11-23T08:34:44Z:2 | supported | Cozy life hits are frequent but small. With 250 or more baseline videos, the median view count stays at or below 2,000, too low to monetise an AI-assisted channel. | `{"base_median": 1898.0, "base_videos": 474}` |
| cozy_life:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1926245754267822, "channels_with_hits": 190}` |
| cozy_life:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6363636363636364, "audited_channels": 176}` |
| de_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5336608584409533, "channels_with_hits": 19}` |
| de_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5625, "audited_channels": 16}` |
| diy_craft:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20481927710843373, "base_channels": 83}` |
| diy_craft:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 112}` |
| diy_craft:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.23937070153093276, "channels_with_hits": 115}` |
| diy_craft:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5535714285714286, "audited_channels": 112}` |
| drama_story:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.3942307692307692, "base_channels": 104}` |
| drama_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 90, "audited_channels": 379}` |
| drama_story:llm:2026-11-22T09:49:53Z:1 | supported | Drama story's high baseline hit rate (0.46) is not driven by a few incumbents: with a larger audit, at least 10 replicable channels are new channels. | `{"replicable_new_channels": 90, "audited_channels": 379}` |
| drama_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.19012817522233, "channels_with_hits": 408}` |
| drama_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6807387862796834, "audited_channels": 379}` |
| economics:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4165968143373914, "channels_with_hits": 28}` |
| economics:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5652173913043478, "audited_channels": 23}` |
| fr_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 45}` |
| fr_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3528205164941171, "channels_with_hits": 50}` |
| fr_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7333333333333333, "audited_channels": 45}` |
| gaming_lore:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 16, "audited_channels": 185}` |
| gaming_lore:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.23200879928811804, "channels_with_hits": 198}` |
| gaming_lore:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7243243243243244, "audited_channels": 185}` |
| grooming_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4444444444444444, "audited_channels": 9}` |
| health_body:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 37}` |
| health_body:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4659653642753654, "channels_with_hits": 41}` |
| health_body:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.43243243243243246, "audited_channels": 37}` |
| history:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.23047619047619047, "base_channels": 525}` |
| history:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 71, "audited_channels": 471}` |
| history:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.28795305069281224, "channels_with_hits": 510}` |
| history:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5859872611464968, "audited_channels": 471}` |
| horror_mystery:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 173}` |
| horror_mystery:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3634552148521494, "channels_with_hits": 190}` |
| horror_mystery:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5838150289017341, "audited_channels": 173}` |
| indonesia_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 76, "audited_channels": 405}` |
| indonesia_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.11479282291568417, "channels_with_hits": 449}` |
| indonesia_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7111111111111111, "audited_channels": 405}` |
| infrastructure:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.12307692307692308, "base_channels": 65}` |
| infrastructure:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 56}` |
| infrastructure:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3335521137198534, "channels_with_hits": 61}` |
| infrastructure:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.42857142857142855, "audited_channels": 56}` |
| kids_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 60}` |
| kids_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.43576295642006374, "channels_with_hits": 62}` |
| kids_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7666666666666667, "audited_channels": 60}` |
| korea_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 31}` |
| korea_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.2903225806451613, "audited_channels": 31}` |
| language_learning:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 16, "audited_channels": 100}` |
| language_learning:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.44, "audited_channels": 100}` |
| maps_geo:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 28, "audited_channels": 153}` |
| maps_geo:llm:2026-11-22T09:49:53Z:5 | supported | Maps/geo demand is not concentrated: with more hit channels sampled, the top-3 share stays at or below 0.45. | `{"top3_share": 0.31229127139885593, "channels_with_hits": 183}` |
| maps_geo:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.31229127139885593, "channels_with_hits": 183}` |
| maps_geo:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7189542483660131, "audited_channels": 153}` |
| math_logic:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.225, "base_channels": 40}` |
| math_logic:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4841238836983346, "channels_with_hits": 49}` |
| math_logic:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.45714285714285713, "audited_channels": 35}` |
| mens_sexual_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 81}` |
| mens_sexual_health:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.33510285635113435, "channels_with_hits": 95}` |
| mens_sexual_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4691358024691358, "audited_channels": 81}` |
| midlife_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 10}` |
| personal_finance:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.41045556674154793, "channels_with_hits": 35}` |
| personal_finance:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4838709677419355, "audited_channels": 31}` |
| psychology:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 43}` |
| psychology:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5658031093324302, "channels_with_hits": 45}` |
| psychology:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4186046511627907, "audited_channels": 43}` |
| relationships_dating:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11848341232227488, "base_channels": 211}` |
| relationships_dating:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 44}` |
| relationships_dating:llm:2026-11-24T08:17:19Z:4 | supported | Relationships/dating's 0.30 channel-level hit rate, measured on 60 channels, is inflated. With 100 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.11848341232227488, "base_channels": 211}` |
| relationships_dating:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.32260375669093216, "channels_with_hits": 51}` |
| relationships_dating:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3409090909090909, "audited_channels": 44}` |
| relaxing_visual:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.25, "audited_channels": 12}` |
| religion_myth:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 18, "audited_channels": 118}` |
| religion_myth:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4250897474010438, "channels_with_hits": 121}` |
| religion_myth:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.576271186440678, "audited_channels": 118}` |
| science:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.1111111111111111, "base_channels": 369}` |
| science:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 100}` |
| science:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.42267358908063407, "channels_with_hits": 104}` |
| science:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.53, "audited_channels": 100}` |
| scifi_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 119}` |
| scifi_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.45808347755059176, "channels_with_hits": 121}` |
| scifi_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3949579831932773, "audited_channels": 119}` |
| sex_trivia_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 71}` |
| sex_trivia_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3417697210361894, "channels_with_hits": 83}` |
| sex_trivia_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4084507042253521, "audited_channels": 71}` |
| sleep_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 26}` |
| sleep_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5769230769230769, "audited_channels": 26}` |
| space:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 57}` |
| space:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.37587065412255544, "channels_with_hits": 58}` |
| space:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5789473684210527, "audited_channels": 57}` |
| sports_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5747642376823222, "channels_with_hits": 17}` |
| sports_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7333333333333333, "audited_channels": 15}` |
| tech_explain:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 52}` |
| tech_explain:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4575120168198885, "channels_with_hits": 55}` |
| tech_explain:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4807692307692308, "audited_channels": 52}` |
| travel_culture:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 18, "audited_channels": 86}` |
| travel_culture:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4666743085554007, "channels_with_hits": 95}` |
| travel_culture:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6046511627906976, "audited_channels": 86}` |
| trivia:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.47651006711409394, "base_channels": 298}` |
| trivia:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 245}` |
| trivia:llm:2026-11-22T09:49:53Z:3 | supported | Japanese trivia's low concentration and 17 replicable small channels translate into a baseline hit rate of at least 10%. Otherwise, hits are rare among typical uploaders. | `{"base_hit_rate": 0.4241645244215938, "base_videos": 389}` |
| trivia:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.19521846742494342, "channels_with_hits": 267}` |
| trivia:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6571428571428571, "audited_channels": 245}` |
| true_crime:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 7, "audited_channels": 101}` |
| true_crime:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.20501411506887637, "channels_with_hits": 140}` |
| true_crime:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7227722772277227, "audited_channels": 101}` |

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

`{"hypotheses": 6, "topics": 3, "usage": {"in": 23783, "out": 2076}}`

## 直近エラー

- 2026-12-05T17:24:28Z `audit:UCh7EKDhtTDlGzQ6nT4UU2BA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:23:57Z `audit:UCHD4sOe1ydM2Ot3Ki7rj2ZQ` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:22:40Z `audit:UCdvq1PfDKiRHwH9INKiuV8Q` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:22:16Z `audit:UCQqLL7RZ9jRiTlyqv-8oIPA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:22:16Z `audit:UCXSh7Ew0JJZxWRLvIX7SiXg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:22:04Z `audit:UCAk8EV3IoZsVIynw62FVWsw` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:21:43Z `audit:UC73aOefLIFSwRrd6kopvuPQ` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-05T17:16:14Z `zero_result:4134` query='権田原十蔵' lang=ja region=JP retry_without_bias=0 results
- 2026-12-05T17:16:11Z `zero_result:4132` query='コヤミナ' lang=ja region=JP retry_without_bias=0 results
- 2026-12-04T20:55:34Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011ChhMPyLDzwqinF9yWbcaN, path: /v1/messa
