# Raw Data Slide Evidence Index

這份索引用來標註 `raw_data/` 裡的資料和 `site.html` 投影片之間的關係。資料本體已依用途整理成幾個大類；仍然避免為每張投影片拆獨立資料夾，改用本索引標註 `S01` 到 `S21` 這類 slide tag，讓資料夾保持簡潔，同時知道每個檔案支撐哪一頁。

## How To Use

0. 若只是想先用視覺方式認識資料夾內容，可先打開 [index.html](<index.html>)；本檔仍是正式的投影片證據索引。
1. 先看「Slide Evidence Map」，找到某一頁投影片需要哪些 raw data 佐證。
2. 再看「File-to-Slide Index」，確認某個檔案目前被哪些投影片使用。
3. 新增 raw data 時，請在本檔補一列，標註 slide tag、用途與證據狀態。
4. 如果 `site.html` 直接嵌入某個 workbook 的數據，請寫清楚來源檔、工作表或欄位，避免下一位 AI 只看畫面而不知道數字從哪裡來。

證據狀態：

- **核心**：已直接支撐投影片敘事、圖表或互動。
- **補充**：可作為口頭說明或延伸背景。
- **待補**：投影片已有主張，但仍需要補官方文件、原始文獻或更完整資料。

## Folder Categories

| 資料夾 | 內容 |
| :--- | :--- |
| `01_文獻與法規/` | PDF 文獻、法規案例、長期市場背景、學習與隨機性素材。 |
| `02_模型與數據/` | QQQ/QLD/BOXX 工作簿、SOX 指數資料、退休金 Monte Carlo 模型。 |
| `03_展示用模型與素材/` | 主簡報直接展示或引用的圖表、截圖與投影片資料紀錄。 |
| `99_暫存與系統檔/` | Excel 暫存檔等不應作為正式來源的檔案。 |

## Slide Evidence Map

