# Slide 05 投資不足風險分岔圖資料紀錄

## 用途

本檔記錄 `site.html` Slide 5「投資風險不是一種，而是兩種」右側 Underinvestment Risk 分岔圖的資料來源與終點數值。該圖用來和左側 NDX 2000-2015 歷史衝擊圖形成對照：

- 左側：Liquidity Risk，低點被迫出局。
- 右側：Underinvestment Risk，近 40 年長期曝險不足導致終點資產層級落後。

## 資料來源

分岔圖使用 `raw_data/02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Lump_Sum/` 內的 Since Inception Annual Full Rebalancing lump-sum workbook。起始日為 1985-09-30，起始資產為 $10,000，最新日期為 2025-07-14，約 40 年。

| 線條 | 來源檔案 | 欄位 | 起始值 | 2025-07-14 最新值 |
| :--- | :--- | :--- | :--- | :--- |
| 100% QQQ | `100AFR_LumpSum_v5.xlsx` | Q `total assets` | 1985-09-30：$10,000 | $2,095,432.68 |
| 70/30 QQQ/BOXX | `703AFR_LumpSum_v5.xlsx` | Q `total assets` | 1985-09-30：$10,000 | $844,591.60 |
| 60/40 QQQ/BOXX | 同一份 Since Inception 週資料與 Annual Full Rebalancing 公式重算 | Q `total assets` 同口徑 | 1985-09-30：$10,000 | $586,195.87 |
| 100% BOXX | `001AFR_LumpSum_v5.xlsx` | Q `total assets` | 1985-09-30：$10,000 | $32,546.29 |

## 投影片使用方式

- Slide tag：`S05`
- 圖表位置：Slide 5 下半部右側。
- 圖表形式：內嵌 SVG 折線圖，不新增獨立圖片檔。
- 資料頻率：使用每年年末點，加上 1985-09-30 起始點與 2025-07-14 最新點。
- 備註：資料夾內沒有現成 `604AFR_LumpSum` 檔，因此 60/40 線使用相同 workbook 的 NDX 與 Bills 週資料、相同 Annual Full Rebalancing 規則重算；100%、70/30、100% BOXX 終點值已與既有 workbook 快取值核對。

## 講法提醒

這張圖不是要說「股票比例越高越好」，而是要補上第二種風險：如果為了避免短期波動而長期曝險太低，40 年後可能不是安全，而是資產終點差了一個層級。左側 NDX 圖提醒不能在低點被迫出局；右側分岔圖提醒不能把碰撞截面縮得太小。
