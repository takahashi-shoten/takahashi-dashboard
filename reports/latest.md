# YouTube市場調査レポート
生成: 2027-01-02T18:31:00Z (UTC) / 対象: 公開90日以内・50,000再生以上・音楽除外

## 重要な変化

- 仮説ステータスの変化なし

## 累計カウント

| 指標 | 値 |
|---|---|
| 調査テーマ数 | 357 |
| 稼働中テーマ | 357 |
| 停止テーマ(低収穫) | 0 |
| 検索実行回数 | 1,957 |
| 検索結果(延べ) | 91,667 |
| 重複排除件数(延べ) | 55,432 |
| 動画(ユニーク) | 914,084 |
| 再生数スナップショット | 2,434,529 |
| 条件該当動画 | 308,155 |
| チャンネル(ユニーク) | 15,178 |
| 監査済み(確認済み)チャンネル | 9,568 |
| 未監査(未確認)ヒットチャンネル | 889 |
| APIクォータ消費累計 | 364,795 |
| 記録エラー累計 | 269 |

### 今回の実行

```
{
 "searches": 0,
 "search_results": 0,
 "new_videos": 0,
 "duplicate_videos": 0,
 "new_channels": 0,
 "channels_audited": 196,
 "audit_videos": 14155,
 "refreshed": 2500,
 "music_excluded": 0,
 "date_samples": 0,
 "date_sample_videos": 0,
 "errors": 4,
 "stopped_by": null,
 "units_this_run": 1001,
 "quota_remaining_today": 7,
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
| aga_hair | 1 | 3 | 4 | あと4チャンネル |
| side_income | 1 | 3 | 5 | あと3チャンネル |
| midlife_men | 3 | 7 | 13 | 判定可能 |
| grooming_men | 3 | 7 | 15 | 判定可能 |
| relaxing_visual | 1 | 4 | 15 | 判定可能 |
| philosophy | 1 | 4 | 17 | 判定可能 |
| sports_story | 1 | 4 | 22 | 判定可能 |
| economics | 3 | 10 | 31 | 判定可能 |
| de_misc | 1 | 6 | 33 | 判定可能 |
| sleep_health | 2 | 7 | 35 | 判定可能 |
| asmr_process | 1 | 7 | 51 | 判定可能 |
| personal_finance | 2 | 7 | 52 | 判定可能 |
| cars_machines | 1 | 6 | 60 | 判定可能 |
| relationships_dating | 6 | 19 | 66 | 判定可能 |
| korea_misc | 1 | 8 | 71 | 判定可能 |
| infrastructure | 3 | 12 | 84 | 判定可能 |
| math_logic | 2 | 12 | 88 | 判定可能 |
| health_body | 2 | 11 | 90 | 判定可能 |
| fr_misc | 2 | 10 | 93 | 判定可能 |
| psychology | 2 | 12 | 95 | 判定可能 |
| space | 2 | 11 | 97 | 判定可能 |
| comparison_data | 3 | 16 | 103 | 判定可能 |
| tech_explain | 3 | 12 | 106 | 判定可能 |
| sex_trivia_edu | 12 | 34 | 130 | 判定可能 |
| kids_edu | 5 | 24 | 132 | 判定可能 |
| travel_culture | 8 | 29 | 140 | 判定可能 |
| language_learning | 5 | 23 | 154 | 判定可能 |
| ai_news_tools | 2 | 14 | 160 | 判定可能 |
| true_crime | 10 | 37 | 161 | 判定可能 |
| mens_sexual_health | 8 | 27 | 177 | 判定可能 |
| biology_nature | 5 | 25 | 203 | 判定可能 |
| religion_myth | 22 | 57 | 208 | 判定可能 |
| diy_craft | 4 | 25 | 228 | 判定可能 |
| scifi_story | 5 | 25 | 229 | 判定可能 |
| science | 5 | 28 | 233 | 判定可能 |
| horror_mystery | 8 | 39 | 310 | 判定可能 |
| maps_geo | 9 | 47 | 319 | 判定可能 |
| aviation_military | 8 | 39 | 322 | 判定可能 |
| cozy_life | 9 | 38 | 322 | 判定可能 |
| gaming_lore | 10 | 45 | 323 | 判定可能 |
| asset_building | 24 | 77 | 342 | 判定可能 |
| ai_film | 10 | 49 | 445 | 判定可能 |
| cooking | 16 | 72 | 554 | 判定可能 |
| trivia | 20 | 90 | 561 | 判定可能 |
| drama_story | 33 | 127 | 740 | 判定可能 |
| indonesia_misc | 24 | 118 | 800 | 判定可能 |
| history | 48 | 153 | 833 | 判定可能 |

## ジャンル別 (観測サンプル)

| ジャンル | ヒットch | 監査済 | 再現性ch | 再現率 | 新規ch再現 | 小規模ch再現 | 上位3占有 | 長尺中央値の中央値 | 週投稿中央値 | AIシグナルch | 新着標本ch | 新着標本で5万到達ch率 | 新着標本中央値 | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| indonesia_misc | 871 | 800 | 539 | 67% | 149 | 194 | 8% | 48,317 | 4.0 | 3 | 0 | — | — | {'id': 598, 'en': 178, 'hi': 51, 'zxx': 10, 'ms': 7} |
| history | 899 | 833 | 470 | 56% | 139 | 217 | 15% | 24,692 | 3.0 | 4 | 1087 | 18% | 849 | {'en': 461, 'ja': 156, 'es': 118, 'pt': 69, 'hi': 63} |
| drama_story | 808 | 740 | 461 | 62% | 165 | 237 | 11% | 36,806 | 3.8 | 7 | 104 | 41% | 16,366 | {'en': 260, 'ja': 227, 'es': 156, 'hi': 62, 'pt': 43} |
| cooking | 577 | 554 | 391 | 71% | 31 | 87 | 12% | 53,488 | 3.2 | 0 | 48 | 42% | 28,993 | {'en': 195, 'ja': 175, 'es': 78, 'hi': 54, 'id': 35} |
| trivia | 614 | 561 | 334 | 60% | 78 | 158 | 11% | 18,573 | 3.8 | 1 | 1245 | 33% | 1,672 | {'ja': 209, 'en': 148, 'es': 85, 'pt': 70, 'hi': 65} |
| asset_building | 372 | 342 | 232 | 68% | 45 | 109 | 12% | 61,190 | 3.8 | 1 | 1308 | 19% | 1,424 | {'ja': 336, 'en': 13, 'id': 6, 'zxx': 5, 'de': 4} |
| gaming_lore | 346 | 323 | 227 | 70% | 23 | 98 | 16% | 69,368 | 3.4 | 1 | 0 | — | — | {'ja': 153, 'en': 150, 'es': 34, 'zxx': 3, 'pt': 3} |
| ai_film | 464 | 445 | 197 | 44% | 73 | 127 | 11% | 47,662 | 2.0 | 135 | 82 | 21% | 1,352 | {'en': 267, 'ja': 111, 'hi': 33, 'zxx': 9, 'ur': 7} |
| cozy_life | 367 | 322 | 186 | 58% | 62 | 68 | 12% | 34,533 | 2.6 | 4 | 1290 | 20% | 1,640 | {'en': 198, 'zh': 96, 'hi': 27, 'ja': 24, 'zxx': 4} |
| maps_geo | 386 | 319 | 184 | 58% | 55 | 110 | 14% | 3,106 | 3.8 | 1 | 68 | 12% | 1,296 | {'en': 295, 'hi': 38, 'ja': 15, 'ur': 8, 'te': 5} |
| horror_mystery | 338 | 310 | 181 | 58% | 48 | 79 | 27% | 68,098 | 2.8 | 1 | 135 | 10% | 318.0 | {'en': 165, 'ja': 82, 'hi': 68, 'bn': 4, 'te': 3} |
| aviation_military | 374 | 322 | 163 | 51% | 52 | 90 | 14% | 12,922 | 3.2 | 2 | 0 | — | — | {'en': 277, 'hi': 58, 'es': 15, 'ar': 5, 'id': 4} |
| diy_craft | 238 | 228 | 122 | 54% | 42 | 48 | 19% | 21,367 | 2.3 | 3 | 83 | 20% | 941 | {'en': 209, 'hi': 18, 'zxx': 3, 'bn': 3, 'vi': 2} |
| true_crime | 216 | 161 | 111 | 69% | 14 | 20 | 17% | 163,501 | 2.2 | 0 | 0 | — | — | {'en': 169, 'hi': 15, 'fr': 6, 'ta': 4, 'es': 4} |
| religion_myth | 219 | 208 | 107 | 51% | 25 | 49 | 28% | 26,098 | 2.9 | 1 | 0 | — | — | {'en': 83, 'ja': 74, 'hi': 27, 'es': 23, 'bn': 3} |
| scifi_story | 235 | 229 | 102 | 45% | 43 | 42 | 16% | 17,249 | 2.9 | 17 | 106 | 9% | 328 | {'en': 199, 'hi': 14, 'ta': 4, 'te': 3, 'ja': 2} |
| biology_nature | 222 | 203 | 99 | 49% | 40 | 65 | 15% | 8,998 | 4.5 | 2 | 913 | 16% | 1,123 | {'en': 109, 'ja': 70, 'hi': 13, 'es': 8, 'zh': 6} |
| kids_edu | 141 | 132 | 99 | 75% | 17 | 17 | 36% | 131,344 | 3.4 | 0 | 0 | — | — | {'en': 121, 'hi': 10, 'zxx': 3, 'es': 2, 'ar': 2} |
| science | 244 | 233 | 88 | 38% | 31 | 41 | 23% | 2,578 | 3.8 | 0 | 1223 | 8% | 604 | {'en': 139, 'hi': 53, 'ja': 34, 'ta': 6, 'te': 5} |
| travel_culture | 156 | 140 | 82 | 59% | 28 | 53 | 34% | 23,442 | 3.9 | 1 | 0 | — | — | {'ja': 106, 'en': 34, 'hi': 5, 'de': 2, 'ko': 2} |
| language_learning | 168 | 154 | 81 | 53% | 23 | 30 | 41% | 17,192 | 3.8 | 1 | 45 | 7% | 802.5 | {'en': 119, 'ja': 23, 'hi': 12, 'ar': 4, 'zxx': 2} |
| mens_sexual_health | 203 | 177 | 73 | 41% | 5 | 16 | 24% | 42,222 | 3.8 | 0 | 800 | 6% | 403 | {'en': 110, 'hi': 31, 'ja': 16, 'pt': 9, 'te': 5} |
| ai_news_tools | 167 | 160 | 73 | 46% | 2 | 18 | 32% | 44,540 | 3.0 | 14 | 47 | 19% | 1,084 | {'en': 97, 'ja': 45, 'hi': 18, 'ta': 2, 'id': 2} |
| tech_explain | 114 | 106 | 61 | 58% | 10 | 16 | 20% | 26,974 | 3.8 | 2 | 41 | 7% | 110.5 | {'en': 90, 'hi': 14, 'id': 2, 'ru': 2, 'de': 1} |
| fr_misc | 107 | 93 | 54 | 58% | 8 | 18 | 24% | 85,284 | 2.9 | 0 | 0 | — | — | {'fr': 92, 'en': 12, 'ur': 2, 'hi': 1} |
| space | 99 | 97 | 54 | 56% | 9 | 25 | 33% | 35,818 | 2.7 | 3 | 723 | 7% | 1,037 | {'en': 44, 'ja': 41, 'hi': 12, 'zxx': 1, 'bn': 1} |
| comparison_data | 111 | 103 | 52 | 50% | 15 | 35 | 64% | 20,704 | 2.6 | 0 | 0 | — | — | {'en': 106, 'zxx': 2, 'es': 1, 'hi': 1, 'ur': 1} |
| sex_trivia_edu | 151 | 130 | 44 | 34% | 14 | 20 | 25% | 5,313 | 3.7 | 1 | 755 | 7% | 498.5 | {'en': 62, 'ja': 40, 'hi': 20, 'zh': 6, 'bn': 4} |
| math_logic | 114 | 88 | 43 | 49% | 7 | 12 | 26% | 6,651 | 5.7 | 0 | 40 | 22% | 1,694 | {'en': 69, 'hi': 37, 'zxx': 1, 'ur': 1, 'mr': 1} |
| health_body | 95 | 90 | 40 | 44% | 13 | 18 | 33% | 13,136 | 4.0 | 0 | 0 | — | — | {'en': 71, 'ja': 19, 'tr': 2, 'hi': 1, 'fr': 1} |
| psychology | 98 | 95 | 39 | 41% | 14 | 15 | 26% | 9,994 | 3.9 | 0 | 760 | 5% | 528.5 | {'en': 56, 'ja': 31, 'hi': 8, 'zxx': 1, 'ta': 1} |
| infrastructure | 91 | 84 | 33 | 39% | 14 | 16 | 26% | 2,174 | 3.3 | 0 | 65 | 12% | 1,529 | {'en': 60, 'hi': 16, 'ta': 4, 'ja': 4, 'te': 3} |
| personal_finance | 57 | 52 | 24 | 46% | 3 | 3 | 60% | 32,714 | 4.0 | 0 | 46 | 2% | 181.5 | {'en': 34, 'hi': 16, 'te': 3, 'ta': 2, 'ml': 1} |
| cars_machines | 61 | 60 | 22 | 37% | 10 | 11 | 36% | 847.0 | 4.1 | 2 | 0 | — | — | {'en': 57, 'hi': 3, 'ml': 1} |
| economics | 40 | 31 | 21 | 68% | 3 | 6 | 37% | 78,332 | 2.6 | 1 | 53 | 6% | 86 | {'ja': 28, 'en': 10, 'hi': 2} |
| sleep_health | 46 | 35 | 20 | 57% | 3 | 12 | 66% | 35,260 | 5.1 | 0 | 232 | 6% | 255 | {'ja': 41, 'zh': 3, 'en': 2} |
| relationships_dating | 80 | 66 | 18 | 27% | 8 | 12 | 24% | 10,126 | 3.9 | 0 | 711 | 5% | 339 | {'en': 36, 'ja': 33, 'hi': 7, 'ur': 2, 'bn': 2} |
| de_misc | 38 | 33 | 18 | 55% | 4 | 7 | 40% | 88,952 | 3.9 | 0 | 0 | — | — | {'de': 35, 'en': 2, 'hi': 1} |
| asmr_process | 60 | 51 | 17 | 33% | 6 | 8 | 50% | 564.2 | 4.7 | 1 | 0 | — | — | {'en': 46, 'hi': 7, 'gu': 1, 'ja': 1, 'ur': 1} |
| korea_misc | 77 | 71 | 17 | 24% | 4 | 10 | 39% | 5,480 | 2.2 | 0 | 0 | — | — | {'ko': 77} |
| sports_story | 25 | 22 | 11 | 50% | 1 | 2 | 58% | 43,932 | 4.0 | 0 | 0 | — | — | {'en': 21, 'hi': 2, 'de': 1, 'ur': 1} |
| midlife_men | 13 | 13 | 7 | 54% | 1 | 2 | 84% | 92,510 | 2.2 | 0 | 102 | 10% | 1,328 | {'ja': 13} |
| grooming_men | 15 | 15 | 6 | 40% | 1 | 3 | 71% | 27,810 | 4.4 | 0 | 172 | 9% | 690 | {'en': 7, 'ja': 4, 'es': 3, 'ko': 1} |
| philosophy | 19 | 17 | 5 | 29% | 0 | 2 | 41% | 11,615 | 3.3 | 0 | 0 | — | — | {'en': 18, 'ta': 1} |
| relaxing_visual | 15 | 15 | 5 | 33% | 1 | 2 | 71% | 16,416 | 2.7 | 0 | 0 | — | — | {'en': 14, 'zxx': 1} |
| side_income | 5 | 5 | 3 | 60% | 0 | 2 | 99% | 14,566 | 1.6 | 0 | 102 | 4% | 342.5 | {'ja': 5} |
| aga_hair | 5 | 4 | 2 | 50% | 0 | 0 | 99% | 57,038 | 1.5 | 0 | 58 | 7% | 323 | {'ja': 5} |

再現性の定義: 監査済み・成熟投稿(公開14日以上)5本以上・中央値20,000以上・50,000以上割合30%以上
新着標本: 検索の25%を新着順(公開14〜60日)に充て、伸びなかった投稿も含む典型的な成果を観測(人気順検索だけでは成功例しか見えないため)。

## 再現性のある新興・小規模チャンネル (監査済み)

| チャンネル | ジャンル | 登録者(現在) | 開設日数 | 90日投稿 | 週投稿 | 長尺中央値 | Shorts中央値 | 5万以上割合 | 中央値再生/日 | AIシグナル | 言語 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Maya](https://www.youtube.com/channel/UCZxaBVA68d8LRb64Qw2ha5g) | trivia | 75,800 | 4,058 | 5 | 0.4 | — | 56,665,174 | 60% | 1,354,095 | 0% | en |
| [Aduin Sini](https://www.youtube.com/channel/UCuuxNmkyhsMfquxe2d0SwKA) | indonesia_misc | 79,700 | 18.7 | 12 | 4.5 | — | — | 100% | 430,310 | 0% | id |
| [ImperialAnimationz](https://www.youtube.com/channel/UCQ-YFkoL4FiiRKKq_KDzjDg) | history | 83,600 | 1,194 | 5 | 0.4 | — | 4,598,769 | 100% | 252,566 | 20% | en |
| [Framyth Cinema](https://www.youtube.com/channel/UCfSDjAB4mrqAWkInElI2PVg) | indonesia_misc | 134,000 | 86.2 | 5 | 0.4 | 11,922,369 | — | 100% | 182,991 | 0% | hi |
| [Baseplate](https://www.youtube.com/channel/UCwlYeoiJsel60-S2zKrN2lA) | drama_story | 1,560,000 | 321.3 | 187 | 14.5 | 1,931,112 | — | 100% | 138,554 | 0% | en |
| [JJ_EditZ](https://www.youtube.com/channel/UCGF64q_Ykw03c9t4Rxj5SdA) | indonesia_misc | 345,000 | 331.8 | 66 | 5.1 | — | — | 100% | 136,921 | 0% | en |
| [Bang Bang Monkey - Español](https://www.youtube.com/channel/UCWyh8BpasXgSHzUGIr6bXvQ) | history | 158,000 | 259.4 | 14 | 1.1 | 13,067,196 | — | 92% | 130,968 | 0% | es |
| [Usama Sisverse](https://www.youtube.com/channel/UCLmbKJ7ugqcX8LsnNY6NGXQ) | scifi_story | 76,500 | 33.1 | 31 | 6.6 | — | 586,855 | 100% | 130,673 | 0% | en |
| [BrixyNate Indonesia](https://www.youtube.com/channel/UCNovXZ7WHFnDrF0oJuCv51g) | indonesia_misc | 167,000 | 47.9 | 47 | 6.9 | — | — | 97% | 127,374 | 0% | id |
| [Everysingle Step](https://www.youtube.com/channel/UCHUNoWsf_XqVVArXbDg1Xsg) | indonesia_misc | 79,400 | 2,662 | 44 | 3.4 | — | 52,793 | 83% | 126,091 | 0% | id |
| [kliegnode.](https://www.youtube.com/channel/UC_OvFEtyD3fgqDwil4IENVA) | indonesia_misc | 61,700 | 684.2 | 104 | 8.1 | — | 2,551,484 | 100% | 126,057 | 1% | en |
| [ÓRBITA](https://www.youtube.com/channel/UC0LOe5Jq9jg53hV7ZEnkK4w) | drama_story | 224,000 | 48.6 | 22 | 3.2 | — | — | 100% | 121,149 | 0% | pt |
| [Kisah Seatap](https://www.youtube.com/channel/UCnIVU5DVLErTF3qUXOoNNKw) | indonesia_misc | 37,700 | 22.3 | 17 | 5.3 | — | — | 100% | 113,102 | 0% | id |
| [farmyard daily](https://www.youtube.com/channel/UCvo7Vc206IxvyojktEPS7cg) | cooking | 78,800 | 660.3 | 63 | 4.9 | 3,747,580 | — | 82% | 110,044 | 0% | zh |
| [Akalis](https://www.youtube.com/channel/UCoGPevliSy9XQ8dbzv1pHYw) | indonesia_misc | 105,000 | 263.1 | 63 | 4.9 | — | — | 93% | 97,763 | 2% | id |
| [Lorong Sebelas](https://www.youtube.com/channel/UCx5Q6iW9esj4HUOfrD8u32A) | indonesia_misc | 320,000 | 60.2 | 58 | 6.7 | 1,603,263 | — | 100% | 88,782 | 0% | en |
| [Vexorian](https://www.youtube.com/channel/UC8A5Lj_HMspOWxWYjzmEBqA) | history | 199,000 | 61.8 | 81 | 9.2 | — | 642,579 | 100% | 85,765 | 2% | en |
| [Garis Pustaka](https://www.youtube.com/channel/UCOcxvPHRndJxI2czR__jsSQ) | indonesia_misc | 72,200 | 41.3 | 55 | 9.3 | 16,039 | — | 93% | 82,916 | 2% | id |
| [The Scene explain](https://www.youtube.com/channel/UCatp4T6NzQCnIcMfjLdkD2w) | aviation_military | 18,300 | 46.1 | 15 | 2.3 | — | 1,277,037 | 100% | 76,847 | 0% | en |
| [Logetor](https://www.youtube.com/channel/UCR1AG0VbMdt8h4OETNNLKQw) | trivia | 295,000 | 175.0 | 18 | 1.4 | 934,456 | 1,871,321 | 100% | 76,788 | 6% | tr |
| [NULL HOUR](https://www.youtube.com/channel/UCKQ4qZ6izMf6y_nOMZIVOUw) | scifi_story | 75,500 | 204.6 | 9 | 0.7 | 1,453,718 | — | 75% | 70,385 | 11% | en |
| [Ruby Xu](https://www.youtube.com/channel/UC518aSWf-AfsNkOLuvSw0Ew) | cozy_life | 581,000 | 127.0 | 45 | 3.5 | — | 3,246,806 | 100% | 69,550 | 0% | en |
| [Voile Steps](https://www.youtube.com/channel/UCyKN8cFVOIEgeOGPDeBXNNA) | diy_craft | 15,300 | 48.0 | 9 | 1.3 | — | 3,290,480 | 78% | 69,487 | 0% | en |
| [Kaagaz Lab](https://www.youtube.com/channel/UC3VswsznUdS4NUnDaG24bCw) | horror_mystery | 174,000 | 70.0 | 26 | 2.6 | — | 1,200,393 | 100% | 67,259 | 0% | hi |
| [Sel Terlarang](https://www.youtube.com/channel/UCgl-GM-W9LwfXb-1rpl4XIA) | indonesia_misc | 50,100 | 3,709 | 26 | 2.0 | 41,790 | — | 91% | 67,132 | 0% | id |
| [VaniMani English UK ](https://www.youtube.com/channel/UCy4QiccHZUf5YJZYCar9sjw) | kids_edu | 19,300 | 159.2 | 11 | 0.9 | 227,036 | — | 83% | 64,025 | 0% | en |
| [Lam Studio](https://www.youtube.com/channel/UCu0QY539In5OLbkhnouFmBA) | indonesia_misc | 323,000 | 70.9 | 124 | 12.2 | — | 39,084 | 99% | 61,180 | 0% | id |
| [けなそゆアニメ's](https://www.youtube.com/channel/UCP0WWrrWd76KASZKzBSGfbw) | gaming_lore | 40,200 | 1,224 | 26 | 2.0 | — | 23,706 | 71% | 60,664 | 0% | ja |
| [DetectiveCbi](https://www.youtube.com/channel/UCjxBG7lvYuCyKwoxEOQZnUg) | psychology | 56,200 | 384.4 | 14 | 1.1 | 4,037 | 3,558,623 | 93% | 55,682 | 0% | en |
| [Jungkirama](https://www.youtube.com/channel/UC4ESj1KQc624TZ9-VTMIeNg) | indonesia_misc | 61,300 | 67.2 | 37 | 3.9 | — | — | 94% | 53,956 | 0% | id |
| [Timmy](https://www.youtube.com/channel/UCqW95xAEy9nb7dy3M5JL3vg) | infrastructure | 87,600 | 66.6 | 32 | 3.4 | — | 648,040 | 100% | 53,217 | 0% | en |
| [CineExplained1](https://www.youtube.com/channel/UCVGpZDU_95K8dK-0Rth12WA) | drama_story | 51,600 | 34.6 | 40 | 8.1 | — | 19,712 | 46% | 50,991 | 0% | hr |
| [DiamanteX](https://www.youtube.com/channel/UCvO-DXlPGZN6-w_oI-ZRoqw) | trivia | 106,000 | 98.2 | 96 | 7.5 | — | 720,381 | 96% | 50,955 | 0% | es |
| [Spheroid](https://www.youtube.com/channel/UCVU_1feBvmxET9fxCX_PwYQ) | history | 24,900 | 494.9 | 23 | 1.8 | — | 432,036 | 100% | 50,464 | 0% | en |
| [nott feed](https://www.youtube.com/channel/UCQ2T5wV98pAjPNk1pDn1jnQ) | diy_craft | 174,000 | 86.6 | 103 | 8.3 | — | 2,597,747 | 90% | 49,290 | 0% | en |
| [𝐏𝐀𝐑𝐈𝐁𝐇𝐑𝐀𝐌𝐀𝐍
](https://www.youtube.com/channel/UC3FBVOptsNFzWvGQUJPiFGQ) | history | 71,800 | 96.2 | 13 | 1.0 | — | — | 92% | 48,680 | 0% | en |
| [Farming Friends ](https://www.youtube.com/channel/UCHSCFGxhRWbiEK_Z2NatwrQ) | history | 508,000 | 292.2 | 7 | 0.5 | — | 2,977,668 | 100% | 47,326 | 0% | en |
| [ちゃまはし【アニメ・声優】](https://www.youtube.com/channel/UCM_9oMuHmuJY2l6hzJcvwvw) | drama_story | 83,400 | 727.5 | 11 | 0.9 | — | 2,766,480 | 100% | 46,670 | 0% | ja |
| [Little Caesars Pizza](https://www.youtube.com/channel/UCN6BqkKGqcvUkMF8Z8sgasA) | horror_mystery | 87,000 | 6,765 | 16 | 1.2 | — | 3,353,712 | 88% | 46,175 | 0% | en |
| [OXPRESS](https://www.youtube.com/channel/UCbYbjEHqUII2-QTG-bboOpg) | drama_story | 189,000 | 126.8 | 52 | 4.0 | 617.0 | 2,535,257 | 88% | 45,939 | 0% | en |

## 仮説一覧

| ID | 状態 | 内容 | 根拠 |
|---|---|---|---|
| aga_hair:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 4}` |
| aga_hair:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9883065135562566, "channels_with_hits": 5}` |
| aga_hair:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 4}` |
| ai_film:llm:2026-11-22T19:44:52Z:4 | insufficient_data | AI film is saturating as AI generation tools spread. With a baseline of 200 or more videos, the base hit rate drops to 10% or less, from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-11-23T08:34:44Z:1 | insufficient_data | AI film is saturating as generation tools spread. Once the baseline covers 150 or more channels, the channel-level hit rate falls to 0.10 or below, so the 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T20:18:13Z:5 | insufficient_data | AI film is saturating: with 150 or more baseline channels, the channel-level hit rate falls to 0.10 or lower. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-23T23:57:43Z:3 | insufficient_data | AI film is flooded with low-performing AI uploads. With 200 or more baseline videos, the baseline median falls to 800 views or fewer, so typical uploads do not monetise. | `{"base_median": 1351.5, "base_videos": 98}` |
| ai_film:llm:2026-11-24T08:17:19Z:5 | insufficient_data | AI film is saturating. With 150 or more baseline channels, the channel-level hit rate falls to 0.10 or below, so its 23 replicable new channels are survivors. | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:llm:2026-11-24T19:33:10Z:3 | insufficient_data | AI film's typical upload does not monetise. With 150 or more baseline videos, the baseline median falls to 800 views or fewer, down from about 1,340. | `{"base_median": 1351.5, "base_videos": 98}` |
| ai_film:llm:2026-11-26T18:36:22Z:4 | insufficient_data | AI film is flooded with low-effort uploads. With 160 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,340, so typical AI film uploads do not monetise. | `{"base_median": 1351.5, "base_videos": 98}` |
| ai_film:llm:2026-11-26T21:38:51Z:5 | insufficient_data | AI film is flooding with generated uploads. With 180 or more baseline videos, including Japanese and Hindi AI short films, the base hit rate falls to 0.12 or below, down from 0.19. | `{"base_hit_rate": 0.19387755102040816, "base_videos": 98}` |
| ai_film:llm:2026-12-06T17:23:12Z:5 | insufficient_data | AI film is already crowded with AI-assisted competitors (73 AI-signal channels). Its typical upload does not monetise: with 150 or more baseline videos, the baseline median falls to 800 views or below. | `{"base_median": 1351.5, "base_videos": 98}` |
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
| drama_story:llm:2026-11-27T21:22:32Z:0 | insufficient_data | Drama story's 16k baseline median comes from hit-skewed Japanese narration queries. With 250 or more baseline videos, including Spanish and Portuguese narrated stories, the baseline median falls to 5,000 views or below. That would mean a typical new drama upload earns little even though the hit rate looks high. | `{"base_median": 16366.5, "base_videos": 148}` |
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
| side_income:entry | insufficient_data | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 5}` |
| side_income:open | insufficient_data | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.9914998291472468, "channels_with_hits": 5}` |
| side_income:repl | insufficient_data | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6, "audited_channels": 5}` |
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
| aga_hair:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06896551724137931, "base_channels": 58}` |
| ai_film:llm:2026-11-24T22:30:39Z:4 | refuted | AI film's low concentration (top-3 share 0.29) will not hold. With 130 or more hit channels sampled, the top-3 share rises to 0.40 or more as a few AI studios capture the views. | `{"top3_share": 0.11087354794264817, "channels_with_hits": 464}` |
| ai_film:llm:2026-11-25T18:50:32Z:5 | refuted | AI film's replicability is fading as generation tools flood the space. With 200 or more channels audited, the replicable rate falls to 0.40 or below, down from 0.52. | `{"replicable_rate": 0.44269662921348313, "audited_channels": 445}` |
| ai_film:llm:2026-11-27T21:22:32Z:3 | refuted | AI film hits are shrinking as generation tools flood the space. With 260 or more hit channels sampled, the median long-form hit median falls to 30,000 views or below, down from about 67k. | `{"median_long_median": 47662.5, "channels_with_hits": 464}` |
| asset_building:llm:2026-11-24T22:30:39Z:0 | refuted | Japanese asset-building's 0.79 replicable rate belongs to incumbents. With 80 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 45, "audited_channels": 342}` |
| asset_building:llm:2026-11-25T18:50:32Z:0 | refuted | Japanese asset-building's 0.21 channel-level baseline hit rate (140 channels) is driven by NISA-boom queries. With 250 or more baseline channels, it falls to 0.12 or below, so typical new uploaders rarely hit. | `{"base_channel_hit_rate": 0.18654434250764526, "base_channels": 1308}` |
| asset_building:llm:2026-11-26T21:38:51Z:3 | refuted | Japanese asset-building's typical upload is too small to monetise. With 400 or more baseline videos, the baseline median falls to 800 views or below, down from about 1,130. | `{"base_median": 1424.0, "base_videos": 1818}` |
| asset_building:llm:2026-11-27T21:22:32Z:2 | refuted | Japanese asset-building looks open today (top-3 share 0.27), but NISA-era demand is consolidating. With 200 or more hit channels sampled, the top-3 share rises to 0.35 or above. | `{"top3_share": 0.12269118246159648, "channels_with_hits": 372}` |
| asset_building:llm:2026-12-05T17:25:40Z:4 | refuted | Japanese asset-building's 0.22 channel-level hit rate is driven by NISA-boom queries. With 450 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.18654434250764526, "base_channels": 1308}` |
| biology_nature:llm:2026-11-24T22:30:39Z:5 | refuted | Biology/nature's 24 replicable new channels sit on low typical demand. With 300 or more baseline videos, the baseline median stays at or below 1,000 views. | `{"base_median": 1123, "base_videos": 1405}` |
| biology_nature:llm:2026-11-27T21:22:32Z:5 | refuted | Biology/nature's 21 replicable new channels are survivors. With 300 or more baseline channels, the channel-level hit rate falls to 0.10 or below, down from 0.15. | `{"base_channel_hit_rate": 0.16429353778751368, "base_channels": 913}` |
| comparison_data:llm:2026-11-22T19:44:52Z:3 | refuted | Comparison/data videos are winner-take-most. With 60 or more hit channels sampled, the top-3 share stays at 0.70 or above, despite 16 replicable small channels. | `{"top3_share": 0.6356210547756495, "channels_with_hits": 111}` |
| comparison_data:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6356210547756495, "channels_with_hits": 111}` |
| cooking:llm:2026-11-23T08:32:16Z:1 | refuted | Cooking's high baseline (hit rate 0.39, median about 29k) reflects incumbents. With more audits, replicable new channels stay at 6 or fewer, meaning new entrants rarely break in. | `{"replicable_new_channels": 31, "audited_channels": 554}` |
| cooking:llm:2026-11-23T08:34:44Z:5 | refuted | Cooking's strong baseline belongs to incumbents. Even with 120 or more channels audited, replicable new channels stay at 8 or fewer, meaning newcomers rarely break in. | `{"replicable_new_channels": 31, "audited_channels": 554}` |
| cozy_life:llm:2026-12-05T17:25:40Z:1 | refuted | Cozy life's 0.20 base hit rate will not hold. With 600 or more baseline videos, including Chinese and Japanese slow-living uploads, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.21, "base_videos": 1700}` |
| drama_story:llm:2026-11-25T18:50:32Z:3 | refuted | Drama story's hits are winner-take-most. With 100 or more hit channels sampled, the top-3 share rises to 0.55 or above, eroding the room for a new channel. | `{"top3_share": 0.11056071223710101, "channels_with_hits": 808}` |
| economics:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05660377358490566, "base_channels": 53}` |
| gaming_lore:llm:2026-11-24T19:33:10Z:4 | refuted | Gaming lore's replicable success belongs to incumbents. Even with 100 or more audited channels, replicable new channels stay at 10 or fewer. | `{"replicable_new_channels": 23, "audited_channels": 323}` |
| grooming_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0872093023255814, "base_channels": 172}` |
| grooming_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 15}` |
| grooming_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7069870253180541, "channels_with_hits": 15}` |
| history:llm:2026-11-24T22:30:39Z:1 | refuted | History's 56 replicable new channels hide weak typical economics. With 400 or more baseline videos, the baseline median stays at or below 600 views, so a typical new history upload does not monetise. | `{"base_median": 849, "base_videos": 1429}` |
| history:llm:2026-11-25T21:45:41Z:5 | refuted | History's 66 replicable new channels are survivors of a crowded field. With 450 or more baseline channels, the channel-level hit rate falls to 0.12 or below. | `{"base_channel_hit_rate": 0.17939282428702852, "base_channels": 1087}` |
| history:llm:2026-11-26T18:36:22Z:3 | refuted | History's 0.20 base hit rate is inflated by popular-topic queries. With 550 or more baseline videos, including obscure-topic and non-English queries, it falls to 0.12 or below. | `{"base_hit_rate": 0.15325402379286215, "base_videos": 1429}` |
| history:llm:2026-11-27T21:22:32Z:4 | refuted | History's 259 replicable channels overstate repeatability. With 550 or more audited channels, including Spanish and obscure-topic queries, the replicable rate falls to 0.45 or below, down from 0.58. That would mean many history hits are one-offs. | `{"replicable_rate": 0.5642256902761105, "audited_channels": 833}` |
| history:llm:2026-12-05T17:25:40Z:3 | refuted | History looks fragmented, but its demand is actually concentrated. With 600 or more hit channels sampled, the top-3 share rises to 0.35 or above, leaving less room for a new channel. | `{"top3_share": 0.14895491593137553, "channels_with_hits": 899}` |
| horror_mystery:llm:2026-11-22T09:49:53Z:4 | refuted | Horror/mystery is a refuted niche for newcomers: even with a larger baseline, the hit rate stays at or below 6%, despite a 0.72 replicable rate among hit channels. | `{"base_hit_rate": 0.09333333333333334, "base_videos": 150}` |
| kids_edu:llm:2026-11-24T19:33:10Z:5 | refuted | Kids education's huge medians belong to incumbents. With 50 or more audited channels, replicable small channels stay at 2 or fewer, making it a closed market. | `{"replicable_small_channels": 17, "audited_channels": 132}` |
| kids_edu:llm:2026-12-05T17:25:40Z:5 | refuted | Kids education's huge medians belong to incumbents. With 90 or more audited channels, replicable new channels stay at 8 or fewer, so the market is effectively closed to a new channel. | `{"replicable_new_channels": 17, "audited_channels": 132}` |
| korea_misc:repl | refuted | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.23943661971830985, "audited_channels": 71}` |
| language_learning:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06666666666666667, "base_channels": 45}` |
| maps_geo:llm:2026-11-22T16:20:55Z:5 | refuted | Maps/geo hits are concentrated among a few incumbents. With a broader hit-channel sample, the top-3 share rises to 0.55 or more. | `{"top3_share": 0.140091315373663, "channels_with_hits": 386}` |
| mens_sexual_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.06375, "base_channels": 800}` |
| midlife_men:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09803921568627451, "base_channels": 102}` |
| midlife_men:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 13}` |
| midlife_men:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.8358153796312354, "channels_with_hits": 13}` |
| personal_finance:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.021739130434782608, "base_channels": 46}` |
| philosophy:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 0, "audited_channels": 17}` |
| psychology:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05394736842105263, "base_channels": 760}` |
| relationships_dating:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05485232067510549, "base_channels": 711}` |
| relaxing_visual:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 15}` |
| relaxing_visual:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.7065464440449453, "channels_with_hits": 15}` |
| science:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.08258381030253475, "base_channels": 1223}` |
| scifi_story:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.09433962264150944, "base_channels": 106}` |
| sex_trivia_edu:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0728476821192053, "base_channels": 755}` |
| side_income:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.0392156862745098, "base_channels": 102}` |
| sleep_health:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.05603448275862069, "base_channels": 232}` |
| sleep_health:open | refuted | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.6601542314536627, "channels_with_hits": 46}` |
| space:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07192254495159059, "base_channels": 723}` |
| sports_story:entry | refuted | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 1, "audited_channels": 22}` |
| tech_explain:base | refuted | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.07317073170731707, "base_channels": 41}` |
| travel_culture:llm:2026-11-23T23:57:43Z:2 | refuted | Travel/culture looks open (23 replicable small channels), but demand is actually concentrated. With 70 or more hit channels sampled, the top-3 share stays at 0.50 or above. | `{"top3_share": 0.33621664492607634, "channels_with_hits": 156}` |
| trivia:llm:2026-11-22T16:20:55Z:2 | refuted | Japanese trivia's 17 replicable small channels do not generalize. The channel-level baseline hit rate is 10% or less when sampled broadly. | `{"base_channel_hit_rate": 0.3325301204819277, "base_channels": 1245}` |
| trivia:llm:2026-11-26T21:38:51Z:2 | refuted | Japanese trivia's 0.25 channel-level baseline hit rate (142 channels) is inflated by popular 雑学 queries. With 220 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.3325301204819277, "base_channels": 1245}` |
| trivia:llm:2026-11-27T18:23:43Z:4 | refuted | Trivia's 0.30 channel-level baseline hit rate is inflated by popular Japanese 雑学 queries. With 260 or more baseline channels, including English and Hindi fact channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.3325301204819277, "base_channels": 1245}` |
| trivia:llm:2026-11-27T21:22:32Z:1 | refuted | Trivia's 0.26 video-level base hit rate (248 videos) is inflated by popular Japanese 雑学 queries. With 350 or more baseline videos, including Hindi and English fact content, the base hit rate falls to 0.15 or below. | `{"base_hit_rate": 0.31840796019900497, "base_videos": 1608}` |
| trivia:llm:2026-12-05T17:25:40Z:0 | refuted | Trivia's 0.42 base hit rate comes from popular Japanese 雑学 queries. With 500 or more baseline videos, including Hindi and English fact uploads, the base hit rate falls to 0.25 or below, so typical trivia uploads rarely hit. | `{"base_hit_rate": 0.31840796019900497, "base_videos": 1608}` |
| trivia:llm:2026-12-06T17:23:12Z:0 | refuted | Trivia's 0.48 base hit rate (436 videos) is inflated by popular Japanese 雑学 queries. With 600 or more baseline videos, including Hindi and Portuguese fact uploads, the base hit rate falls to 0.30 or below. | `{"base_hit_rate": 0.31840796019900497, "base_videos": 1608}` |
| true_crime:llm:2026-11-22T19:44:52Z:1 | refuted | True crime's 0.94 replicable rate belongs to incumbents. Even with a larger audit, 3 or fewer replicable channels are new, so a new AI-assisted channel faces a closed market. | `{"replicable_new_channels": 14, "audited_channels": 161}` |
| ai_film:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.2073170731707317, "base_channels": 82}` |
| ai_film:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 73, "audited_channels": 445}` |
| ai_film:llm:2026-12-05T17:25:40Z:2 | supported | AI film's replicability is eroding as generation tools spread. With 250 or more audited channels, the replicable rate falls to 0.45 or below, so most AI-film hits are one-offs. | `{"replicable_rate": 0.44269662921348313, "audited_channels": 445}` |
| ai_film:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.11087354794264817, "channels_with_hits": 464}` |
| ai_film:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.44269662921348313, "audited_channels": 445}` |
| ai_news_tools:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.19148936170212766, "base_channels": 47}` |
| ai_news_tools:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 2, "audited_channels": 160}` |
| ai_news_tools:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3177287812318309, "channels_with_hits": 167}` |
| ai_news_tools:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.45625, "audited_channels": 160}` |
| asmr_process:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 6, "audited_channels": 51}` |
| asmr_process:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5034108405009843, "channels_with_hits": 60}` |
| asmr_process:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3333333333333333, "audited_channels": 51}` |
| asset_building:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.18654434250764526, "base_channels": 1308}` |
| asset_building:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 45, "audited_channels": 342}` |
| asset_building:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.12269118246159648, "channels_with_hits": 372}` |
| asset_building:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6783625730994152, "audited_channels": 342}` |
| aviation_military:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 52, "audited_channels": 322}` |
| aviation_military:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.13713786162698838, "channels_with_hits": 374}` |
| aviation_military:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5062111801242236, "audited_channels": 322}` |
| biology_nature:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.16429353778751368, "base_channels": 913}` |
| biology_nature:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 40, "audited_channels": 203}` |
| biology_nature:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.145460137732616, "channels_with_hits": 222}` |
| biology_nature:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4876847290640394, "audited_channels": 203}` |
| cars_machines:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 60}` |
| cars_machines:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3615996287395595, "channels_with_hits": 61}` |
| cars_machines:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.36666666666666664, "audited_channels": 60}` |
| comparison_data:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 15, "audited_channels": 103}` |
| comparison_data:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5048543689320388, "audited_channels": 103}` |
| cooking:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.4166666666666667, "base_channels": 48}` |
| cooking:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 31, "audited_channels": 554}` |
| cooking:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.12096695292525587, "channels_with_hits": 577}` |
| cooking:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7057761732851986, "audited_channels": 554}` |
| cozy_life:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20387596899224805, "base_channels": 1290}` |
| cozy_life:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 62, "audited_channels": 322}` |
| cozy_life:llm:2026-11-22T09:49:53Z:2 | supported | Cozy life's channel-level baseline hit rate stays at or above 0.18 when the baseline is expanded beyond about 100 channels. A drop would mean the 24 replicable new channels are outliers. | `{"base_channel_hit_rate": 0.20387596899224805, "base_channels": 1290}` |
| cozy_life:llm:2026-11-22T16:20:55Z:4 | supported | Cozy life's typical views are too low to monetize. The baseline median stays at or below 5,000 views once the sample is expanded. | `{"base_median": 1640.5, "base_videos": 1700}` |
| cozy_life:llm:2026-11-23T08:34:44Z:2 | supported | Cozy life hits are frequent but small. With 250 or more baseline videos, the median view count stays at or below 2,000, too low to monetise an AI-assisted channel. | `{"base_median": 1640.5, "base_videos": 1700}` |
| cozy_life:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.12091963791015375, "channels_with_hits": 367}` |
| cozy_life:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.577639751552795, "audited_channels": 322}` |
| de_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 33}` |
| de_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4011599557062107, "channels_with_hits": 38}` |
| de_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5454545454545454, "audited_channels": 33}` |
| diy_craft:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.20481927710843373, "base_channels": 83}` |
| diy_craft:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 42, "audited_channels": 228}` |
| diy_craft:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1872799606135035, "channels_with_hits": 238}` |
| diy_craft:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5350877192982456, "audited_channels": 228}` |
| drama_story:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.41346153846153844, "base_channels": 104}` |
| drama_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 165, "audited_channels": 740}` |
| drama_story:llm:2026-11-22T09:49:53Z:1 | supported | Drama story's high baseline hit rate (0.46) is not driven by a few incumbents: with a larger audit, at least 10 replicable channels are new channels. | `{"replicable_new_channels": 165, "audited_channels": 740}` |
| drama_story:llm:2026-11-23T23:57:43Z:4 | supported | Drama story's high hit rate is already attracting AI-assisted competitors. With 60 or more audited channels, at least 5 show AI signals, eroding the edge for a new AI channel. | `{"ai_signal_channels": 7, "audited_channels": 740}` |
| drama_story:llm:2026-11-25T21:45:41Z:3 | supported | Drama story's 0.80 replicable rate is inflated by a small audit (61 channels). With 100 or more audited channels, the replicable rate falls to 0.65 or below, meaning many hit channels are one-off viral successes. | `{"replicable_rate": 0.6229729729729729, "audited_channels": 740}` |
| drama_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.11056071223710101, "channels_with_hits": 808}` |
| drama_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6229729729729729, "audited_channels": 740}` |
| economics:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 31}` |
| economics:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3745586260646122, "channels_with_hits": 40}` |
| economics:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6774193548387096, "audited_channels": 31}` |
| fr_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 93}` |
| fr_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.235834917565123, "channels_with_hits": 107}` |
| fr_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5806451612903226, "audited_channels": 93}` |
| gaming_lore:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 323}` |
| gaming_lore:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16478072355714507, "channels_with_hits": 346}` |
| gaming_lore:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.7027863777089783, "audited_channels": 323}` |
| grooming_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4, "audited_channels": 15}` |
| health_body:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 13, "audited_channels": 90}` |
| health_body:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3289298620705878, "channels_with_hits": 95}` |
| health_body:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4444444444444444, "audited_channels": 90}` |
| history:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.17939282428702852, "base_channels": 1087}` |
| history:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 139, "audited_channels": 833}` |
| history:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.14895491593137553, "channels_with_hits": 899}` |
| history:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5642256902761105, "audited_channels": 833}` |
| horror_mystery:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.1037037037037037, "base_channels": 135}` |
| horror_mystery:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 48, "audited_channels": 310}` |
| horror_mystery:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.27367916504729217, "channels_with_hits": 338}` |
| horror_mystery:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5838709677419355, "audited_channels": 310}` |
| indonesia_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 149, "audited_channels": 800}` |
| indonesia_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.07851825699753953, "channels_with_hits": 871}` |
| indonesia_misc:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.67375, "audited_channels": 800}` |
| infrastructure:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.12307692307692308, "base_channels": 65}` |
| infrastructure:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 14, "audited_channels": 84}` |
| infrastructure:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.26479359046575895, "channels_with_hits": 91}` |
| infrastructure:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.39285714285714285, "audited_channels": 84}` |
| kids_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 17, "audited_channels": 132}` |
| kids_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.35722505480644784, "channels_with_hits": 141}` |
| kids_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.75, "audited_channels": 132}` |
| korea_misc:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 4, "audited_channels": 71}` |
| korea_misc:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.3865641442152392, "channels_with_hits": 77}` |
| language_learning:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 23, "audited_channels": 154}` |
| language_learning:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.4126760221636383, "channels_with_hits": 168}` |
| language_learning:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.525974025974026, "audited_channels": 154}` |
| maps_geo:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.11764705882352941, "base_channels": 68}` |
| maps_geo:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 55, "audited_channels": 319}` |
| maps_geo:llm:2026-11-22T09:49:53Z:5 | supported | Maps/geo demand is not concentrated: with more hit channels sampled, the top-3 share stays at or below 0.45. | `{"top3_share": 0.140091315373663, "channels_with_hits": 386}` |
| maps_geo:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.140091315373663, "channels_with_hits": 386}` |
| maps_geo:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5768025078369906, "audited_channels": 319}` |
| math_logic:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.225, "base_channels": 40}` |
| math_logic:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 7, "audited_channels": 88}` |
| math_logic:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.2602888479210473, "channels_with_hits": 114}` |
| math_logic:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.48863636363636365, "audited_channels": 88}` |
| mens_sexual_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 5, "audited_channels": 177}` |
| mens_sexual_health:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.24369544192098969, "channels_with_hits": 203}` |
| mens_sexual_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4124293785310734, "audited_channels": 177}` |
| midlife_men:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5384615384615384, "audited_channels": 13}` |
| personal_finance:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 52}` |
| personal_finance:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5953323699139893, "channels_with_hits": 57}` |
| personal_finance:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.46153846153846156, "audited_channels": 52}` |
| philosophy:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.41481657719199705, "channels_with_hits": 19}` |
| philosophy:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.29411764705882354, "audited_channels": 17}` |
| psychology:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 14, "audited_channels": 95}` |
| psychology:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.26354200625754737, "channels_with_hits": 98}` |
| psychology:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.4105263157894737, "audited_channels": 95}` |
| relationships_dating:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 8, "audited_channels": 66}` |
| relationships_dating:llm:2026-11-24T08:17:19Z:4 | supported | Relationships/dating's 0.30 channel-level hit rate, measured on 60 channels, is inflated. With 100 or more baseline channels, it falls to 0.15 or below. | `{"base_channel_hit_rate": 0.05485232067510549, "base_channels": 711}` |
| relationships_dating:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.24426781355732333, "channels_with_hits": 80}` |
| relationships_dating:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.2727272727272727, "audited_channels": 66}` |
| relaxing_visual:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3333333333333333, "audited_channels": 15}` |
| religion_myth:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 25, "audited_channels": 208}` |
| religion_myth:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.27752692395419254, "channels_with_hits": 219}` |
| religion_myth:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5144230769230769, "audited_channels": 208}` |
| science:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 31, "audited_channels": 233}` |
| science:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.228957443734533, "channels_with_hits": 244}` |
| science:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3776824034334764, "audited_channels": 233}` |
| scifi_story:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 43, "audited_channels": 229}` |
| scifi_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.15743850884538038, "channels_with_hits": 235}` |
| scifi_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.44541484716157204, "audited_channels": 229}` |
| sex_trivia_edu:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 14, "audited_channels": 130}` |
| sex_trivia_edu:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.254025486321249, "channels_with_hits": 151}` |
| sex_trivia_edu:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.3384615384615385, "audited_channels": 130}` |
| sleep_health:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 3, "audited_channels": 35}` |
| sleep_health:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5714285714285714, "audited_channels": 35}` |
| space:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 9, "audited_channels": 97}` |
| space:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.32724270404468936, "channels_with_hits": 99}` |
| space:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5567010309278351, "audited_channels": 97}` |
| sports_story:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.5759041941214827, "channels_with_hits": 25}` |
| sports_story:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5, "audited_channels": 22}` |
| tech_explain:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 10, "audited_channels": 106}` |
| tech_explain:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.1969391175705271, "channels_with_hits": 114}` |
| tech_explain:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5754716981132075, "audited_channels": 106}` |
| travel_culture:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 28, "audited_channels": 140}` |
| travel_culture:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.33621664492607634, "channels_with_hits": 156}` |
| travel_culture:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5857142857142857, "audited_channels": 140}` |
| trivia:base | supported | 新着投稿の標本(生存者バイアス補正)でも、5万再生に届くチャンネルが10%以上ある | `{"base_channel_hit_rate": 0.3325301204819277, "base_channels": 1245}` |
| trivia:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 78, "audited_channels": 561}` |
| trivia:llm:2026-11-22T09:49:53Z:3 | supported | Japanese trivia's low concentration and 17 replicable small channels translate into a baseline hit rate of at least 10%. Otherwise, hits are rare among typical uploaders. | `{"base_hit_rate": 0.31840796019900497, "base_videos": 1608}` |
| trivia:llm:2026-12-06T20:39:21Z:0 | supported | Trivia's 32k baseline median comes from popular Japanese 雑学 queries. With 600 or more baseline videos, including Spanish and Hindi fact uploads, the baseline median falls to 10,000 views or below. That would mean a typical upload earns far less than the hit rate suggests. | `{"base_median": 1672.0, "base_videos": 1608}` |
| trivia:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.10776743718108639, "channels_with_hits": 614}` |
| trivia:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.5953654188948306, "audited_channels": 561}` |
| true_crime:entry | supported | 新規チャンネル(開設365日以内)でも再現性ある成功が複数存在する | `{"replicable_new_channels": 14, "audited_channels": 161}` |
| true_crime:open | supported | 上位3チャンネルがヒット再生の60%未満(寡占ではない) | `{"top3_share": 0.16566582174341135, "channels_with_hits": 216}` |
| true_crime:repl | supported | 監査済みヒットチャンネルの25%以上が単発でなく再現性を持つ | `{"replicable_rate": 0.6894409937888198, "audited_channels": 161}` |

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