| Slide | 投影片主題 | 主要 raw data 佐證 | 用途 | 狀態 |
| :--- | :--- | :--- | :--- | :--- |
| S01 | 法律與教學聲明 | [01_文獻與法規/法規與案例/Slide01_法規來源.md](<01_文獻與法規/法規與案例/Slide01_法規來源.md>) | 收錄全國法規資料庫與金管會主管法規系統的《證券投資信託及顧問法》官方連結，包含全文、第 4 條與第 107 條。 | 核心 |
| S02 | 投顧邊界實務案例 | [01_文獻與法規/法規與案例/Slide02_投顧案例_釋字634.md](<01_文獻與法規/法規與案例/Slide02_投顧案例_釋字634.md>) | 以進豐聯合法律事務所整理的案例與司法院釋字第 634 號，說明一般性證券投資訊息與個別有價證券分析/推介建議的界線。 | 核心 |
| S03 | 什麼是投資？與投機的差異 | 主要依 `admin/transcript.md` 概念定義對照，不放入 raw data | 定義投機（短期套利）與投資（生產力資產）的本質差異。 | 補充 |
| S04 | 財務自由的真諦與計算 | 主要依 `admin/transcript.md` 公式試算，不放入 raw data | 計算公式：所需資產 = 年支出 ÷ 安全提領率 (2%)。降低生活開支可降低財務自由門檻。 | 補充 |
| S05 | 金融與市場結構：初級與次級市場 | 主要為金融市場學術定義，不放入 raw data | 說明初級（IPO、增資）與次級（交易、流動性）市場對應關係與流動性價值。 | 補充 |
| S06 | 貨幣的本質與法幣信用 | 主要為信用本位學術定義，不放入 raw data | 說明貨幣本質為記帳欠條（IOU），法幣信用以國家整體資產與 GDP 為擔保，以及金本位的歷史局限。 | 補充 |
| S07 | 去中心化與挖礦的代價 | 主要為去中心化記帳學術定義，不放入 raw data | 說明區塊鏈挖礦能耗代價與系統面臨的協作/信任成本。 | 補充 |
| S08 | 核心成立條件 | 主要為本模型核心成立條件，不放入 raw data | 說明 10 個底層成立條件（如配置生產力資產、策略雙風險控制等）。 | 補充 |
| S09 | 邊界條件與最終聲明 | 主要為邊界參數與系統死亡邊界，不放入 raw data | 說明 10 個極端生存邊界限制與維持率 160%/130% 的安全範圍及最終生存聲明。 | 補充 |
| S10 | 為什麼是這堂課 | 主要依 `admin/transcript.md` 的個人敘事，不放入 raw data | 這頁是講者心路歷程，不一定需要 raw data；若未來加入文章或截圖，可在此補標註。 | 補充 |
| S11 | 投資最大風險是什麼 | 主要依 `admin/transcript.md` 的提問揭示，不放入 raw data | 提問：投資最慘會多慘？揭示「被迫出局」與「曝險不足」兩種結果。 | 補充 |
| S12 | 投資風險不是一種，而是兩種 | [03_展示用模型與素材/投影片圖表/dotComBubble_NDX.png](<03_展示用模型與素材/投影片圖表/dotComBubble_NDX.png>)、[03_展示用模型與素材/投影片圖表/Slide05_投資不足分岔圖.md](<03_展示用模型與素材/投影片圖表/Slide05_投資不足分岔圖.md>)、[02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Lump_Sum/100AFR_LumpSum_v5.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Lump_Sum/100AFR_LumpSum_v5.xlsx>)、[703AFR_LumpSum_v5.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Lump_Sum/703AFR_LumpSum_v5.xlsx>)、[001AFR_LumpSum_v5.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Lump_Sum/001AFR_LumpSum_v5.xlsx>) | 左側用 dot-com bubble 的 NDX 高點後長期回撤說明流動性風險；右側用 100% QQQ、70/30、60/40、100% BOXX 的 1985-2025 近 40 年資產分岔圖說明投資不足風險。 | 核心 |
| S13 | 科學理財是在兩種風險之間找平衡 | [02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Annual_allocation/703(SI)_AFR_v2.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/Annual_allocation/703(SI)_AFR_v2.xlsx>)、[02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/Since_Inception/Annual_allocation每年提撥/703_APR_SI_CR_v4.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/Since_Inception/Annual_allocation每年提撥/703_APR_SI_CR_v4.xlsx>) | 支撐長期持續參與市場、避免低曝險導致人生後期資產不足的概念。 | 補充 |
| S14 | 進入模型前，送老師的研究工具與學習法 | [01_文獻與法規/學習與隨機性/人生努力也沒用？科學家破解為什麼比你笨的人卻比你成功！魯蛇真的比較衰？2022搞笑諾貝爾獎 1.md](<01_文獻與法規/學習與隨機性/人生努力也沒用？科學家破解為什麼比你笨的人卻比你成功！魯蛇真的比較衰？2022搞笑諾貝爾獎 1.md>)、[02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md](<02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md>) | 用於連接隨機性、運氣、AI 工具，並引入螺旋式教育、間隔重複與主動回想的學習理論。 | 補充 |
| S15 | 質押借貸壓力測試 | [02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/703AFR_2000_CR_v3.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/703AFR_2000_CR_v3.xlsx>)、[604AFR_2000_CR_v3.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/604AFR_2000_CR_v3.xlsx>)、[001AFR_2000_CR_v3.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/001AFR_2000_CR_v3.xlsx>)、[703_APR_2000_CR_v4.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/post-2000/Annual_allocation每年提撥/703_APR_2000_CR_v4.xlsx>) | `site.html` Slide 15 目前直接嵌入這些 workbook 的年度資料。核心欄位是 Q `total assets`、R `liabilities(-)`、S `maintenance ratio`。 | 核心 |
| S16 | 退休金制度：模型背後有制度選擇 | [02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md](<02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md>)、[02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx](<02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx>) | 支撐退休金 Monte Carlo 教學方式。112 年新制教師退休金制度與 401(k) 改革史仍需補官方或原始來源。 | 待補 |
| S17 | 蒙地卡羅的缺陷 | [02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx](<02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx>)、[02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/History/master_copy(2000)_v2.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/History/master_copy(2000)_v2.xlsx>) | 用 Monte Carlo workbook 說明抽樣模型，再用真實 2000 後壓力測試提醒模型可能過度樂觀或悲觀。 | 核心 |
| S18 | 壓力測試：如果買在 2000 年高點 | `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/`、`02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/post-2000/`、`02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/3Event-Driven_Rebalancing/post-2000/` | 用歷史高點買入後的長期壓力路徑，測試質押策略是否撐得過市場回撤。 | 核心 |
| S19 | 同一份資料，要做兩種模擬 | `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/Since_Inception/`、`02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/Since_Inception/`、`02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/3Event-Driven_Rebalancing/Since_Inception/` | 可作為 underinvestment 與 liquidity 兩種模型的對照資料池。 | 補充 |
| S20 | 投資的本質與言靈的力量 | [01_文獻與法規/市場歷史/Jeremy Siegel 2022.md](<01_文獻與法規/市場歷史/Jeremy Siegel 2022.md>)、[01_文獻與法規/市場歷史/Jeremy Siegel 2022.png](<01_文獻與法規/市場歷史/Jeremy Siegel 2022.png>)、[02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/README_v3_2026.docx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/README_v3_2026.docx>) | 支撐長期股票市場、資本形成、次級市場定價與人類成長敘事，融入「言靈」與「人類長期成長」信念。 | 補充 |
| S21 | 薪火相傳，生生不息 | [01_文獻與法規/市場歷史/Jeremy Siegel 2022.md](<01_文獻與法規/市場歷史/Jeremy Siegel 2022.md>) | 結尾主要是價值總結；raw data 僅作背景支撐。主題句固定為「薪火相傳，生生不息」。 | 補充 |

