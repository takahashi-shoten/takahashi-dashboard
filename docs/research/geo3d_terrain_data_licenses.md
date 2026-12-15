# 3D地形データの商用利用・帰属表示の確認(geo3d、2026-12-01)
**確認済みの範囲と未確認を分ける。法的助言ではない。公開前に最終確認(オーナー承認の公開パッケージに含める)。**
## 使用中: AWS Terrain Tiles(Mapzen Terrain Tiles、AWS Open Data)
- 取得: `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`(認証不要、この環境から到達を実測。費用0円)。
- 根拠(一次情報、2026-12-01に取得): tilezen/joerd の `docs/data-sources.md` と `docs/attribution.md`。複数の公開データの合成で、**多くの提供元で帰属表示が必須**。
- 日本の範囲で使われる元データ(推定): グローバルの SRTM / GMTED2010(米国USGS)、海底は ETOPO1(NOAA)。**日本の個別データセットが使われているかは未確認**(上のデータ源一覧に日本の国土地理院データは見当たらない=SRTM等が該当する、という推定)。
- 必要な帰属表示(日本・世界の標高の場合の最小形): 「United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. / Global ETOPO1 terrain data U.S. National Oceanic and Atmospheric Administration」。他国(欧州EU-DEM、英国、豪州等)を使う映像では、attribution.md の該当行を足す。動画の説明欄+映像内クレジットに入れる。
- Mapzenのホスト型サービスを使う場合の追加表記(Mapzen)は、AWS上のタイルを使う場合の扱いが**未確認**。安全側で「Mapzen」も併記する。
- 商用利用の可否: SRTM/GMTED/NED/ETOPO1 は米国政府の成果物でパブリックドメイン(一般に知られる事実。**一次文書での照合は未実施**)。EU-DEM等は帰属条件つきで利用可。**要確認: AWS Open Data 側の利用規約**(registry.opendata.aws/terrain-tiles は、この環境から取得に失敗)。
## 今後の候補(未検証)
- 国土地理院 標高タイル(日本、10m/5m): 当環境から `cyberjapandata.gsi.go.jp` に到達できなかった(000)。Actions経由なら取得できる可能性。測量法・出典明記の条件は、取得時に確認。
- Copernicus GLO-30 / OpenTopography / 地球観測衛星画像: 未調査。
- 地図タイル(OSM等)・衛星画像は、帰属・規約が異なる。使う前に個別に確認。

## 追記 2026-12-03(Actions取得、`docs/projects/geo3d/data/*/license_probe.json`)
- **AWS Terrain Tiles**: AWS Open Data登録簿(registry.opendata.aws/terrain-tiles)のLicense欄が、joerdの `attribution.md`(上記の帰属表示)を指すことを確認 [公式ページ原文]。これで『AWS規約の原文未照合』のうち、ライセンスの所在は解消。商用利用の明示文言は同ページでは確認できず(未確認)。
- **Copernicus DEM GLO-30**: AWS登録簿とOpenTopographyの原文で『一般向けに無償、Copernicusライセンスの条件に従う』を確認 [公式ページ原文]。ライセンス本文(ESA PDF)はタイムアウトで未取得=商用利用・帰属の詳細は**未確認**。OpenTopographyの表記に『© DLR e.V. …』の帰属表示あり(全文未確認)。
- **国土地理院DEM**: タイルの取得は可(Actions)。規約ページはSSLエラーで未取得=**未確認**。公開動画への使用は、確認が済むまで行わない。
