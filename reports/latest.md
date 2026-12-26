# YouTube市場調査レポート
生成: 2026-12-26T17:45:43Z (UTC) / 対象: 公開90日以内・50,000再生以上・音楽除外

## 重要な変化

- 仮説ステータスの変化なし

## 累計カウント

| 指標 | 値 |
|---|---|
| 調査テーマ数 | 357 |
| 稼働中テーマ | 357 |
| 停止テーマ(低収穫) | 0 |
| 検索実行回数 | 1,593 |
| 検索結果(延べ) | 74,213 |
| 重複排除件数(延べ) | 42,643 |
| 動画(ユニーク) | 805,577 |
| 再生数スナップショット | 1,948,635 |
| 条件該当動画 | 286,808 |
| チャンネル(ユニーク) | 13,621 |
| 監査済み(確認済み)チャンネル | 8,583 |
| 未監査(未確認)ヒットチャンネル | 819 |
| APIクォータ消費累計 | 294,837 |
| 記録エラー累計 | 178 |

### 今回の実行

```
{
 "searches": 0,
 "search_results": 0,
 "new_videos": 0,
 "duplicate_videos": 0,
 "new_channels": 0,
 "channels_audited": 189,
 "audit_videos": 14703,
 "refreshed": 2500,
 "music_excluded": 0,
 "date_samples": 0,
 "date_sample_videos": 0,
 "errors": 3,
 "stopped_by": null,
 "units_this_run": 1003,
 "quota_remaining_today": 4,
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
| aga_hair | 1 | 3 | 4 | あと4チャンネル |
| midlife_men | 3 | 5 | 9 | 判定可能 |
| grooming_men | 3 | 7 | 15 | 判定可能 |
| relaxing_visual | 1 | 4 | 16 | 判定可能 |
| philosophy | 1 | 4 | 17 | 判定可能 |
| sports_story | 1 | 4 | 22 | 判定可能 |
| de_misc | 1 | 4 | 28 | 判定可能 |
| economics | 3 | 7 | 30 | 判定可能 |
| sleep_health | 2 | 6 | 33 | 判定可能 |
| cars_machines | 1 | 4 | 43 | 判定可能 |
| asmr_process | 1 | 5 | 45 | 判定可能 |
| personal_finance | 2 | 5 | 46 | 判定可能 |
| korea_misc | 1 | 6 | 65 | 判定可能 |
| relationships_dating | 6 | 17 | 65 | 判定可能 |
| infrastructure | 3 | 9 | 68 | 判定可能 |
| math_logic | 2 | 10 | 77 | 判定可能 |
| psychology | 2 | 9 | 85 | 判定可能 |
| fr_misc | 2 | 9 | 86 | 判定可能 |
| health_body | 2 | 9 | 86 | 判定可能 |
| space | 2 | 9 | 94 | 判定可能 |
| comparison_data | 3 | 12 | 97 | 判定可能 |
| tech_explain | 3 | 10 | 102 | 判定可能 |
| sex_trivia_edu | 12 | 27 | 111 | 判定可能 |
| kids_edu | 5 | 17 | 114 | 判定可能 |
| travel_culture | 8 | 24 | 126 | 判定可能 |
| language_learning | 5 | 20 | 141 | 判定可能 |
| ai_news_tools | 2 | 11 | 143 | 判定可能 |
| true_crime | 10 | 33 | 147 | 判定可能 |
| mens_sexual_health | 8 | 22 | 160 | 判定可能 |
| biology_nature | 5 | 20 | 188 | 判定可能 |
| religion_myth | 22 | 49 | 200 | 判定可能 |
| science | 5 | 22 | 202 | 判定可能 |
| diy_craft | 4 | 19 | 207 | 判定可能 |
| scifi_story | 5 | 21 | 213 | 判定可能 |
| horror_mystery | 8 | 31 | 280 | 判定可能 |
| maps_geo | 9 | 35 | 282 | 判定可能 |
| aviation_military | 8 | 33 | 296 | 判定可能 |
| gaming_lore | 10 | 38 | 310 | 判定可能 |
| cozy_life | 9 | 33 | 314 | 判定可能 |
| asset_building | 24 | 66 | 315 | 判定可能 |
| ai_film | 10 | 37 | 372 | 判定可能 |
| trivia | 20 | 71 | 508 | 判定可能 |
| cooking | 16 | 58 | 515 | 判定可能 |
| drama_story | 33 | 101 | 639 | 判定可能 |
| indonesia_misc | 24 | 93 | 701 | 判定可能 |
| history | 48 | 126 | 739 | 判定可能 |

## ジャンル別 (観測サンプル)

| ジャンル | ヒットch | 監査済 | 再現性ch | 再現率 | 新規ch再現 | 小規模ch再現 | 上位3占有 | 長尺中央値の中央値 | 週投稿中央値 | AIシグナルch | 新着標本ch | 新着標本で5万到達ch率 | 新着標本中央値 | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| indonesia_misc | 769 | 701 | 468 | 67% | 133 | 165 | 9% | 54,498 | 4.0 | 4 | 0 | — | — | {'id': 532, 'en': 153, 'hi': 43, 'zxx': 10, 'ms': 6} |
| history | 795 | 739 | 433 | 59% | 129 | 207 | 18% | 29,672 | 3.1 | 5 | 885 | 16% | 804 | {'en': 402, 'ja': 146, 'es': 105, 'pt': 58, 'hi': 55} |
| drama_story | 695 | 639 | 403 | 63% | 144 | 201 | 13% | 38,655 | 3.8 | 5 | 104 | 41% | 16,362 | {'en': 224, 'ja': 201, 'es': 130, 'hi': 51, 'pt': 37} |
| cooking | 536 | 515 | 375 | 73% | 30 | 85 | 13% | 53,901 | 3.2 | 0 | 48 | 42% | 28,993 | {'en': 182, 'ja': 165, 'es': 71, 'hi': 48, 'id': 35} |
| trivia | 560 | 508 | 305 | 60% | 72 | 142 | 12% | 21,154 | 3.7 | 1 | 1017 | 38% | 3,180 | {'ja': 195, 'en': 140, 'es': 69, 'hi': 60, 'pt': 60} |
| gaming_lore | 331 | 310 | 219 | 71% | 23 | 92 | 16% | 76,780 | 3.4 | 1 | 0 | — | — | {'ja': 159, 'en': 134, 'es': 30, 'zxx': 3, 'pt': 2} |
| asset_building | 345 | 315 | 214 | 68% | 42 | 100 | 14% | 62,174 | 3.7 | 0 | 1059 | 21% | 1,714 | {'ja': 313, 'en': 10, 'id': 6, 'zxx': 5, 'de': 4} |
| maps_geo | 337 | 282 | 174 | 62% | 56 | 105 | 17% | 4,929 | 3.8 | 1 | 68 | 12% | 1,296 | {'en': 251, 'hi': 38, 'ja': 15, 'ur': 6, 'te': 5} |
| cozy_life | 355 | 314 | 173 | 55% | 57 | 64 | 13% | 33,583 | 2.4 | 3 | 1072 | 21% | 1,586 | {'en': 187, 'zh': 93, 'hi': 29, 'ja': 24, 'zxx': 4} |
| ai_film | 388 | 372 | 167 | 45% | 64 | 103 | 17% | 49,062 | 1.9 | 114 | 82 | 21% | 1,344 | {'en': 222, 'ja': 101, 'hi': 26, 'zxx': 8, 'ur': 6} |
| horror_mystery | 306 | 280 | 162 | 58% | 41 | 68 | 28% | 67,400 | 3.1 | 1 | 135 | 10% | 318.0 | {'en': 153, 'ja': 74, 'hi': 59, 'bn': 4, 'te': 3} |
| aviation_military | 347 | 296 | 144 | 49% | 40 | 72 | 15% | 22,066 | 3.1 | 2 | 0 | — | — | {'en': 257, 'hi': 50, 'es': 16, 'ar': 5, 'id': 4} |
| diy_craft | 215 | 207 | 112 | 54% | 38 | 41 | 19% | 37,858 | 2.4 | 3 | 83 | 20% | 941 | {'en': 191, 'hi': 15, 'vi': 2, 'zxx': 2, 'bn': 2} |
| religion_myth | 209 | 200 | 110 | 55% | 25 | 49 | 30% | 48,544 | 2.9 | 1 | 0 | — | — | {'en': 78, 'ja': 68, 'hi': 27, 'es': 23, 'te': 4} |
| true_crime | 205 | 147 | 102 | 69% | 14 | 21 | 14% | 176,870 | 2.3 | 0 | 0 | — | — | {'en': 160, 'hi': 15, 'fr': 5, 'es': 4, 'ta': 3} |
| biology_nature | 203 | 188 | 91 | 48% | 35 | 60 | 16% | 12,827 | 4.4 | 2 | 781 | 16% | 1,138 | {'en': 101, 'ja': 64, 'hi': 11, 'es': 8, 'zh': 5} |
| scifi_story | 220 | 213 | 90 | 42% | 41 | 38 | 19% | 19,977 | 2.8 | 18 | 106 | 9% | 328 | {'en': 185, 'hi': 15, 'ta': 3, 'te': 3, 'ja': 2} |
| kids_edu | 123 | 114 | 86 | 75% | 13 | 16 | 31% | 156,435 | 3.5 | 0 | 0 | — | — | {'en': 106, 'hi': 9, 'zxx': 2, 'ar': 2, 'id': 1} |
| science | 212 | 202 | 74 | 37% | 22 | 30 | 26% | 2,578 | 4.0 | 0 | 1020 | 9% | 652.0 | {'en': 121, 'hi': 47, 'ja': 31, 'ta': 4, 'te': 4} |
| language_learning | 155 | 141 | 74 | 52% | 20 | 26 | 50% | 20,729 | 3.7 | 1 | 45 | 7% | 802.5 | {'en': 106, 'ja': 23, 'hi': 11, 'ar': 4, 'zxx': 2} |
| travel_culture | 144 | 126 | 72 | 57% | 25 | 46 | 37% | 23,175 | 3.8 | 1 | 0 | — | — | {'ja': 96, 'en': 32, 'hi': 5, 'zxx': 3, 'de': 2} |
| ai_news_tools | 151 | 143 | 71 | 50% | 2 | 19 | 34% | 44,108 | 3.1 | 16 | 47 | 19% | 1,084 | {'en': 88, 'ja': 44, 'hi': 14, 'ta': 2, 'te': 1} |
| mens_sexual_health | 185 | 160 | 66 | 41% | 4 | 13 | 27% | 44,874 | 3.7 | 0 | 671 | 6% | 406 | {'en': 98, 'hi': 29, 'ja': 16, 'pt': 8, 'ur': 4} |
| tech_explain | 111 | 102 | 60 | 59% | 12 | 17 | 22% | 24,138 | 4.0 | 2 | 41 | 7% | 110.5 | {'en': 86, 'hi': 14, 'id': 2, 'ru': 2, 'de': 1} |
| space | 96 | 94 | 50 | 53% | 10 | 25 | 29% | 25,064 | 2.9 | 2 | 584 | 7% | 1,010 | {'en': 44, 'ja': 39, 'hi': 12, 'zxx': 1} |
| fr_misc | 97 | 86 | 50 | 58% | 9 | 17 | 26% | 67,399 | 2.6 | 0 | 0 | — | — | {'fr': 83, 'en': 12, 'ur': 1, 'hi': 1} |
| comparison_data | 103 | 97 | 48 | 49% | 13 | 32 | 71% | 36,777 | 2.4 | 0 | 0 | — | — | {'en': 97, 'es': 2, 'zxx': 2, 'hi': 1, 'ur': 1} |
| sex_trivia_edu | 129 | 111 | 39 | 35% | 10 | 17 | 27% | 5,602 | 4.0 | 1 | 654 | 7% | 605.5 | {'en': 50, 'ja': 38, 'hi': 16, 'bn': 4, 'zh': 4} |
| math_logic | 102 | 77 | 38 | 49% | 5 | 9 | 34% | 8,510 | 5.8 | 0 | 40 | 22% | 1,694 | {'en': 60, 'hi': 37, 'zxx': 1, 'ur': 1, 'mr': 1} |
| health_body | 90 | 86 | 37 | 43% | 12 | 17 | 36% | 12,594 | 4.1 | 0 | 0 | — | — | {'en': 70, 'ja': 16, 'tr': 1, 'hi': 1, 'fr': 1} |
| psychology | 88 | 85 | 36 | 42% | 13 | 13 | 29% | 15,594 | 4.0 | 0 | 628 | 5% | 555 | {'en': 51, 'ja': 29, 'hi': 7, 'zxx': 1} |
| infrastructure | 75 | 68 | 31 | 46% | 12 | 15 | 31% | 3,536 | 3.0 | 0 | 65 | 12% | 1,528 | {'en': 49, 'hi': 12, 'ja': 4, 'te': 3, 'ta': 3} |
| personal_finance | 51 | 46 | 22 | 48% | 2 | 3 | 55% | 31,160 | 4.4 | 1 | 46 | 2% | 181.5 | {'en': 28, 'hi': 16, 'te': 3, 'ta': 2, 'ml': 1} |
| economics | 37 | 30 | 19 | 63% | 3 | 5 | 39% | 96,934 | 2.4 | 1 | 53 | 6% | 86 | {'ja': 26, 'en': 9, 'hi': 2} |
| korea_misc | 69 | 65 | 19 | 29% | 4 | 12 | 41% | 10,465 | 2.2 | 0 | 0 | — | — | {'ko': 69} |
| relationships_dating | 77 | 65 | 18 | 28% | 7 | 12 | 24% | 11,029 | 4.1 | 0 | 584 | 6% | 336.5 | {'en': 35, 'ja': 33, 'hi': 7, 'ur': 2} |
| sleep_health | 45 | 33 | 18 | 55% | 2 | 10 | 65% | 25,409 | 4.4 | 0 | 195 | 5% | 269 | {'ja': 40, 'zh': 3, 'en': 2} |
| cars_machines | 45 | 43 | 18 | 42% | 10 | 9 | 41% | 895.2 | 4.1 | 2 | 0 | — | — | {'en': 44, 'hi': 1} |
| de_misc | 32 | 28 | 17 | 61% | 3 | 6 | 40% | 105,335 | 4.2 | 0 | 0 | — | — | {'de': 29, 'en': 2, 'hi': 1} |
| asmr_process | 52 | 45 | 15 | 33% | 6 | 7 | 52% | 568.0 | 5.1 | 1 | 0 | — | — | {'en': 41, 'hi': 5, 'gu': 1, 'ja': 1, 'ur': 1} |
| sports_story | 25 | 22 | 12 | 55% | 1 | 3 | 56% | 43,680 | 4.5 | 0 | 0 | — | — | {'en': 21, 'hi': 2, 'de': 1, 'ur': 1} |
| grooming_men | 15 | 15 | 6 | 40% | 1 | 3 | 70% | 35,420 | 4.4 | 0 | 150 | 7% | 642 | {'en': 7, 'ja': 4, 'es': 3, 'ko': 1} |
| philosophy | 20 | 17 | 5 | 29% | 0 | 2 | 37% | 7,058 | 2.6 | 0 | 0 | — | — | {'en': 19, 'ta': 1} |
| relaxing_visual | 16 | 16 | 5 | 31% | 1 | 2 | 71% | 8,040 | 3.0 | 0 | 0 | — | — | {'en': 14, 'ase': 1, 'zxx': 1} |
| midlife_men | 9 | 9 | 5 | 56% | 1 | 3 | 89% | 41,354 | 2.2 | 0 | 91 | 9% | 1,362 | {'ja': 9} |
| aga_hair | 5 | 4 | 2 | 50% | 0 | 0 | 99% | 52,569 | 1.5 | 0 | 55 | 7% | 323 | {'ja': 5} |
| side_income | 2 | 2 | 1 | 50% | 0 | 0 | 100% | 42,097 | 1.0 | 0 | 90 | 4% | 357.5 | {'ja': 2} |

再現性の定義: 監査済み・成熟投稿(公開14日以上)5本以上・中央値20,000以上・50,000以上割合30%以上
新着標本: 検索の25%を新着順(公開14〜60日)に充て、伸びなかった投稿も含む典型的な成果を観測(人気順検索だけでは成功例しか見えないため)。

## 再現性のある新興・小規模チャンネル (監査済み)

| チャンネル | ジャンル | 登録者(現在) | 開設日数 | 90日投稿 | 週投稿 | 長尺中央値 | Shorts中央値 | 5万以上割合 | 中央値再生/日 | AIシグナル | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Maya](https://www.youtube.com/channel/UCZxaBVA68d8LRb64Qw2ha5g) | trivia | 75,700 | 4,051 | 5 | 0.4 | — | 56,664,712 | 60% | 1,440,568 | 0% | en |
| [kliegnode.](https://www.youtube.com/channel/UC_OvFEtyD3fgqDwil4IENVA) | indonesia_misc | 52,600 | 677.1 | 83 | 6.5 | — | 2,356,000 | 100% | 156,975 | 1% | en |
| [ÓRBITA](https://www.youtube.com/channel/UC0LOe5Jq9jg53hV7ZEnkK4w) | drama_story | 224,000 | 41.6 | 22 | 3.7 | — | — | 100% | 150,989 | 0% | pt |
| [BrixyNate Indonesia](https://www.youtube.com/channel/UCNovXZ7WHFnDrF0oJuCv51g) | indonesia_misc | 120,000 | 40.9 | 37 | 6.3 | — | — | 96% | 150,260 | 0% | id |
| [Susana Rangel](https://www.youtube.com/channel/UCksvwlJDN5t_pS38BFfHjfA) | cooking | 87,700 | 2,630 | 7 | 0.5 | — | — | 100% | 146,053 | 0% | es |
| [Lorong Sebelas](https://www.youtube.com/channel/UCx5Q6iW9esj4HUOfrD8u32A) | indonesia_misc | 320,000 | 53.1 | 58 | 7.6 | 1,394,834 | — | 100% | 132,326 | 0% | en |
| [Everysingle Step](https://www.youtube.com/channel/UCHUNoWsf_XqVVArXbDg1Xsg) | indonesia_misc | 52,200 | 2,655 | 37 | 2.9 | — | 52,793 | 75% | 113,225 | 0% | id |
| [Usama Sisverse](https://www.youtube.com/channel/UCLmbKJ7ugqcX8LsnNY6NGXQ) | scifi_story | 69,700 | 26.1 | 25 | 6.7 | — | 339,728 | 100% | 109,822 | 0% | en |
| [farmyard daily](https://www.youtube.com/channel/UCvo7Vc206IxvyojktEPS7cg) | cooking | 69,800 | 653.3 | 64 | 5.0 | 3,000,608 | — | 73% | 96,833 | 0% | zh |
| [Lam Studio](https://www.youtube.com/channel/UCu0QY539In5OLbkhnouFmBA) | indonesia_misc | 323,000 | 63.9 | 123 | 13.5 | — | 39,084 | 99% | 84,764 | 0% | id |
| [Voile Steps](https://www.youtube.com/channel/UCyKN8cFVOIEgeOGPDeBXNNA) | diy_craft | 15,000 | 41.0 | 9 | 1.5 | — | 3,938,779 | 86% | 81,604 | 0% | en |
| [Akalis](https://www.youtube.com/channel/UCoGPevliSy9XQ8dbzv1pHYw) | indonesia_misc | 56,600 | 256.1 | 40 | 3.1 | — | — | 86% | 81,396 | 2% | id |
| [Jungkirama](https://www.youtube.com/channel/UC4ESj1KQc624TZ9-VTMIeNg) | indonesia_misc | 45,200 | 60.2 | 22 | 2.6 | — | — | 91% | 77,233 | 0% | id |
| [Garis Pustaka](https://www.youtube.com/channel/UCOcxvPHRndJxI2czR__jsSQ) | indonesia_misc | 38,500 | 34.3 | 37 | 7.6 | 9,524 | — | 94% | 74,447 | 3% | id |
| [DiamanteX](https://www.youtube.com/channel/UCvO-DXlPGZN6-w_oI-ZRoqw) | trivia | 72,200 | 91.2 | 69 | 5.4 | — | 204,698 | 93% | 72,214 | 0% | es |
| [Allegedly Canon](https://www.youtube.com/channel/UCRSfRCbwG4fd7Jx5kgfx1OQ) | gaming_lore | 52,600 | 24.4 | 39 | 11.2 | — | — | 100% | 70,217 | 0% | en |
| [ZISAR07](https://www.youtube.com/channel/UCIzgCLw-AYavKS9GtHwn_BQ) | trivia | 27,200 | 1,420 | 5 | 0.4 | — | 2,823,451 | 80% | 65,484 | 0% | es |
| [DetectiveCbi](https://www.youtube.com/channel/UCjxBG7lvYuCyKwoxEOQZnUg) | psychology | 56,000 | 377.3 | 14 | 1.1 | 3,882 | 3,557,704 | 93% | 63,727 | 0% | en |
| [Bang Bang Monkey - Español](https://www.youtube.com/channel/UCWyh8BpasXgSHzUGIr6bXvQ) | history | 125,000 | 252.3 | 14 | 1.1 | 11,704,899 | — | 83% | 63,722 | 0% | es |
| [OXPRESS](https://www.youtube.com/channel/UCbYbjEHqUII2-QTG-bboOpg) | drama_story | 184,000 | 119.8 | 47 | 3.7 | 617.0 | 4,235,070 | 88% | 61,129 | 0% | en |
| [Farming Friends ](https://www.youtube.com/channel/UCHSCFGxhRWbiEK_Z2NatwrQ) | history | 508,000 | 285.1 | 10 | 0.8 | — | 4,196,190 | 100% | 59,246 | 0% | en |
| [Cerita Sinema Pendek!](https://www.youtube.com/channel/UCakGErYZdtonDpCs2Z_fUhQ) | indonesia_misc | 104,000 | 200.2 | 24 | 1.9 | — | — | 57% | 54,541 | 0% | id |
| [MR EXPLANER YT](https://www.youtube.com/channel/UCG8yvbsGpIDkQwF4cFdQaOA) | diy_craft | 108,000 | 162.0 | 23 | 1.8 | — | 1,042,337 | 93% | 52,675 | 0% | hi |
| [Little Caesars Pizza](https://www.youtube.com/channel/UCN6BqkKGqcvUkMF8Z8sgasA) | horror_mystery | 86,800 | 6,758 | 16 | 1.2 | — | 3,351,746 | 81% | 52,018 | 0% | en |
| [Telugu Mysteries Stories & Hot Topics](https://www.youtube.com/channel/UC22Aq-RP2VKDUtK9biJRKHQ) | scifi_story | 106,000 | 71.1 | 39 | 3.8 | 1,693 | — | 79% | 52,011 | 0% | te |
| [pio the platypus](https://www.youtube.com/channel/UC9WD7bBsWR1r6qwiazpNw3g) | indonesia_misc | 775,000 | 347.5 | 80 | 6.2 | — | 2,449,067 | 100% | 51,928 | 0% | en |
| [ちゃまはし【アニメ・声優】](https://www.youtube.com/channel/UCM_9oMuHmuJY2l6hzJcvwvw) | drama_story | 82,700 | 720.4 | 12 | 0.9 | — | 2,639,831 | 100% | 49,572 | 0% | ja |
| [𝐏𝐀𝐑𝐈𝐁𝐇𝐑𝐀𝐌𝐀𝐍
](https://www.youtube.com/channel/UC3FBVOptsNFzWvGQUJPiFGQ) | history | 67,600 | 89.2 | 14 | 1.1 | — | 59,525 | 85% | 49,238 | 0% | en |
| [nott feed](https://www.youtube.com/channel/UCQ2T5wV98pAjPNk1pDn1jnQ) | diy_craft | 150,000 | 79.5 | 100 | 8.8 | — | 2,119,723 | 90% | 49,042 | 0% | en |
| [Reazul Craft ](https://www.youtube.com/channel/UCl7m_LnKRP3CcfyXjMadHcg) | diy_craft | 17,900 | 18.6 | 37 | 13.9 | — | 3,561,410 | 83% | 48,908 | 0% | en |
| [Nyaris Masuk Akal](https://www.youtube.com/channel/UC-5cfbisKkIlH1403bumrsw) | indonesia_misc | 17,300 | 2,391 | 20 | 1.6 | — | — | 44% | 48,803 | 0% | id |
| [Timmy](https://www.youtube.com/channel/UCqW95xAEy9nb7dy3M5JL3vg) | infrastructure | 68,000 | 59.6 | 26 | 3.1 | — | 597,088 | 100% | 47,676 | 0% | en |
| [Alur Cerita Film](https://www.youtube.com/channel/UCHaAB0vC9OplWT7YKVI-XwQ) | indonesia_misc | 39,700 | 317.1 | 32 | 2.5 | — | — | 78% | 47,086 | 0% | id |
| [Logetor](https://www.youtube.com/channel/UCR1AG0VbMdt8h4OETNNLKQw) | trivia | 295,000 | 167.9 | 23 | 1.8 | 934,456 | 999,478 | 100% | 46,243 | 4% | tr |
| [Arsip Konflik](https://www.youtube.com/channel/UC64vnGs6-2OpV00vRS-65_w) | indonesia_misc | 92,900 | 211.6 | 12 | 0.9 | — | — | 100% | 45,253 | 0% | id |
| [Neural Pictures](https://www.youtube.com/channel/UCS97ctTfb7CxQvUGCAfbu2g) | ai_film | 79,700 | 687.1 | 19 | 1.5 | 1,330,376 | — | 94% | 44,652 | 74% | en |
| [CountryBros](https://www.youtube.com/channel/UCenM8BPDAcYERHhimLXryRQ) | history | 25,300 | 242.3 | 73 | 5.7 | — | 21,350 | 32% | 44,546 | 0% | en |
| [Joaquin](https://www.youtube.com/channel/UCghCDxrKdIemWrVXYqRqNSA) | trivia | 44,400 | 1,897 | 47 | 3.7 | — | 979,546 | 93% | 43,946 | 0% | en |
| [Recetas Luz](https://www.youtube.com/channel/UCz5moH-Vgt5GdSimPeO3iig) | cooking | 47,600 | 24.8 | 19 | 5.4 | — | 783,405 | 84% | 43,120 | 0% | es |
| [KotaKotakID](https://www.youtube.com/channel/UCuldr2eldQJUWWYgN-FgNvg) | indonesia_misc | 83,700 | 3,064 | 22 | 1.7 | — | — | 40% | 42,964 | 0% | id |

## 仮説一覧

| ID | 状態 | 内容 | 根拠 |
|---|---|---|---|
| aga_hair:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 4}` |
| aga_hair:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9932458705588207, "channels_with_hits": 5}` |
| aga_hair:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 4}` |
| ai_film:llm:2026-11-22T19:44:52Z:4 | insufficient_data | AI film is saturating as AI generation tools spread. With a baseline of 200 or more videos, the base hit rate drops to 10% or less, from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-11-23T08:34:44Z:1 | insufficient_data | AI film is saturating as generation tools spread. Once the baseline covers 150 or more channels, the channel-level hit rate falls to 0.10 or below, so the 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T20:18:13Z:5 | insufficient_data | AI film is saturating: with 150 or more baseline channels, the channel-level hit rate falls to 0.10 or lower. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T23:57:43Z:3 | insufficient_data | AI film is flooded with low-performing AI uploads. With 200 or more baseline videos, the baseline median falls to 800 views or fewer, so typical uploads do not monetise. | `{"base_median": 1344.0, "base_videos": 98}` |
| ai_film:llm:2026-11-24T08:17:19Z:5 | insufficient_data | AI film is saturating. With 150 or more baseline channels, the channel-level hit rate falls to 0.10 or below, so its 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-24T19:33:10Z:3 | insufficient_data | AI film's typical upload does not monetise. With 150 or more baseline videos, the baseline median falls to 800 views or fewer, down from about 1,340. | `{"base_median": 1344.0, "base_videos": 98}` |
| ai_film:llm:2026-11-26T18:36:22Z:4 | insufficient_data | AI film is flooded with low-effort uploads. With 160 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,340, so typical AI film uploads do not monetise. | `{"base_median": 1344.0, "base_videos": 98}` |
| ai_film:llm:2026-11-26T21:38:51Z:5 | insufficient_data | AI film is flooding with generated uploads. With 180 or more baseline videos, including Japanese and Hindi AI short films, the base hit rate falls to 0.12 or below, down from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-12-06T17:23:12Z:5 | insufficient_data | AI film is already crowded with AI-assisted competitors (73 AI-signal channels). Its typical upload does not monetise: with 150 or more baseline videos, the baseline median falls to 800 views or below. | `{"base_median": 1344.0, "base_videos": 98}` |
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
| drama_story:llm:2026-11-27T21:22:32Z:0 | insufficient_data | Drama story's 16k baseline median comes from hit-skewed Japanese narration queries. With 250 or more baseline videos, including Spanish and Portuguese narrated stories, the baseline median falls to 5,000 views or below. That would mean a typical new drama upload earns little even though the hit rate looks high. | `{"base_median": 16361.5, "base_videos": 148}` |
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
| aga_hair:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07272727272727272, "base_channels": 55}` |
| ai_film:llm:2026-11-24T22:30:39Z:4 | refuted | AI film's low concentration (top-3 share 0.29) will not hold. With 130 or more hit channels sampled, the top-3 share rises to 0.40 or more as a few AI studios capture the views. | `{"top3_share": 0.16617079220134592, "channels_with_hits": 388}` |
| ai_film:llm:2026-11-25T18:50:32Z:5 | refuted | AI film's replicability is fading as generation tools flood the space. With 200 or more channels audited, the replicable rate falls to 0.40 or below, down from 0.52. | `{"replicable_rate": 0.4489247311827957, "audited_channels": 372}` |
| ai_film:llm:2026-11-27T21:22:32Z:3 | refuted | AI film hits are shrinking as generation tools flood the space. With 260 or more hit channels sampled, the median long-form hit median falls to 30,000 views or below, down from about 67k. | `{"median_long_median": 49062.0, "channels_with_hits": 388}` |
| asset_building:llm:2026-11-24T22:30:39Z:0 | refuted | Japanese asset-building's 0.79 replicable rate belongs to incumbents. With 80 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 42, "audited_channels": 315}` |
| asset_building:llm:2026-11-25T18:50:32Z:0 | refuted | Japanese asset-building's 0.21 channel-level baseline hit rate (140 channels) is driven by NISA-boom queries. With 250 or more baseline channels, it falls to 0.12 or below, so typical new uploaders rarely hit. | `{"base_channel_hit_rate": 0.20679886685552407, "base_channels": 1059}` |
| asset_building:llm:2026-11-26T21:38:51Z:3 | refuted | Japanese asset-building's typical upload is too small to monetise. With 400 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,130. | `{"base_median": 1714.0, "base_videos": 1468}` |
| asset_building:llm:2026-11-27T21:22:32Z:2 | refuted | Japanese asset-building looks open today (top-3 share 0.27), but NISA-era demand is consolidating. With 200 or more hit channels sampled, the top-3 share rises to 0.35 or above. | `{"top3_share": 0.14080398459301943, "channels_with_hits": 345}` |
| asset_building:llm:2026-12-05T17:25:40Z:4 | refuted | Japanese asset-building's 0.22 channel-level hit rate is driven by NISA-boom queries. With 450 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.20679886685552407, "base_channels": 1059}` |
| biology_nature:llm:2026-11-24T22:30:39Z:5 | refuted | Biology/nature's 24 replicable new channels sit on low typical demand. With 300 or more baseline videos, the baseline median stays at or below 1,000 views. | `{"base_median": 1138, "base_videos": 1167}` |
| biology_nature:llm:2026-11-27T21:22:32Z:5 | refuted | Biology/nature's 21 replicable new channels are survivors. With 300 or more baseline channels, the channel-level hit rate falls to 0.10 or below, down from 0.15. | `{"base_channel_hit_rate": 0.16389244558258642, "base_channels": 781}` |
| comparison_data:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7058409230165149, "channels_with_hits": 103}` |
| cooking:llm:2026-11-23T08:32:16Z:1 | refuted | Cooking's high baseline (hit rate 0.39, median about 29k) reflects incumbents. With more audits, replicable new channels stay at 6 or fewer, meaning new entrants rarely break in. | `{"replicable_new_channels": 30, "audited_channels": 515}` |
| cooking:llm:2026-11-23T08:34:44Z:5 | refuted | Cooking's strong baseline belongs to incumbents. Even with 120 or more channels audited, replicable new channels stay at 8 or fewer, meaning newcomers rarely break in. | `{"replicable_new_channels": 30, "audited_channels": 515}` |
| cozy_life:llm:2026-12-05T17:25:40Z:1 | refuted | Cozy life's 0.20 base hit rate will not hold. With 600 or more baseline videos, including Chinese and Japanese slow-living uploads, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.20640569395017794, "base_videos": 1405}` |
| drama_story:llm:2026-11-25T18:50:32Z:3 | refuted | Drama story's hits are winner-take-most. With 100 or more hit channels sampled, the top-3 share rises to 0.55 or above, eroding the room for a new channel. | `{"top3_share": 0.12729447903309749, "channels_with_hits": 695}` |
| economics:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 53}` |
| gaming_lore:llm:2026-11-24T19:33:10Z:4 | refuted | Gaming lore's replicable success belongs to incumbents. Even with 100 or more audited channels, replicable new channels stay at 10 or fewer. | `{"replicable_new_channels": 23, "audited_channels": 310}` |
| grooming_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07333333333333333, "base_channels": 150}` |
| grooming_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 15}` |
| grooming_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.69979212206694, "channels_with_hits": 15}` |
| history:llm:2026-11-24T22:30:39Z:1 | refuted | History's 56 replicable new channels hide weak typical economics. With 400 or more baseline videos, the baseline median stays at or below 600 views, so a typical new history upload does not monetise. | `{"base_median": 804, "base_videos": 1135}` |
| history:llm:2026-11-25T21:45:41Z:5 | refuted | History's 66 replicable new channels are survivors of a crowded field. With 450 or more baseline channels, the channel-level hit rate falls to 0.12 or below. | `{"base_channel_hit_rate": 0.16045197740112993, "base_channels": 885}` |
| history:llm:2026-11-26T18:36:22Z:3 | refuted | History's 0.20 base hit rate is inflated by popular-topic queries. With 550 or more baseline videos, including obscure-topic and non-English queries, it falls to 0.12 or below. | `{"base_hit_rate": 0.14185022026431718, "base_videos": 1135}` |
| history:llm:2026-11-27T21:22:32Z:4 | refuted | History's 259 replicable channels overstate repeatability. With 550 or more audited channels, including Spanish and obscure-topic queries, the replicable rate falls to 0.45 or below, down from 0.58. That would mean many history hits are one-offs. | `{"replicable_rate": 0.5859269282814614, "audited_channels": 739}` |
| history:llm:2026-12-05T17:25:40Z:3 | refuted | History looks fragmented, but its demand is actually concentrated. With 600 or more hit channels sampled, the top-3 share rises to 0.35 or above, leaving less room for a new channel. | `{"top3_share": 0.18256329572112048, "channels_with_hits": 795}` |
| horror_mystery:llm:2026-11-22T09:49:53Z:4 | refuted | Horror/mystery is a refuted niche for newcomers: even with a larger baseline, the hit rate stays at or below 6%, despite a 0.72 replicable rate among hit channels. | `{"base_hit_rate": 0.09333333333333334, "base_videos": 150}` |
| kids_edu:llm:2026-11-24T19:33:10Z:5 | refuted | Kids education's huge medians belong to incumbents. With 50 or more audited channels, replicable small channels stay at 2 or fewer, making it a closed market. | `{"replicable_small_channels": 16, "audited_channels": 114}` |
| kids_edu:llm:2026-12-05T17:25:40Z:5 | refuted | Kids education's huge medians belong to incumbents. With 90 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 13, "audited_channels": 114}` |
| language_learning:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06666666666666667, "base_channels": 45}` |
| maps_geo:llm:2026-11-22T16:20:55Z:5 | refuted | Maps/geo hits are concentrated among a few incumbents. With a broader hit-channel sample, the top-3 share rises to 0.55 or more. | `{"top3_share": 0.1654370868370276, "channels_with_hits": 337}` |
| mens_sexual_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05514157973174367, "base_channels": 671}` |
| midlife_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08791208791208792, "base_channels": 91}` |
| midlife_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 9}` |
| midlife_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.8928061509018259, "channels_with_hits": 9}` |
| personal_finance:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.021739130434782608, "base_channels": 46}` |
| philosophy:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 17}` |
| psychology:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.054140127388535034, "base_channels": 628}` |
| relationships_dating:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06164383561643835, "base_channels": 584}` |
| relaxing_visual:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 16}` |
| relaxing_visual:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7098126823292, "channels_with_hits": 16}` |
| science:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08823529411764706, "base_channels": 1020}` |
| scifi_story:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09433962264150944, "base_channels": 106}` |
| sex_trivia_edu:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07033639143730887, "base_channels": 654}` |
| side_income:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.044444444444444446, "base_channels": 90}` |
| sleep_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05128205128205128, "base_channels": 195}` |
| sleep_health:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6543065279439392, "channels_with_hits": 45}` |
| space:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0684931506849315, "base_channels": 584}` |
| sports_story:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 22}` |
| tech_explain:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 41}` |
| travel_culture:llm:2026-11-23T23:57:43Z:2 | refuted | Travel/culture looks open (23 replicable small channels), but demand is actually concentrated. With 70 or more hit channels sampled, the top-3 share stays at 0.50 or above. | `{"top3_share": 0.36659484234738526, "channels_with_hits": 144}` |
| trivia:llm:2026-11-22T16:20:55Z:2 | refuted | Japanese trivia's 17 replicable small channels do not generalize. The channel-level baseline hit rate is 10% or less when sampled broadly. | `{"base_channel_hit_rate": 0.37954768928220256, "base_channels": 1017}` |
| trivia:llm:2026-11-26T21:38:51Z:2 | refuted | Japanese trivia's 0.25 channel-level baseline hit rate (142 channels) is inflated by popular 雑学 queries. With 220 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.37954768928220256, "base_channels": 1017}` |
| trivia:llm:2026-11-27T18:23:43Z:4 | refuted | Trivia's 0.30 channel-level baseline hit rate is inflated by popular Japanese 雑学 queries. With 260 or more baseline channels, including English and Hindi fact channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.37954768928220256, "base_channels": 1017}` |
| trivia:llm:2026-11-27T21:22:32Z:1 | refuted | Trivia's 0.26 video-level base hit rate (248 videos) is inflated by popular Japanese 雑学 queries. With 350 or more baseline videos, including Hindi and English fact content, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.36096458176337604, "base_videos": 1327}` |
| trivia:llm:2026-12-05T17:25:40Z:0 | refuted | Trivia's 0.42 base hit rate comes from popular Japanese 雑学 queries. With 500 or more baseline videos, including Hindi and English fact uploads, the base hit rate falls to 0.25 or below, so typical trivia uploads rarely hit. | `{"base_hit_rate": 0.36096458176337604, "base_videos": 1327}` |
| trivia:llm:2026-12-06T17:23:12Z:0 | refuted | Trivia's 0.48 base hit rate (436 videos) is inflated by popular Japanese 雑学 queries. With 600 or more baseline videos, including Hindi and Portuguese fact uploads, the base hit rate falls to 0.30 or below. | `{"base_hit_rate": 0.36096458176337604, "base_videos": 1327}` |
| true_crime:llm:2026-11-22T19:44:52Z:1 | refuted | True crime's 0.94 replicable rate belongs to incumbents. Even with a larger audit, 3 or fewer replicable channels are new, so a new AI-assisted channel faces a closed market. | `{"replicable_new_channels": 14, "audited_channels": 147}` |
| ai_film:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 64, "audited_channels": 372}` |
| ai_film:llm:2026-12-05T17:25:40Z:2 | supported | AI film's replicability is eroding as generation tools spread. With 250 or more audited channels, the replicable rate falls to 0.45 or below, so most AI-film hits are one-offs. | `{"replicable_rate": 0.4489247311827957, "audited_channels": 372}` |
| ai_film:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16617079220134592, "channels_with_hits": 388}` |
| ai_film:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4489247311827957, "audited_channels": 372}` |
| ai_news_tools:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19148936170212766, "base_channels": 47}` |
| ai_news_tools:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 143}` |
| ai_news_tools:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.33857524506338477, "channels_with_hits": 151}` |
| ai_news_tools:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4965034965034965, "audited_channels": 143}` |
| asmr_process:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 45}` |
| asmr_process:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5166415361921507, "channels_with_hits": 52}` |
| asmr_process:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3333333333333333, "audited_channels": 45}` |
| asset_building:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20679886685552407, "base_channels": 1059}` |
| asset_building:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 42, "audited_channels": 315}` |
| asset_building:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.14080398459301943, "channels_with_hits": 345}` |
| asset_building:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6793650793650794, "audited_channels": 315}` |
| aviation_military:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 40, "audited_channels": 296}` |
| aviation_military:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.14894221141180233, "channels_with_hits": 347}` |
| aviation_military:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4864864864864865, "audited_channels": 296}` |
| biology_nature:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.16389244558258642, "base_channels": 781}` |
| biology_nature:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 35, "audited_channels": 188}` |
| biology_nature:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16033427400446443, "channels_with_hits": 203}` |
| biology_nature:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.48404255319148937, "audited_channels": 188}` |
| cars_machines:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 43}` |
| cars_machines:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4084666460793562, "channels_with_hits": 45}` |
| cars_machines:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4186046511627907, "audited_channels": 43}` |
| comparison_data:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 97}` |
| comparison_data:llm:2026-11-22T19:44:52Z:3 | supported | Comparison/data videos are winner-take-most. With 60 or more hit channels sampled, the top-3 share stays at 0.70 or above, despite 16 replicable small channels. | `{"top3_share": 0.7058409230165149, "channels_with_hits": 103}` |
| comparison_data:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4948453608247423, "audited_channels": 97}` |
| cooking:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.4166666666666667, "base_channels": 48}` |
| cooking:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 30, "audited_channels": 515}` |
| cooking:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1265493075804832, "channels_with_hits": 536}` |
| cooking:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7281553398058253, "audited_channels": 515}` |
| cozy_life:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.21082089552238806, "base_channels": 1072}` |
| cozy_life:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 57, "audited_channels": 314}` |
| cozy_life:llm:2026-11-22T09:49:53Z:2 | supported | Cozy life's channel-level baseline hit rate stays at or above 0.18 when the baseline is expanded beyond about 100 channels. A drop would mean the 24 replicable new channels are outliers. | `{"base_channel_hit_rate": 0.21082089552238806, "base_channels": 1072}` |
| cozy_life:llm:2026-11-22T16:20:55Z:4 | supported | Cozy life's typical views are too low to monetize. The baseline median stays at or below 5,000 views once the sample is expanded. | `{"base_median": 1586, "base_videos": 1405}` |
| cozy_life:llm:2026-11-23T08:34:44Z:2 | supported | Cozy life hits are frequent but small. With 250 or more baseline videos, the median view count stays at or below 2,000, too low to monetise an AI-assisted channel. | `{"base_median": 1586, "base_videos": 1405}` |
| cozy_life:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1318440000533043, "channels_with_hits": 355}` |
| cozy_life:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5509554140127388, "audited_channels": 314}` |
| de_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 28}` |
| de_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.40188430007437126, "channels_with_hits": 32}` |
| de_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6071428571428571, "audited_channels": 28}` |
| diy_craft:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20481927710843373, "base_channels": 83}` |
| diy_craft:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 38, "audited_channels": 207}` |
| diy_craft:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18870675452172933, "channels_with_hits": 215}` |
| diy_craft:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5410628019323671, "audited_channels": 207}` |
| drama_story:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 144, "audited_channels": 639}` |
| drama_story:llm:2026-11-22T09:49:53Z:1 | supported | Drama story's high baseline hit rate (0.46) is not driven by a few incumbents: with a larger audit, at least 10 replicable channels are new channels. | `{"replicable_new_channels": 144, "audited_channels": 639}` |
| drama_story:llm:2026-11-23T23:57:43Z:4 | supported | Drama story's high hit rate is already attracting AI-assisted competitors. With 60 or more audited channels, at least 5 show AI signals, eroding the edge for a new AI channel. | `{"ai_signal_channels": 5, "audited_channels": 639}` |
| drama_story:llm:2026-11-25T21:45:41Z:3 | supported | Drama story's 0.80 replicable rate is inflated by a small audit (61 channels). With 100 or more audited channels, the replicable rate falls to 0.65 or below, meaning many hit channels are one-off viral successes. | `{"replicable_rate": 0.6306729264475743, "audited_channels": 639}` |
| drama_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.12729447903309749, "channels_with_hits": 695}` |
| drama_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6306729264475743, "audited_channels": 639}` |
| economics:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 30}` |
| economics:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.39036718468428594, "channels_with_hits": 37}` |
| economics:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6333333333333333, "audited_channels": 30}` |
| fr_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 86}` |
| fr_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.26279570362535964, "channels_with_hits": 97}` |
| fr_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5813953488372093, "audited_channels": 86}` |
| gaming_lore:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 310}` |
| gaming_lore:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.15675576505117333, "channels_with_hits": 331}` |
| gaming_lore:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7064516129032258, "audited_channels": 310}` |
| grooming_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4, "audited_channels": 15}` |
| health_body:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 12, "audited_channels": 86}` |
| health_body:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3612484828949568, "channels_with_hits": 90}` |
| health_body:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.43023255813953487, "audited_channels": 86}` |
| history:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.16045197740112993, "base_channels": 885}` |
| history:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 129, "audited_channels": 739}` |
| history:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18256329572112048, "channels_with_hits": 795}` |
| history:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5859269282814614, "audited_channels": 739}` |
| horror_mystery:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.1037037037037037, "base_channels": 135}` |
| horror_mystery:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 41, "audited_channels": 280}` |
| horror_mystery:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2849482972438813, "channels_with_hits": 306}` |
| horror_mystery:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5785714285714286, "audited_channels": 280}` |
| indonesia_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 133, "audited_channels": 701}` |
| indonesia_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.0919356071400537, "channels_with_hits": 769}` |
| indonesia_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6676176890156919, "audited_channels": 701}` |
| infrastructure:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.12307692307692308, "base_channels": 65}` |
| infrastructure:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 12, "audited_channels": 68}` |
| infrastructure:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.305359069948818, "channels_with_hits": 75}` |
| infrastructure:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.45588235294117646, "audited_channels": 68}` |
| kids_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 114}` |
| kids_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.31445918749788737, "channels_with_hits": 123}` |
| kids_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7543859649122807, "audited_channels": 114}` |
| korea_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 65}` |
| korea_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4137446960858883, "channels_with_hits": 69}` |
| korea_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.2923076923076923, "audited_channels": 65}` |
| language_learning:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 20, "audited_channels": 141}` |
| language_learning:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4980267092178239, "channels_with_hits": 155}` |
| language_learning:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.524822695035461, "audited_channels": 141}` |
| maps_geo:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 56, "audited_channels": 282}` |
| maps_geo:llm:2026-11-22T09:49:53Z:5 | supported | Maps/geo demand is not concentrated: with more hit channels sampled, the top-3 share stays at or below 0.45. | `{"top3_share": 0.1654370868370276, "channels_with_hits": 337}` |
| maps_geo:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1654370868370276, "channels_with_hits": 337}` |
| maps_geo:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6170212765957447, "audited_channels": 282}` |
| math_logic:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.225, "base_channels": 40}` |
| math_logic:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 77}` |
| math_logic:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.33577618492418865, "channels_with_hits": 102}` |
| math_logic:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4935064935064935, "audited_channels": 77}` |
| mens_sexual_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 160}` |
| mens_sexual_health:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2699864013009183, "channels_with_hits": 185}` |
| mens_sexual_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4125, "audited_channels": 160}` |
| midlife_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5555555555555556, "audited_channels": 9}` |
| personal_finance:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 46}` |
| personal_finance:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5518817689483785, "channels_with_hits": 51}` |
| personal_finance:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4782608695652174, "audited_channels": 46}` |
| philosophy:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.37263794697921393, "channels_with_hits": 20}` |
| philosophy:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.29411764705882354, "audited_channels": 17}` |
| psychology:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 85}` |
| psychology:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2949347704470524, "channels_with_hits": 88}` |
| psychology:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4235294117647059, "audited_channels": 85}` |
| relationships_dating:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 7, "audited_channels": 65}` |
| relationships_dating:llm:2026-11-24T08:17:19Z:4 | supported | Relationships/dating's 0.30 channel-level hit rate, measured on 60 channels, is inflated. With 100 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.06164383561643835, "base_channels": 584}` |
| relationships_dating:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.24006697314779857, "channels_with_hits": 77}` |
| relationships_dating:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.27692307692307694, "audited_channels": 65}` |
| relaxing_visual:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3125, "audited_channels": 16}` |
| religion_myth:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 200}` |
| religion_myth:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2973934556674391, "channels_with_hits": 209}` |
| religion_myth:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.55, "audited_channels": 200}` |
| science:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 22, "audited_channels": 202}` |
| science:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.258693902773392, "channels_with_hits": 212}` |
| science:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.36633663366336633, "audited_channels": 202}` |
| scifi_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 41, "audited_channels": 213}` |
| scifi_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.18631822233730122, "channels_with_hits": 220}` |
| scifi_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4225352112676056, "audited_channels": 213}` |
| sex_trivia_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 111}` |
| sex_trivia_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.27127933897003237, "channels_with_hits": 129}` |
| sex_trivia_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.35135135135135137, "audited_channels": 111}` |
| sleep_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 33}` |
| sleep_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5454545454545454, "audited_channels": 33}` |
| space:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 94}` |
| space:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2945387365482194, "channels_with_hits": 96}` |
| space:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5319148936170213, "audited_channels": 94}` |
| sports_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5624021050079776, "channels_with_hits": 25}` |
| sports_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5454545454545454, "audited_channels": 22}` |
| tech_explain:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 12, "audited_channels": 102}` |
| tech_explain:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.218200147314655, "channels_with_hits": 111}` |
| tech_explain:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5882352941176471, "audited_channels": 102}` |
| travel_culture:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 126}` |
| travel_culture:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.36659484234738526, "channels_with_hits": 144}` |
| travel_culture:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5714285714285714, "audited_channels": 126}` |
| trivia:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.37954768928220256, "base_channels": 1017}` |
| trivia:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 72, "audited_channels": 508}` |
| trivia:llm:2026-11-22T09:49:53Z:3 | supported | Japanese trivia's low concentration and 17 replicable small channels translate into a baseline hit rate of at least 10%. Otherwise, hits are rare among typical uploaders. | `{"base_hit_rate": 0.36096458176337604, "base_videos": 1327}` |
| trivia:llm:2026-12-06T20:39:21Z:0 | supported | Trivia's 32k baseline median comes from popular Japanese 雑学 queries. With 600 or more baseline videos, including Spanish and Hindi fact uploads, the baseline median falls to 10,000 views or below. That would mean a typical upload earns far less than the hit rate suggests. | `{"base_median": 3180, "base_videos": 1327}` |
| trivia:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.12199852940035172, "channels_with_hits": 560}` |
| trivia:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6003937007874016, "audited_channels": 508}` |
| true_crime:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 14, "audited_channels": 147}` |
| true_crime:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1395106872357458, "channels_with_hits": 205}` |
| true_crime:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6938775510204082, "audited_channels": 147}` |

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

`{"error": "BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiQkiQZ7Y9QbQxhNj55hv, path: /v1/messages, type: invalid_request_error)')"}`

## 直近エラー

- 2026-12-26T17:45:43Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiQkiQZ7Y9QbQxhNj55hv, path: /v1/messa
- 2026-12-26T17:44:56Z `audit:UCYQPadgypTiWsK7r4glt_Vw` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T17:44:51Z `audit:UC4FoxCaTOEnub7Ar4oLxAMw` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T17:43:43Z `audit:UCdO-VBmT3zRDSdwt8hVxUvg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T15:06:22Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CiQYZc13TAQ6dQ5bNGJSV, path: /v1/messa
- 2026-12-26T15:05:22Z `audit:UC3tHTNavYzsPQ2KJhQoBPoA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T15:04:47Z `audit:UCGPA_HyYT_nvJGHLV1KnnvA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T15:01:51Z `audit:UCtxvomfht7zDVk9NcY7vFNA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T15:01:46Z `audit:UCZDEjOPQygCDYs2-VeFK3zQ` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2026-12-26T15:01:20Z `audit:UCohob5H0iZMP32i25d0d7SA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