## File-to-Slide Index

| raw_data 檔案或資料群 | Slide Tags | 用途 | 狀態 |
| :--- | :--- | :--- | :--- |
| [01_文獻與法規/法規與案例/Slide01_法規來源.md](<01_文獻與法規/法規與案例/Slide01_法規來源.md>) | S01 | Slide 1 法律與教學聲明的官方法規出處，包含全國法規資料庫全文、第 4 條、第 107 條與金管會主管法規頁。 | 核心 |
| [01_文獻與法規/法規與案例/Slide02_投顧案例_釋字634.md](<01_文獻與法規/法規與案例/Slide02_投顧案例_釋字634.md>) | S02 | Slide 2 投顧邊界實務案例，記錄進豐聯合法律事務所案例、司法院釋字第 634 號與本研習的合規教學邊界。 | 核心 |
| [03_展示用模型與素材/投影片圖表/Slide05_投資不足分岔圖.md](<03_展示用模型與素材/投影片圖表/Slide05_投資不足分岔圖.md>) | S12 | Slide 12 右側 Underinvestment Risk 近 40 年分岔圖資料紀錄，包含 100% QQQ、70/30、60/40、100% BOXX 的來源、重算口徑與 2025 終點值。 | 核心 |
| [03_展示用模型與素材/投影片圖表/dotComBubble_NDX.png](<03_展示用模型與素材/投影片圖表/dotComBubble_NDX.png>) | S11, S12 | 使用者提供的 TradingView 截圖，呈現 dot-com bubble 時期 NDX（Nasdaq 100）高點後快速下跌與長期修復，用於佐證最大風險與流動性風險。 | 核心 |
| [02_模型與數據/三大指數整合分析/backend/market_indices_adj_close_from_sox_start.csv](<02_模型與數據/三大指數整合分析/backend/market_indices_adj_close_from_sox_start.csv>)、[market_indices_analysis_from_sox_start.csv](<02_模型與數據/三大指數整合分析/backend/market_indices_analysis_from_sox_start.csv>) 與 [market_indices_combined_source.md](<02_模型與數據/三大指數整合分析/backend/market_indices_combined_source.md>) | 待接入 | 以 SOX 第一週 `1994-05-02` 作共同起點，整合 NDX、SPX、SOX 三指數週資料。這些是後台中間資料，正式前台資料夾只保留 HTML、核心 CSV 與 `backend/`。 | 補充 |
| [02_模型與數據/三大指數整合分析/backtest_lab.html](<02_模型與數據/三大指數整合分析/backtest_lab.html>)、[portfolio_backtest_data_since_1985.csv](<02_模型與數據/三大指數整合分析/portfolio_backtest_data_since_1985.csv>)、[backend/calculation_guide.html](<02_模型與數據/三大指數整合分析/backend/calculation_guide.html>) 與 [backend/ai_handoff.md](<02_模型與數據/三大指數整合分析/backend/ai_handoff.md>) | 回測分析 | 真實美債利率（^IRX 扣經理費）折合週總報酬價格指數，並與 SPX/NDX/SOX 週資料對齊；同時合成 BOXX proxy 與扣除融資/經理費後的 QLD proxy。前台保留互動 HTML 與核心 CSV；後台保留腳本、運算說明與 AI 交接稿。 | 核心 |
| [02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo.csv](<02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo.csv>)、[02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo_adj_close.csv](<02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo_adj_close.csv>) 與 [02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo_source.md](<02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo_source.md>) | 待接入 | Yahoo Finance `^SPX` 週資料，期間 1927-12-26 至 2026-05-28，共 5,136 筆。原始檔保留 OHLCV；`*_adj_close.csv` 僅保留 `Date` 與 `Adj Close`，可供後續加入美股大盤、SPX/NDX/SOX 對照與長期風險模型。 | 補充 |
| [02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo.csv](<02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo.csv>)、[02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo_adj_close.csv](<02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo_adj_close.csv>) 與 [02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo_source.md](<02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo_source.md>) | 待接入 | Yahoo Finance `^NDX` 週資料，期間 1985-09-30 至 2026-05-28，共 2,123 筆。原始檔保留 OHLCV；`*_adj_close.csv` 僅保留 `Date` 與 `Adj Close`，可供後續加入 Nasdaq 100、QQQ/SOX/NDX 對照與長期風險模型。 | 補充 |
| [02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo.csv](<02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo.csv>)、[02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo_adj_close.csv](<02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo_adj_close.csv>) 與 [02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo_source.md](<02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo_source.md>) | 待接入 | Yahoo Finance `^SOX` 週資料，期間 1994-05-02 至 2026-05-28，共 1,675 筆。原始檔保留 OHLCV；`*_adj_close.csv` 僅保留 `Date` 與 `Adj Close`，可供後續加入半導體指數、科技集中度或 QQQ/SOX/NDX 對照模型。 | 補充 |
| [02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/README_v3_2026.docx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/README_v3_2026.docx>) | S11, S12, S15, S20 | QQQ/QLD/BOXX 策略背景、質押模型與壓力測試說明。 | 核心 |
| [02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/ALLSummary.xlsx](<02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/ALLSummary.xlsx>) | S11, S15, S18 | 彙總不同策略結果，可支撐比較與選擇展示策略。 | 補充 |
| `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/` | S12, S15, S18 | Full rebalancing、2000 後、每年提撥或質押壓力測試資料。Slide 15 已使用 703/604/001 AFR。 | 核心 |
| `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/post-2000/Annual_allocation每年提撥/` | S15, S18 | Partial rebalancing、2000 後、每年提撥/質押壓力測試資料。Slide 15 已使用 703 APR。 | 核心 |
| `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/3Event-Driven_Rebalancing/post-2000/` | S18, S19 | 事件驅動再平衡策略，可用於後續比較不同再平衡規則。 | 補充 |
| `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/*/Since_Inception/` | S13, S19 | 長期起始資料，可支撐「投資不足風險」與長期曝險不足的討論。 | 補充 |
| [02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md](<02_模型與數據/退休金蒙特卡洛/金融建模32 蒙特卡洛模擬與退休金投資分析.md>) | S14, S16, S17 | YouTube/Monte Carlo 教學流程筆記，作為退休金模擬與 AI Agent 工具入口。 | 核心 |
| [02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx](<02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx>) | S16, S17 | 目前可用的退休金 Monte Carlo workbook，已修正 `#NAME?` 相容性問題。 | 核心 |
| `老王退休金蒙特卡洛模擬_修正版.xlsx` | S16, S17 | 第一版修正版，目前未在 `raw_data` 內；若日後找回，可放入 `02_模型與數據/退休金蒙特卡洛/` 作比較與備份。 | 補充 |
| [02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬.xlsx](<02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬.xlsx>) | S16, S17 | Gemini/原始版本，保留作問題追蹤，不建議直接展示。 | 補充 |
| [01_文獻與法規/學習與隨機性/人生努力也沒用？科學家破解為什麼比你笨的人卻比你成功！魯蛇真的比較衰？2022搞笑諾貝爾獎 1.md](<01_文獻與法規/學習與隨機性/人生努力也沒用？科學家破解為什麼比你笨的人卻比你成功！魯蛇真的比較衰？2022搞笑諾貝爾獎 1.md>) | S14 | 支撐隨機性、運氣與教育入口的補充素材。 | 補充 |
| [01_文獻與法規/市場歷史/Jeremy Siegel 2022.md](<01_文獻與法規/市場歷史/Jeremy Siegel 2022.md>) 與 [01_文獻與法規/市場歷史/Jeremy Siegel 2022.png](<01_文獻與法規/市場歷史/Jeremy Siegel 2022.png>) | S20, S21 | 長期市場回報、歷史資產表現與投資本質敘事的背景素材。 | 補充 |
| [03_展示用模型與素材/投影片圖表/Performance Summary - Sample Portfolio vs SPY.png](<03_展示用模型與素材/投影片圖表/Performance Summary - Sample Portfolio vs SPY.png>) | S15, S18 | 績效摘要圖片，可作為策略績效比較補充。若放進正式投影片，需標註資料來源與產生方式。 | 補充 |