`{"error": "BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Cie4q7NqaV9ZWK13JcX6B, path: /v1/messages, type: invalid_request_error)')"}`

## 直近エラー

- 2027-01-02T18:31:00Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011Cie4q7NqaV9ZWK13JcX6B, path: /v1/messa
- 2027-01-02T18:29:49Z `audit:UCdO-VBmT3zRDSdwt8hVxUvg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T18:29:10Z `audit:UCn3hWodlgKyWnAJJd7uotsw` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T18:28:50Z `audit:UCPlnPyk5cmeDdau-eCyBbvg` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T18:28:00Z `audit:UC3tHTNavYzsPQ2KJhQoBPoA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T15:35:21Z `llm` BadRequestError('400 Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits. (request_id: req_011CidqSEfjFSmrsbPHd7XPj, path: /v1/messa
- 2027-01-02T15:32:48Z `audit:UClrSiqwRgcVKRRKfmGhMALA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T15:29:15Z `audit:UCZDEjOPQygCDYs2-VeFK3zQ` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T15:26:24Z `audit:UCbVWUv-rKwDwEsLNRpEnHbA` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
- 2027-01-02T15:26:10Z `audit:UCh0wKdv77v53H1DJhPwttaw` ApiError("404 The playlist identified with the request's <code>playlistId</code> parameter cannot be found. ['playlistNotFound']")