## Current Direct Embed In `site.html`

Slide 15 目前已把以下 raw data 轉成前端 JavaScript 資料點：

- `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/703AFR_2000_CR_v3.xlsx`
- `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/604AFR_2000_CR_v3.xlsx`
- `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/1Full_Rebalancing/post-2000/Annual_allocation/001AFR_2000_CR_v3.xlsx`
- `02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/2Partial_Rebalancing/post-2000/Annual_allocation每年提撥/703_APR_2000_CR_v4.xlsx`

欄位定義：

- `total assets`：抵押池市值。
- `liabilities(-)`：質押取現本金加累積利息。
- `net worth`：`total assets - liabilities`，由前端或資料表計算。
- `maintenance ratio`：`total assets / liabilities`。
- 160% 維持率線：在金額圖上等於 `liabilities * 1.6`。
- 130% 強制處分線：在金額圖上等於 `liabilities * 1.3`。

## Data Gaps To Fill Later

| Slide | 待補資料 | 建議來源 |
| :--- | :--- | :--- |
| S01 | 若未來要逐字引用更多條文或子法，需再補對應官方頁面 | 全國法規資料庫、金管會主管法規系統 |
| S16 | 112 年新制教師退休金制度 | 教育部、銓敘部或官方退休基金文件 |
| S16 | 美國 401(k) 歷史爭議與制度修正 | IRS、Department of Labor、官方報告或學術文獻 |
| S20 | 初級市場、次級市場與資本形成的理論來源 | 金融市場教科書、交易所或學術文獻 |

## Rules For Future AI

- 新增 raw data 時，不要先拆資料夾；先在本索引標註 slide tag。
- 若一個檔案支撐多頁，請在 `Slide Tags` 欄位用逗號標註，例如 `S15, S18`。
- 若投影片使用 raw data 做成圖表，必須寫清楚來源檔、欄位、期間與前端是否已嵌入。
- 若某頁只是個人敘事或課堂結語，可以標為「補充」或「不需要 raw data」，不要硬塞資料。
- 若某頁有法規、退休制度、401(k) 等高風險事實，請優先補官方或一手來源，再把狀態從「待補」改為「核心」或「補充」。
