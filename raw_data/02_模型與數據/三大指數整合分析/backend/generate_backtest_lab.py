import os
import csv
import json

def main():
    csv_file = "raw_data/02_模型與數據/三大指數整合分析/portfolio_backtest_data_since_1985.csv"
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found. Please run compile_backtest_data.py first.")
        return

    # Load CSV data
    data_points = []
    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if len(row) >= 7:
                date = row[0]
                spx = float(row[1]) if row[1] else None
                sox = float(row[2]) if row[2] else None
                ndx = float(row[3]) if row[3] else None
                yield_pct = float(row[4]) if row[4] else None
                boxx = float(row[5]) if row[5] else None
                qld = float(row[6]) if row[6] else None
                
                data_points.append({
                    "date": date,
                    "spx": spx,
                    "sox": sox,
                    "ndx": ndx,
                    "yield": yield_pct,
                    "boxx": boxx,
                    "qld": qld
                })

    # Read data into JSON string
    data_json = json.dumps(data_points, indent=2)

    # HTML content template with placeholder
    html_template = """<!DOCTYPE html>
<html lang="zh-TW" theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>資產配置與股票質押回測實驗室</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@300;400;500;700&family=Outfit:wght@300;400;500;700&display=swap" rel="stylesheet">
  
  <!-- Chart.js CDN -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <style>
    /* --- Everforest Inspired Eye-friendly Themes --- */
    :root[theme="dark"] {
      --bg-color: #1e2326;          /* 護眼森黑 */
      --card-bg: rgba(43, 51, 57, 0.75); /* 森黑卡片背景 */
      --card-border: rgba(255, 255, 255, 0.05);
      --card-hover-border: rgba(255, 255, 255, 0.12);
      
      --accent-cyan: #7fbbb3;       /* 柔和青綠 */
      --accent-blue: #7fbbb3;       /* 柔和藍 */
      --accent-green: #a7c080;      /* 柔和綠色 */
      --accent-gold: #dbbc7f;       /* 柔和金黃 */
      --accent-red: #e67e80;        /* 柔和紅 */
      --accent-orange: #e69875;     /* 柔和橘 */
      --accent-purple: #d39bb6;     /* 柔和紫 */
      
      --text-primary: #d3c6aa;      /* 暖乳白 */
      --text-secondary: #9da9a0;    /* 灰綠 */
      --text-muted: #707b75;        /* 靜音灰 */
      
      --glass-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
      --font-sans: 'Outfit', 'Noto Sans TC', sans-serif;
      --chart-grid: rgba(255, 255, 255, 0.03);
    }

    :root[theme="light"] {
      --bg-color: #f8f4ed;          /* 護眼紙白 (同 site.html 簡報背景) */
      --card-bg: rgba(255, 252, 246, 0.9); /* 暖白卡片背景 */
      --card-border: rgba(173, 134, 92, 0.15);
      --card-hover-border: rgba(173, 134, 92, 0.3);
      
      --accent-cyan: #3f7c68;       /* 經典綠 */
      --accent-blue: #486f9c;       /* 經典藍 */
      --accent-green: #3f7c68;      /* 經典綠 */
      --accent-gold: #ad865c;       /* 經典金 */
      --accent-red: #ad5147;        /* 經典紅 */
      --accent-orange: #ad865c;     
      --accent-purple: #6f618f;     /* 經典紫 */
      
      --text-primary: #202124;      /* 深灰色，非純黑 */
      --text-secondary: #72706c;    /* 中灰 */
      --text-muted: #a09e9a;        /* 淺灰 */
      
      --glass-shadow: 0 8px 24px rgba(69, 55, 37, 0.08);
      --font-sans: 'Outfit', 'Noto Sans TC', sans-serif;
      --chart-grid: rgba(32, 33, 36, 0.06);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background-color: var(--bg-color);
      color: var(--text-primary);
      font-family: var(--font-sans);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      position: relative;
      overflow-x: hidden;
      transition: background-color 0.3s ease, color 0.3s ease;
    }

    /* 柔和背景光暈，降低對比 */
    body::before {
      content: "";
      position: absolute;
      width: 600px;
      height: 600px;
      border-radius: 50%;
      pointer-events: none;
      z-index: 0;
      filter: blur(200px);
      opacity: 0.05;
      background: radial-gradient(circle, var(--accent-cyan) 0%, transparent 70%);
      top: -200px;
      left: -200px;
    }

    header {
      width: 100%;
      max-width: 1400px;
      margin: 0 auto;
      padding: 2rem 2rem 1rem;
      z-index: 10;
      position: relative;
      border-bottom: 1px solid var(--card-border);
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 1.5rem;
    }

    .header-left {
      flex-grow: 1;
    }

    header h1 {
      font-size: 1.8rem;
      color: var(--text-primary);
      margin-bottom: 0.4rem;
      font-weight: 700;
    }

    header h1 span {
      color: var(--accent-cyan);
      font-weight: 800;
    }

    header p {
      font-size: 0.95rem;
      color: var(--text-secondary);
      max-width: 900px;
      line-height: 1.5;
    }

    .theme-btn {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      color: var(--text-primary);
      padding: 0.5rem 1rem;
      border-radius: 8px;
      cursor: pointer;
      font-family: inherit;
      font-size: 0.85rem;
      font-weight: 500;
      transition: all 0.3s ease;
      display: flex;
      align-items: center;
      gap: 0.4rem;
      flex-shrink: 0;
      margin-top: 0.2rem;
      box-shadow: var(--glass-shadow);
    }
    
    .theme-btn:hover {
      border-color: var(--card-hover-border);
      background: rgba(255, 255, 255, 0.05);
    }

    .run-btn {
      background: var(--accent-green);
      border: 1px solid var(--accent-green);
      color: var(--bg-color);
      padding: 0.6rem;
      border-radius: 8px;
      cursor: pointer;
      font-family: inherit;
      font-size: 0.9rem;
      font-weight: 700;
      transition: all 0.3s ease;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 0.4rem;
      width: 100%;
      margin-top: 0.75rem;
      box-shadow: var(--glass-shadow);
    }
    
    .run-btn:hover {
      opacity: 0.9;
      transform: translateY(-1px);
    }

    .run-btn:active {
      transform: translateY(0);
    }


    main {
      width: 100%;
      max-width: 1400px;
      margin: 0 auto;
      padding: 1.5rem 2rem 3rem;
      display: grid;
      grid-template-columns: 380px 1fr;
      gap: 1.5rem;
      z-index: 10;
      position: relative;
      flex-grow: 1;
    }

    .control-panel {
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
    }

    .card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 1.25rem;
      box-shadow: var(--glass-shadow);
      display: flex;
      flex-direction: column;
      gap: 0.9rem;
      transition: background-color 0.3s ease, border-color 0.3s ease;
    }

    .card h3 {
      font-size: 0.98rem;
      font-weight: 600;
      color: var(--text-primary);
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      padding-bottom: 0.4rem;
      margin-bottom: 0.15rem;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 0.35rem 0.6rem;
      line-height: 1.28;
    }

    .bilingual-heading {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: baseline;
      column-gap: 0.35rem;
      row-gap: 0.08rem;
      min-width: 0;
    }

    .bilingual-heading .en {
      font-size: 0.95em;
    }

    .bilingual-heading .zh {
      color: var(--text-secondary);
      font-size: 0.86em;
      white-space: nowrap;
    }

    .bilingual-label {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: baseline;
      column-gap: 0.28rem;
      row-gap: 0.05rem;
      line-height: 1.28;
      min-width: 0;
    }

    .bilingual-label .en {
      font-size: 0.96em;
    }

    .bilingual-label .zh {
      color: var(--text-secondary);
      font-size: 0.88em;
      white-space: nowrap;
    }

    .card h3 span.badge {
      font-size: 0.75rem;
      padding: 0.15rem 0.4rem;
      border-radius: 4px;
      background: rgba(127, 187, 179, 0.08);
      color: var(--accent-cyan);
      border: 1px solid rgba(127, 187, 179, 0.15);
      white-space: nowrap;
    }

    .slider-group {
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
    }

    .slider-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      font-size: 0.82rem;
      color: var(--text-secondary);
      gap: 0.75rem;
    }

    .slider-label-container {
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }

    .lock-btn {
      background: transparent;
      border: none;
      cursor: pointer;
      font-size: 0.85rem;
      padding: 0.1rem 0.2rem;
      border-radius: 4px;
      transition: transform 0.1s ease, opacity 0.1s ease;
      user-select: none;
    }

    .lock-btn.locked {
      opacity: 1;
      transform: scale(1.1);
    }

    .lock-btn:hover {
      transform: scale(1.2);
    }

    .slider-header span.val {
      font-family: monospace;
      color: var(--accent-cyan);
      font-weight: bold;
    }

    input[type="range"] {
      -webkit-appearance: none;
      width: 100%;
      height: 5px;
      border-radius: 3px;
      background: rgba(255, 255, 255, 0.08);
      outline: none;
    }

    input[type="range"]::-webkit-slider-thumb {
      -webkit-appearance: none;
      appearance: none;
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: var(--accent-cyan);
      cursor: pointer;
      box-shadow: 0 0 6px rgba(127, 187, 179, 0.4);
      transition: transform 0.1s ease;
    }

    input[type="range"]::-webkit-slider-thumb:hover {
      transform: scale(1.2);
    }

    .weight-total-container {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 0.4rem;
      font-size: 0.88rem;
      font-weight: bold;
    }

    .weight-total-container .total-val {
      font-family: monospace;
    }

    .weight-total-container.valid .total-val {
      color: var(--accent-green);
    }

    .weight-total-container.invalid .total-val {
      color: var(--accent-red);
    }

    .select-group {
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
    }

    .select-group label {
      font-size: 0.82rem;
      color: var(--text-secondary);
    }

    select {
      width: 100%;
      background: rgba(0, 0, 0, 0.2);
      border: 1px solid var(--card-border);
      color: var(--text-primary);
      padding: 0.5rem;
      border-radius: 6px;
      outline: none;
      font-family: inherit;
      font-size: 0.88rem;
    }

    select:focus {
      border-color: var(--accent-cyan);
    }

    select:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }

    select option {
      background-color: #1e2326;
      color: #d3c6aa;
    }

    :root[theme="light"] select option {
      background-color: #fffaf0;
      color: #202124;
    }

    select option:checked {
      background-color: var(--accent-blue);
      color: #ffffff;
    }

    input[type="number"] {
      width: 100%;
      background: rgba(0, 0, 0, 0.2);
      border: 1px solid var(--card-border);
      color: var(--text-primary);
      padding: 0.5rem;
      border-radius: 6px;
      outline: none;
      font-family: inherit;
      font-size: 0.88rem;
    }

    input[type="number"]:focus {
      border-color: var(--accent-cyan);
    }

    .setting-note {
      color: var(--text-muted);
      font-size: 0.74rem;
      line-height: 1.35;
      margin-top: -0.1rem;
    }

    .results-display {
      display: flex;
      flex-direction: column;
      gap: 0.95rem;
    }

    .summary-size-control {
      display: grid;
      grid-template-columns: minmax(180px, auto) 1fr auto;
      align-items: center;
      gap: 0.75rem;
      padding: 0.65rem 0.8rem;
      border: 1px solid var(--card-border);
      border-radius: 10px;
      background: rgba(255, 255, 255, 0.02);
    }

    .summary-size-control label {
      color: var(--text-secondary);
      font-size: 0.78rem;
      text-transform: uppercase;
    }

    .summary-size-control input[type="range"] {
      height: 5px;
    }

    .summary-size-control .val {
      color: var(--accent-cyan);
      font-family: 'Outfit', sans-serif;
      font-weight: 700;
      min-width: 3.2rem;
      text-align: right;
    }

    .metrics-grid {
      --summary-scale: 0.55;
      display: grid;
      grid-template-columns: repeat(12, minmax(0, 1fr));
      grid-auto-rows: minmax(calc(78px * var(--summary-scale)), auto);
      gap: calc(0.9rem * var(--summary-scale));
      width: 100%;
    }

    .metric-card {
      --metric-scale: 1;
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: calc(12px * var(--summary-scale));
      padding: calc(1rem * var(--summary-scale)) calc(1.12rem * var(--summary-scale));
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: calc(0.58rem * var(--summary-scale));
      text-align: left;
      transition: transform 0.22s ease, background-color 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
      overflow: hidden;
      min-width: 0;
      min-height: 0;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.025);
    }

    .metric-card:hover {
      transform: translateY(-2px);
      border-color: var(--accent-cyan);
      box-shadow: 0 16px 34px rgba(0, 0, 0, 0.18);
    }

    .metric-card span.label {
      font-size: calc(0.78rem * var(--summary-scale));
      color: var(--text-secondary);
      text-transform: uppercase;
      letter-spacing: 0;
      overflow-wrap: normal;
      line-height: 1.28;
      max-width: 100%;
    }

    .metric-card span.val {
      font-size: calc(1.58rem * var(--summary-scale));
      font-weight: 700;
      font-family: 'Outfit', sans-serif;
      transition: color 0.3s ease;
      line-height: 1;
      white-space: nowrap;
      max-width: 100%;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .metric-card.portfolio span.val {
      color: var(--accent-cyan);
    }

    .metric-card.eyebrow {
      min-height: calc(118px * var(--summary-scale));
      background: linear-gradient(145deg, var(--card-bg), rgba(129, 199, 190, 0.04));
    }

    .metric-card.hero {
      min-height: calc(220px * var(--summary-scale));
      padding: calc(1.35rem * var(--summary-scale)) calc(1.55rem * var(--summary-scale));
      background:
        radial-gradient(circle at top right, rgba(129, 199, 190, 0.16), transparent 42%),
        var(--card-bg);
    }

    .metric-card.hero span.label {
      font-size: calc(0.88rem * var(--summary-scale));
    }

    .metric-card.hero span.val {
      font-size: clamp(1.9rem, calc(5.15vw * var(--summary-scale)), calc(4.2rem * var(--summary-scale)));
      letter-spacing: 0;
    }

    .metric-card.risk {
      min-height: calc(220px * var(--summary-scale));
      padding: calc(1.35rem * var(--summary-scale)) calc(1.55rem * var(--summary-scale));
      background:
        radial-gradient(circle at top right, rgba(167, 192, 128, 0.18), transparent 42%),
        var(--card-bg);
    }

    .metric-card.risk span.label {
      font-size: calc(0.88rem * var(--summary-scale));
    }

    .metric-card.risk span.val {
      color: var(--accent-green);
      font-size: clamp(1.8rem, calc(4.65vw * var(--summary-scale)), calc(3.65rem * var(--summary-scale)));
    }

    .metric-card.supporting {
      min-height: calc(118px * var(--summary-scale));
    }

    .metric-card.supporting span.val {
      font-size: clamp(1.05rem, calc(2.15vw * var(--summary-scale)), calc(1.75rem * var(--summary-scale)));
    }

    .metric-initial {
      grid-column: 1 / span 2;
      grid-row: 1;
    }

    .metric-draw {
      grid-column: 3 / span 2;
      grid-row: 1;
    }

    .metric-growth {
      grid-column: 5 / span 3;
      grid-row: 1;
    }

    .metric-ending-assets {
      grid-column: 1 / span 7;
      grid-row: 2;
    }

    .metric-maintenance {
      grid-column: 8 / span 5;
      grid-row: 2;
    }

    .metric-liabilities {
      grid-column: 8 / span 2;
      grid-row: 1;
    }

    .metric-net-worth {
      grid-column: 10 / span 3;
      grid-row: 1;
    }

    .warning-box {
      border-radius: 8px;
      padding: 0.85rem 1.25rem;
      font-size: 0.9rem;
      font-weight: 500;
      line-height: 1.4;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      border-left: 4px solid transparent;
      transition: all 0.3s ease;
    }

    .warning-box.success {
      background: rgba(167, 192, 128, 0.08);
      border-left-color: var(--accent-green);
      color: var(--accent-green);
    }

    .warning-box.warning {
      background: rgba(219, 188, 127, 0.08);
      border-left-color: var(--accent-gold);
      color: var(--accent-gold);
    }

    .warning-box.danger {
      background: rgba(230, 126, 128, 0.08);
      border-left-color: var(--accent-red);
      color: var(--accent-red);
    }

    .chart-card {
      flex-grow: 1;
      min-height: 480px;
      display: flex;
      flex-direction: column;
    }

    .chart-wrapper {
      position: relative;
      flex-grow: 1;
      width: 100%;
      height: 440px;
    }

    @media (max-width: 1024px) {
      main {
        grid-template-columns: 1fr;
      }
      .summary-size-control {
        grid-template-columns: 1fr;
        align-items: stretch;
      }
      .summary-size-control .val {
        text-align: left;
      }
      .metrics-grid {
        grid-template-columns: repeat(6, minmax(0, 1fr));
        --summary-scale: 0.74;
      }
      .metric-initial,
      .metric-draw {
        grid-column: span 3;
      }
      .metric-growth,
      .metric-ending-assets,
      .metric-maintenance,
      .metric-liabilities,
      .metric-net-worth {
        grid-column: 1 / -1;
      }
      .metric-card.hero,
      .metric-card.risk {
        min-height: 190px;
      }
    }

    @media (max-width: 640px) {
      header {
        padding: 1.5rem 1rem 1rem;
        flex-direction: column;
        align-items: flex-start;
        gap: 1rem;
      }
      header h1 {
        font-size: 1.4rem;
      }
      main {
        padding: 0 1rem 2rem;
      }
      .metrics-grid {
        grid-template-columns: 1fr;
        --summary-scale: 0.85;
      }
      .metric-card,
      .metric-initial,
      .metric-draw,
      .metric-growth,
      .metric-ending-assets,
      .metric-maintenance,
      .metric-liabilities,
      .metric-net-worth {
        grid-column: 1 / -1;
      }
      .metric-card.hero span.val,
      .metric-card.risk span.val {
        font-size: 2.25rem;
      }
    }
  </style>
</head>
<body>

  <header>
    <div class="header-left">
      <h1>資產配置與 <span>股票質押回測實驗室</span></h1>
      <p>整合 1985 年起真實短期美債利率（作為 BOXX 與質押借款利率的基準），支持自主調整 SPX、SOX、NDX、QLD、BOXX 配置權重，並可動態設定初始資產、資金取得方式與基準資產年提領率，系統將自動重算維持率與生存極限。</p>
    </div>
    <button id="theme-toggle" class="theme-btn" onclick="toggleTheme()">
      ☀️ Light Mode (護眼淺色)
    </button>
  </header>

  <main>
    <!-- Left Panel: Controls -->
    <section class="control-panel">
      
      <!-- Weights Card -->
      <div class="card">
        <h3><span class="bilingual-heading"><span class="en">Asset Allocation Weights</span><span class="zh">(資產配置權重)</span></span> <span class="badge">Total 100% (總計)</span></h3>
        
        <!-- SPX Weight -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="slider-label-container">
              <button class="lock-btn" id="lock-spx" onclick="toggleLock('spx')" title="固定此權重">🔓</button>
              <span>S&P 500 (SPX)</span>
            </span>
            <span class="val" id="weight-spx-val">0%</span>
          </div>
          <input type="range" id="weight-spx" min="0" max="100" value="0" oninput="adjustWeights('spx')">
        </div>

        <!-- SOX Weight -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="slider-label-container">
              <button class="lock-btn" id="lock-sox" onclick="toggleLock('sox')" title="固定此權重">🔓</button>
              <span>SOX Semiconductor Index (費城半導體)</span>
            </span>
            <span class="val" id="weight-sox-val">0%</span>
          </div>
          <input type="range" id="weight-sox" min="0" max="100" value="0" oninput="adjustWeights('sox')">
        </div>

        <!-- NDX Weight -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="slider-label-container">
              <button class="lock-btn" id="lock-ndx" onclick="toggleLock('ndx')" title="固定此權重">🔓</button>
              <span>Nasdaq-100 (NDX)</span>
            </span>
            <span class="val" id="weight-ndx-val">100%</span>
          </div>
          <input type="range" id="weight-ndx" min="0" max="100" value="100" oninput="adjustWeights('ndx')">
        </div>

        <!-- QLD Weight -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="slider-label-container">
              <button class="lock-btn" id="lock-qld" onclick="toggleLock('qld')" title="固定此權重">🔓</button>
              <span>2x NDX Leverage (QLD 槓桿代理)</span>
            </span>
            <span class="val" id="weight-qld-val">0%</span>
          </div>
          <input type="range" id="weight-qld" min="0" max="100" value="0" oninput="adjustWeights('qld')">
        </div>

        <!-- BOXX Weight -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="slider-label-container">
              <button class="lock-btn" id="lock-boxx" onclick="toggleLock('boxx')" title="固定此權重">🔓</button>
              <span>Short Treasury Proxy (BOXX 短債代理)</span>
            </span>
            <span class="val" id="weight-boxx-val">0%</span>
          </div>
          <input type="range" id="weight-boxx" min="0" max="100" value="0" oninput="adjustWeights('boxx')">
        </div>

        <div class="weight-total-container valid" id="weight-total-container">
          <span>Total Weight (權重總計):</span>
          <span class="total-val" id="weight-total-val">100%</span>
        </div>
        
        <div style="font-size: 0.76rem; color: var(--text-muted); line-height: 1.3; margin-top: 0.2rem; display: flex; align-items: center; gap: 0.3rem;">
          <span>⚡ 調整任何參數皆會即時重新計算，無須點擊按鈕</span>
        </div>
      </div>

      <!-- Pledge Card -->
      <div class="card">
        <h3><span class="bilingual-heading"><span class="en">Cash Draw & Pledge Settings</span><span class="zh">(現金流提領與質押設定)</span></span></h3>
        <div style="font-size: 0.76rem; color: var(--text-muted); line-height: 1.3; margin-bottom: 0.3rem;">
          質押借款採<strong>複利滾存（借新還舊、利滾利）</strong>；賣出持股則直接降低投資部位。
        </div>
        
        <!-- Lump-sum Loan Ratio -->
        <div class="slider-group">
          <div class="slider-header">
            <span id="lump-label" class="bilingual-label"><span class="en">Initial Lump-Sum LTV</span><span class="zh">(初始一次性質押成數)</span></span>
            <span class="val" id="pledge-lump-val">2%</span>
          </div>
          <input type="range" id="pledge-lump" min="0" max="50" value="2" oninput="updatePledgeValues()">
        </div>

        <!-- Annual Withdrawal Rate -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="bilingual-label"><span class="en">Base-Asset Annual Draw Rate</span><span class="zh">(基準資產年提領率)</span></span>
            <span class="val" id="pledge-contrib-val">2.0%</span>
          </div>
          <input type="range" id="pledge-contrib" min="0.0" max="10.0" step="0.1" value="2.0" oninput="updatePledgeValues()">
        </div>

        <!-- Pledge Loan Interest Rate -->
        <div class="slider-group">
          <div class="slider-header">
            <span class="bilingual-label"><span class="en">Pledge Loan APR</span><span class="zh">(質押借款年利率)</span></span>
            <span class="val" id="pledge-interest-val">6.0%</span>
          </div>
          <input type="range" id="pledge-interest" min="6.0" max="15.0" step="0.1" value="6.0" oninput="updatePledgeValues()">
        </div>
      </div>

      <!-- Settings Card -->
      <div class="card">
        <h3><span class="bilingual-heading"><span class="en">Backtest Settings</span><span class="zh">(回測基本設定)</span></span></h3>

        <div class="select-group">
          <label for="initial-capital"><span class="bilingual-label"><span class="en">Initial Capital</span><span class="zh">(初始資產)</span></span></label>
          <input type="number" id="initial-capital" min="100" step="100" value="10000" oninput="runBacktest()">
        </div>
        
        <div class="select-group">
          <label for="select-start"><span class="bilingual-label"><span class="en">Start Year</span><span class="zh">(起始年份)</span></span></label>
          <select id="select-start" onchange="updateStartDates()">
            <option value="1985-09-30">1985 (SPX/NDX/QLD/BOXX only)</option>
            <option value="1994-05-02">1994 (All assets incl. SOX)</option>
            <option value="2000-01-03" selected>2000 (Dot-com peak)</option>
            <option value="2008-01-07">2008 (Global financial crisis)</option>
            <option value="2020-01-06">2020 (COVID shock)</option>
          </select>
        </div>

        <div class="select-group">
          <label for="select-draw-method"><span class="bilingual-label"><span class="en">Drawdown Method</span><span class="zh">(資金取得方式)</span></span></label>
          <select id="select-draw-method" onchange="updateDrawMethodMode()">
            <option value="pledge" selected>Pledge Loan (質押借款)</option>
            <option value="sell">Sell Holdings (賣出持股)</option>
          </select>
        </div>

        <div class="select-group">
          <label for="select-rebalance-method"><span class="bilingual-label"><span class="en">Rebalancing Method</span><span class="zh">(再平衡方式)</span></span></label>
          <select id="select-rebalance-method" onchange="updateRebalanceMode()">
            <option value="buy_hold">Buy and Hold / No Rebalancing (買進持有／不再平衡)</option>
            <option value="full" selected>Full Rebalancing (完全再平衡)</option>
            <option value="partial">Partial Rebalancing - 50% Drift Repair (部分再平衡：修正一半偏離)</option>
            <option value="event_driven">Event-Driven Rebalancing - 5pp Drift Trigger (事件驅動：偏離5百分點觸發)</option>
          </select>
          <div class="setting-note" id="rebalance-method-note">Full Rebalancing 會在指定頻率把投資組合完全拉回目標權重。</div>
        </div>

        <div class="select-group">
          <label for="select-rebalance"><span class="bilingual-label"><span class="en">Rebalancing Frequency</span><span class="zh">(再平衡頻率)</span></span></label>
          <select id="select-rebalance" onchange="runBacktest()">
            <option value="weekly">Weekly (每週)</option>
            <option value="monthly">Monthly (每月)</option>
            <option value="semiannual">Semiannual (每半年)</option>
            <option value="annual" selected>Annual (每年)</option>
          </select>
          <div class="setting-note" id="rebalance-frequency-note">此頻率用於 Full / Partial Rebalancing；Event-Driven 與 Buy and Hold 不使用固定頻率。</div>
        </div>

        <div class="select-group">
          <label for="select-scale"><span class="bilingual-label"><span class="en">Chart Axis</span><span class="zh">(圖表坐標軸)</span></span></label>
          <select id="select-scale" onchange="toggleLogScale()">
            <option value="linear">Linear Scale (線性坐標軸)</option>
            <option value="logarithmic" selected>Log Scale (對數坐標軸)</option>
          </select>
        </div>

        <button onclick="runBacktest()" class="run-btn">
          ▶️ Run Backtest (開始測定)
        </button>
      </div>

    </section>

    <!-- Right Panel: Results -->
    <section class="results-display">
      <div class="summary-size-control">
        <label for="summary-size"><span class="bilingual-label"><span class="en">Summary Size</span><span class="zh">(摘要區大小)</span></span></label>
        <input type="range" id="summary-size" min="45" max="100" step="1" value="55" oninput="setSummaryScale(this.value)">
        <span class="val" id="summary-size-val">55%</span>
      </div>
      
      <!-- Metrics Grid -->
      <div class="metrics-grid">
        <div class="metric-card portfolio eyebrow metric-initial">
          <span class="label"><span class="bilingual-label"><span class="en">Initial Capital</span><span class="zh">(初始資產)</span></span></span>
          <span class="val" id="metric-initial-capital">$10,000</span>
        </div>
        <div class="metric-card portfolio eyebrow metric-draw">
          <span class="label"><span class="bilingual-label"><span class="en">Annual Draw Amount</span><span class="zh">(年度提領金額)</span></span></span>
          <span class="val" id="metric-annual-draw">$200</span>
        </div>
        <div class="metric-card portfolio eyebrow metric-growth">
          <span class="label"><span class="bilingual-label"><span class="en">Growth Multiple</span><span class="zh">(成長倍數)</span></span></span>
          <span class="val" id="metric-growth-multiple">0.0x</span>
        </div>
        <div class="metric-card portfolio hero metric-ending-assets">
          <span class="label"><span class="bilingual-label"><span class="en">Ending Total Assets</span><span class="zh">(終點總資產)</span></span></span>
          <span class="val" id="metric-port-assets">$0</span>
        </div>
        <div class="metric-card portfolio risk metric-maintenance">
          <span class="label"><span class="bilingual-label"><span class="en">Minimum Maintenance Ratio</span><span class="zh">(歷史最低維持率)</span></span></span>
          <span class="val" id="metric-port-min-mr">0.0%</span>
        </div>
        <div class="metric-card portfolio supporting metric-liabilities">
          <span class="label"><span class="bilingual-label"><span class="en">Ending Liabilities</span><span class="zh">(終點負債)</span></span></span>
          <span class="val" id="metric-port-liabilities" style="color: var(--accent-gold)">$0</span>
        </div>
        <div class="metric-card portfolio supporting metric-net-worth">
          <span class="label"><span class="bilingual-label"><span class="en">Ending Net Worth</span><span class="zh">(終點淨值)</span></span></span>
          <span class="val" id="metric-port-net">$0</span>
        </div>
      </div>

      <!-- Warning Callout Box -->
      <div class="warning-box success" id="safety-warning">
        <span>✅ 質押維持率處於安全範圍。</span>
      </div>

      <!-- Chart Card -->
      <div class="card chart-card">
        <h3 id="chart-title">Portfolio Assets, Liabilities & Survival Lines (投資組合資產、負債與生存警戒線) - $10,000 Initial Capital</h3>
        <div class="chart-wrapper">
          <canvas id="backtestChart"></canvas>
        </div>
      </div>

    </section>
  </main>

  <script>
    // Embedded historical dataset
    const historicalData = DATA_PLACEHOLDER;

    let chart = null;
    const lockedStates = { spx: false, sox: false, ndx: false, qld: false, boxx: false };
    const DEFAULT_INITIAL_CAPITAL = 10000;

    function formatCurrency(value, digits = 0) {
      return '$' + value.toLocaleString(undefined, { minimumFractionDigits: digits, maximumFractionDigits: digits });
    }

    function getInitialCapital() {
      const input = document.getElementById('initial-capital');
      const parsed = parseFloat(input.value);
      if (Number.isFinite(parsed) && parsed > 0) {
        return parsed;
      }
      return DEFAULT_INITIAL_CAPITAL;
    }

    function setSummaryScale(value, shouldSave = true) {
      const scaleValue = Math.min(100, Math.max(45, parseInt(value, 10) || 55));
      const grid = document.querySelector('.metrics-grid');
      const slider = document.getElementById('summary-size');
      const label = document.getElementById('summary-size-val');
      if (grid) {
        grid.style.setProperty('--summary-scale', (scaleValue / 100).toFixed(2));
      }
      if (slider) {
        slider.value = scaleValue;
      }
      if (label) {
        label.innerText = scaleValue + '%';
      }
      if (shouldSave) {
        localStorage.setItem('summary-size-scale', String(scaleValue));
      }
    }

    function initSummaryScale() {
      const savedScale = localStorage.getItem('summary-size-scale') || '55';
      setSummaryScale(savedScale, false);
    }

    // Theme Switcher Logic
    function initTheme() {
      const savedTheme = localStorage.getItem('theme') || 'dark';
      document.documentElement.setAttribute('theme', savedTheme);
      updateThemeButtonLabel(savedTheme);
    }

    function toggleTheme() {
      const currentTheme = document.documentElement.getAttribute('theme');
      const newTheme = currentTheme === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('theme', newTheme);
      localStorage.setItem('theme', newTheme);
      updateThemeButtonLabel(newTheme);
      
      // Update Chart.js colors based on active theme
      if (chart) {
        const gridColor = newTheme === 'light' ? 'rgba(32, 33, 36, 0.06)' : 'rgba(255, 255, 255, 0.03)';
        const textColor = newTheme === 'light' ? '#72706c' : '#707b85';
        const legendColor = newTheme === 'light' ? '#202124' : '#e0e4e8';
        
        chart.options.scales.x.grid.color = gridColor;
        chart.options.scales.x.ticks.color = textColor;
        chart.options.scales.y.grid.color = gridColor;
        chart.options.scales.y.ticks.color = textColor;
        chart.options.plugins.legend.labels.color = legendColor;
        
        chart.update();
      }
    }

    function updateThemeButtonLabel(theme) {
      const btn = document.getElementById('theme-toggle');
      if (btn) {
        btn.innerHTML = theme === 'light' ? '🌙 Dark Mode (護眼深色)' : '☀️ Light Mode (護眼淺色)';
      }
    }

    // Weight Lock toggle handler
    function toggleLock(asset) {
      lockedStates[asset] = !lockedStates[asset];
      const btn = document.getElementById('lock-' + asset);
      if (btn) {
        if (lockedStates[asset]) {
          btn.innerText = '🔒';
          btn.classList.add('locked');
          btn.title = "已固定此權重";
        } else {
          btn.innerText = '🔓';
          btn.classList.remove('locked');
          btn.title = "固定此權重";
        }
      }
    }

    // Double-click value label editor utility
    function makeEditable(id, asset, isPledge = false, isFloat = false) {
      const el = document.getElementById(id);
      if (!el) return;
      
      el.addEventListener('dblclick', function() {
        if (el.querySelector('input')) return;
        
        const currentText = el.innerText.replace('%', '');
        const currentVal = isFloat ? parseFloat(currentText) : parseInt(currentText);
        
        const input = document.createElement('input');
        input.type = 'number';
        input.value = currentVal;
        if (isFloat) {
          input.step = '0.1';
        } else {
          input.step = '1';
        }
        
        input.style.width = '55px';
        input.style.background = 'var(--bg-color)';
        input.style.color = 'var(--accent-cyan)';
        input.style.border = '1px solid var(--accent-cyan)';
        input.style.borderRadius = '4px';
        input.style.textAlign = 'center';
        input.style.fontSize = '0.85rem';
        input.style.fontFamily = 'monospace';
        input.style.outline = 'none';
        
        function commitEdit() {
          let newVal = isFloat ? parseFloat(input.value) : parseInt(input.value);
          if (isNaN(newVal)) newVal = currentVal;
          
          const slider = document.getElementById(isPledge ? 'pledge-' + asset : 'weight-' + asset);
          if (slider) {
            const min = parseFloat(slider.min);
            const max = parseFloat(slider.max);
            newVal = Math.max(min, Math.min(max, newVal));
            slider.value = newVal;
            
            if (isPledge) {
              updatePledgeValues();
            } else {
              adjustWeights(asset);
            }
          }
        }
        
        input.addEventListener('keydown', function(e) {
          if (e.key === 'Enter') {
            commitEdit();
          } else if (e.key === 'Escape') {
            if (isPledge) {
              updatePledgeValues();
            } else {
              updateWeightLabelsAndRun();
            }
          }
        });
        
        input.addEventListener('blur', commitEdit);
        
        el.innerHTML = '';
        el.appendChild(input);
        input.focus();
        input.select();
      });
      
      el.style.cursor = 'pointer';
      el.title = '連點兩下可直接輸入數值';
    }

    // Initialize Page
    window.onload = function() {
      initTheme();
      initSummaryScale();
      
      // Bind double-click editable listeners
      makeEditable('weight-spx-val', 'spx');
      makeEditable('weight-sox-val', 'sox');
      makeEditable('weight-ndx-val', 'ndx');
      makeEditable('weight-qld-val', 'qld');
      makeEditable('weight-boxx-val', 'boxx');
      
      makeEditable('pledge-lump-val', 'lump', true);
      makeEditable('pledge-contrib-val', 'contrib', true, true);
      makeEditable('pledge-interest-val', 'interest', true, true);
      
      adjustWeights('boxx');
      updateDrawMethodLabels();
      updateRebalanceMode();
      runBacktest();
    };

    // Normalize weights dynamically respecting LOCKED sliders
    function adjustWeights(changedAsset) {
      let wSpx = parseInt(document.getElementById('weight-spx').value);
      let wSox = parseInt(document.getElementById('weight-sox').value);
      let wNdx = parseInt(document.getElementById('weight-ndx').value);
      let wQld = parseInt(document.getElementById('weight-qld').value);
      let wBoxx = parseInt(document.getElementById('weight-boxx').value);
      
      const weights = { spx: wSpx, sox: wSox, ndx: wNdx, qld: wQld, boxx: wBoxx };
      
      const lockedAssets = [];
      const unlockedAssets = [];
      
      for (const asset in weights) {
        if (asset === changedAsset) {
          unlockedAssets.push(asset);
        } else if (lockedStates[asset]) {
          lockedAssets.push(asset);
        } else {
          unlockedAssets.push(asset);
        }
      }
      
      let lockedSum = 0;
      lockedAssets.forEach(a => {
        lockedSum += weights[a];
      });
      
      // Cap the changed asset if locks restrict it
      let changedVal = weights[changedAsset];
      if (lockedSum + changedVal > 100) {
        changedVal = 100 - lockedSum;
        document.getElementById('weight-' + changedAsset).value = changedVal;
        weights[changedAsset] = changedVal;
      }
      
      let remaining = 100 - changedVal - lockedSum;
      const otherUnlocked = unlockedAssets.filter(a => a !== changedAsset);
      const otherUnlockedSum = otherUnlocked.reduce((s, a) => s + weights[a], 0);
      
      if (otherUnlocked.length > 0) {
        if (otherUnlockedSum > 0) {
          let distributed = 0;
          otherUnlocked.forEach((a, idx) => {
            let newVal = 0;
            if (idx === otherUnlocked.length - 1) {
              newVal = remaining - distributed;
            } else {
              newVal = Math.round((weights[a] / otherUnlockedSum) * remaining);
              distributed += newVal;
            }
            newVal = Math.max(0, Math.min(100, newVal));
            document.getElementById('weight-' + a).value = newVal;
          });
        } else {
          let distributed = 0;
          otherUnlocked.forEach((a, idx) => {
            let newVal = 0;
            if (idx === otherUnlocked.length - 1) {
              newVal = remaining - distributed;
            } else {
              newVal = Math.round(remaining / otherUnlocked.length);
              distributed += newVal;
            }
            newVal = Math.max(0, Math.min(100, newVal));
            document.getElementById('weight-' + a).value = newVal;
          });
        }
      } else {
        document.getElementById('weight-' + changedAsset).value = 100 - lockedSum;
      }
      
      updateWeightLabelsAndRun();
    }

    // Helper to update text readouts of sliders and run the simulation
    function updateWeightLabelsAndRun() {
      const wSpx = parseInt(document.getElementById('weight-spx').value);
      const wSox = parseInt(document.getElementById('weight-sox').value);
      const wNdx = parseInt(document.getElementById('weight-ndx').value);
      const wQld = parseInt(document.getElementById('weight-qld').value);
      const wBoxx = parseInt(document.getElementById('weight-boxx').value);
      
      document.getElementById('weight-spx-val').innerText = wSpx + '%';
      document.getElementById('weight-sox-val').innerText = wSox + '%';
      document.getElementById('weight-ndx-val').innerText = wNdx + '%';
      document.getElementById('weight-qld-val').innerText = wQld + '%';
      document.getElementById('weight-boxx-val').innerText = wBoxx + '%';
      
      const newTotal = wSpx + wSox + wNdx + wQld + wBoxx;
      document.getElementById('weight-total-val').innerText = newTotal + '%';
      
      const container = document.getElementById('weight-total-container');
      if (newTotal === 100) {
        container.className = 'weight-total-container valid';
        runBacktest();
      } else {
        container.className = 'weight-total-container invalid';
      }
    }

    function updatePledgeValues() {
      const lump = parseInt(document.getElementById('pledge-lump').value);
      const contrib = parseFloat(document.getElementById('pledge-contrib').value);
      const interest = parseFloat(document.getElementById('pledge-interest').value);
      
      document.getElementById('pledge-lump-val').innerText = lump + '%';
      document.getElementById('pledge-contrib-val').innerText = contrib.toFixed(1) + '%';
      document.getElementById('pledge-interest-val').innerText = interest.toFixed(1) + '%';
      
      // Auto rerun backtest on pledge slider adjustment
      runBacktest();
    }

    function updateDrawMethodLabels() {
      const method = document.getElementById('select-draw-method')?.value || 'pledge';
      const lumpLabel = document.getElementById('lump-label');
      if (!lumpLabel) return;
      if (method === 'sell') {
        lumpLabel.innerHTML = '<span class="en">Initial Lump-Sum Sale Rate</span><span class="zh">(初始一次性賣出率)</span>';
      } else {
        lumpLabel.innerHTML = '<span class="en">Initial Lump-Sum LTV</span><span class="zh">(初始一次性質押成數)</span>';
      }
    }

    function updateDrawMethodMode() {
      updateDrawMethodLabels();
      runBacktest();
    }

    function updateRebalanceMode() {
      const method = document.getElementById('select-rebalance-method')?.value || 'full';
      const frequencySelect = document.getElementById('select-rebalance');
      const methodNote = document.getElementById('rebalance-method-note');
      const frequencyNote = document.getElementById('rebalance-frequency-note');

      if (frequencySelect) {
        frequencySelect.disabled = method === 'buy_hold' || method === 'event_driven';
      }

      if (methodNote) {
        if (method === 'buy_hold') {
          methodNote.innerText = 'Buy and Hold / No Rebalancing：只用初始權重買入，之後任由市場漲跌漂移。';
        } else if (method === 'partial') {
          methodNote.innerText = 'Partial Rebalancing：在指定頻率只修正 50% 權重偏離，保留一部分市場漂移。';
        } else if (method === 'event_driven') {
          methodNote.innerText = 'Event-Driven Rebalancing：任一資產權重偏離目標超過 5 個百分點時觸發完全再平衡。';
        } else {
          methodNote.innerText = 'Full Rebalancing：在指定頻率把投資組合完全拉回目標權重。';
        }
      }

      if (frequencyNote) {
        frequencyNote.innerText = (method === 'buy_hold' || method === 'event_driven')
          ? '目前方式不使用固定再平衡頻率，因此頻率選單暫停作用。'
          : '此頻率用於 Full / Partial Rebalancing；Event-Driven 與 Buy and Hold 不使用固定頻率。';
      }

      runBacktest();
    }

    function updateStartDates() {
      const startVal = document.getElementById('select-start').value;
      const wSox = parseInt(document.getElementById('weight-sox').value);
      
      if (startVal === '1985-09-30' && wSox > 0) {
        alert("SOX 半導體指數自 1994 年才開始有數據。起始年份設為 1985 年時，SOX 權重將被強制設為 0%。");
        document.getElementById('weight-sox').value = 0;
        adjustWeights('sox');
      } else {
        runBacktest();
      }
    }

    function toggleLogScale() {
      if (chart) {
        chart.options.scales.y.type = document.getElementById('select-scale').value;
        chart.update();
      }
    }

    // Backtest calculation core engine
    function runBacktest() {
      const wSpx = parseInt(document.getElementById('weight-spx').value) / 100.0;
      const wSox = parseInt(document.getElementById('weight-sox').value) / 100.0;
      const wNdx = parseInt(document.getElementById('weight-ndx').value) / 100.0;
      const wQld = parseInt(document.getElementById('weight-qld').value) / 100.0;
      const wBoxx = parseInt(document.getElementById('weight-boxx').value) / 100.0;
      
      const pLumpPct = parseInt(document.getElementById('pledge-lump').value) / 100.0;
      const pContribPct = parseFloat(document.getElementById('pledge-contrib').value) / 100.0;
      const pInterestAnnual = parseFloat(document.getElementById('pledge-interest').value);
      
      const initialCapital = getInitialCapital();
      const startDate = document.getElementById('select-start').value;
      const rebalanceMethod = document.getElementById('select-rebalance-method')?.value || 'full';
      const rebalanceFreq = document.getElementById('select-rebalance').value;
      const drawMethod = document.getElementById('select-draw-method').value;
      
      // Filter dataset by start date
      let startIndex = historicalData.findIndex(d => d.date >= startDate);
      if (startIndex === -1) startIndex = 0;
      
      if (startDate === '1985-09-30' && wSox > 0) {
        return; // wait until weight is adjusted
      }

      const dataSlice = historicalData.slice(startIndex);
      
      let labels = [];
      let totalAssetsList = [];
      let liabilitiesList = [];
      let netWorthList = [];
      let m160List = [];
      let m130List = [];
      
      // Initial Setup
      let capital = initialCapital;
      const annualDrawAmount = capital * pContribPct;
      const initialLumpAmount = capital * pLumpPct;
      let totalAssets = capital;
      let liabilities = 0;

      if (drawMethod === 'pledge') {
        liabilities = initialLumpAmount + annualDrawAmount;
      } else {
        totalAssets = Math.max(0, totalAssets - initialLumpAmount - annualDrawAmount);
      }

      let netWorth = totalAssets - liabilities;
      
      // Asset holding values for rebalancing
      let hSpx = totalAssets * wSpx;
      let hSox = totalAssets * wSox;
      let hNdx = totalAssets * wNdx;
      let hQld = totalAssets * wQld;
      let hBoxx = totalAssets * wBoxx;
      
      labels.push(dataSlice[0].date);
      totalAssetsList.push(totalAssets);
      liabilitiesList.push(liabilities);
      netWorthList.push(netWorth);
      m160List.push(liabilities * 1.6);
      m130List.push(liabilities * 1.3);
      
      // Track minimum maintenance ratio
      let minMR = liabilities > 0 ? (totalAssets / liabilities) * 100.0 : Infinity;
      const withdrawalBaseAssets = capital;
      
      // Track first liquidation event index (under 130% ratio)
      let firstLiquidationIndex = minMR < 130.0 ? 0 : -1;
      
      // Weekly loan interest compounding rate
      const weeklyInterestRate = (1 + pInterestAnnual / 100.0) ** (1.0 / 52.0) - 1.0;

      function sellFromHoldings(amount) {
        const holdingsTotal = hSpx + hSox + hNdx + hQld + hBoxx;
        if (amount <= 0 || holdingsTotal <= 0) return;
        const remaining = Math.max(0, holdingsTotal - amount);
        const scale = remaining / holdingsTotal;
        hSpx *= scale;
        hSox *= scale;
        hNdx *= scale;
        hQld *= scale;
        hBoxx *= scale;
        totalAssets = hSpx + hSox + hNdx + hQld + hBoxx;
      }

      function rebalanceHoldings(repairRatio = 1.0) {
        const holdingsTotal = hSpx + hSox + hNdx + hQld + hBoxx;
        if (holdingsTotal <= 0) return;
        hSpx += (holdingsTotal * wSpx - hSpx) * repairRatio;
        hSox += (holdingsTotal * wSox - hSox) * repairRatio;
        hNdx += (holdingsTotal * wNdx - hNdx) * repairRatio;
        hQld += (holdingsTotal * wQld - hQld) * repairRatio;
        hBoxx += (holdingsTotal * wBoxx - hBoxx) * repairRatio;
        totalAssets = hSpx + hSox + hNdx + hQld + hBoxx;
      }

      function shouldRebalanceByFrequency(currDate, prevDate) {
        if (rebalanceFreq === 'weekly') return true;
        if (rebalanceFreq === 'monthly') {
          return currDate.getMonth() !== prevDate.getMonth() ||
            currDate.getFullYear() !== prevDate.getFullYear();
        }
        if (rebalanceFreq === 'semiannual') {
          const currHalf = Math.floor(currDate.getMonth() / 6);
          const prevHalf = Math.floor(prevDate.getMonth() / 6);
          return currHalf !== prevHalf || currDate.getFullYear() !== prevDate.getFullYear();
        }
        if (rebalanceFreq === 'annual') {
          return currDate.getFullYear() !== prevDate.getFullYear();
        }
        return false;
      }

      function hasEventDrivenDrift() {
        const holdingsTotal = hSpx + hSox + hNdx + hQld + hBoxx;
        if (holdingsTotal <= 0) return false;
        const driftThreshold = 0.05; // 5 percentage points
        return Math.abs(hSpx / holdingsTotal - wSpx) >= driftThreshold ||
          Math.abs(hSox / holdingsTotal - wSox) >= driftThreshold ||
          Math.abs(hNdx / holdingsTotal - wNdx) >= driftThreshold ||
          Math.abs(hQld / holdingsTotal - wQld) >= driftThreshold ||
          Math.abs(hBoxx / holdingsTotal - wBoxx) >= driftThreshold;
      }
      
      // Loop over dates
      for (let i = 1; i < dataSlice.length; i++) {
        const prev = dataSlice[i-1];
        const curr = dataSlice[i];
        
        // Weekly Returns of underlying components
        const rSpx = (curr.spx / prev.spx) - 1.0;
        const rSox = curr.sox !== null && prev.sox !== null ? (curr.sox / prev.sox) - 1.0 : 0.0;
        const rNdx = (curr.ndx / prev.ndx) - 1.0;
        const rQld = (curr.qld / prev.qld) - 1.0;
        const rBoxx = (curr.boxx / prev.boxx) - 1.0;
        
        // Grow portfolio holdings by their respective returns
        hSpx *= (1 + rSpx);
        hSox *= (1 + rSox);
        hNdx *= (1 + rNdx);
        hQld *= (1 + rQld);
        hBoxx *= (1 + rBoxx);
        
        totalAssets = hSpx + hSox + hNdx + hQld + hBoxx;
        
        // Liabilities accrue interest weekly when withdrawals are funded by pledge loans.
        if (drawMethod === 'pledge') {
          liabilities *= (1.0 + weeklyInterestRate);
        }
        
        // Rebalancing & Annual Withdrawal checks
        const currDate = new Date(curr.date);
        const prevDate = new Date(prev.date);
        
        // Annual draw: each new year draws a fixed percentage of the start-year baseline assets.
        // The baseline does not ratchet upward with later portfolio gains.
        if (currDate.getFullYear() !== prevDate.getFullYear()) {
          const withdrawAmt = withdrawalBaseAssets * pContribPct;
          if (drawMethod === 'pledge') {
            liabilities += withdrawAmt;
          } else {
            sellFromHoldings(withdrawAmt);
          }
        }
        
        if (rebalanceMethod === 'full' && shouldRebalanceByFrequency(currDate, prevDate)) {
          rebalanceHoldings(1.0);
        } else if (rebalanceMethod === 'partial' && shouldRebalanceByFrequency(currDate, prevDate)) {
          rebalanceHoldings(0.5);
        } else if (rebalanceMethod === 'event_driven' && hasEventDrivenDrift()) {
          rebalanceHoldings(1.0);
        }
        
        netWorth = totalAssets - liabilities;
        
        // Update minimum maintenance ratio & check liquidation
        if (liabilities > 0) {
          const mr = (totalAssets / liabilities) * 100.0;
          if (mr < 130.0 && firstLiquidationIndex === -1) {
            firstLiquidationIndex = i;
          }
          if (mr < minMR) minMR = mr;
        }
        
        labels.push(curr.date);
        totalAssetsList.push(totalAssets);
        liabilitiesList.push(liabilities);
        netWorthList.push(netWorth);
        m160List.push(liabilities * 1.6);
        m130List.push(liabilities * 1.3);
      }
      
      // Update UI elements
      document.getElementById('metric-initial-capital').innerText = formatCurrency(capital);
      document.getElementById('metric-annual-draw').innerText = formatCurrency(annualDrawAmount);
      document.getElementById('metric-growth-multiple').innerText = (totalAssets / capital).toFixed(1) + 'x';
      document.getElementById('metric-port-assets').innerText = formatCurrency(totalAssets);
      document.getElementById('metric-port-liabilities').innerText = formatCurrency(liabilities);
      document.getElementById('metric-port-net').innerText = formatCurrency(netWorth);
      document.getElementById('chart-title').innerText = 'Portfolio Assets, Liabilities & Survival Lines (投資組合資產、負債與生存警戒線) - ' + formatCurrency(capital, 0) + ' Initial Capital';
      
      const mrElement = document.getElementById('metric-port-min-mr');
      if (liabilities === 0) {
        mrElement.innerText = 'N/A (無負債)';
        mrElement.style.color = 'var(--text-primary)';
      } else {
        mrElement.innerText = minMR.toFixed(1) + '%';
        if (minMR >= 160) {
          mrElement.style.color = 'var(--accent-green)';
        } else if (minMR >= 130) {
          mrElement.style.color = 'var(--accent-gold)';
        } else {
          mrElement.style.color = 'var(--accent-red)';
        }
      }
      
      // Handle Warning Callout Box
      const warningBox = document.getElementById('safety-warning');
      if (drawMethod === 'sell') {
        warningBox.className = 'warning-box success';
        warningBox.innerHTML = '<span>目前資金取得方式為賣出持股，沒有質押負債與維持率斷頭風險；請觀察終點淨值與長期提領後的資產耗用速度。</span>';
      } else if (liabilities === 0) {
        warningBox.className = 'warning-box success';
        warningBox.innerHTML = '<span>✅ 帳戶目前為零負債狀態，無質押斷頭平倉風險。</span>';
      } else if (minMR >= 160) {
        warningBox.className = 'warning-box success';
        warningBox.innerHTML = '<span>✅ 歷史最低質押維持率為 ' + minMR.toFixed(1) + '%，高於 160% 安全防護線，系統運行良好。</span>';
      } else if (minMR >= 130) {
        warningBox.className = 'warning-box warning';
        warningBox.innerHTML = '<span>⚠️ 警告：歷史最低股票質押維持率為 ' + minMR.toFixed(1) + '%，已跌破 160% 安全防護線！在實際操作中，此維持率偏低，波動劇烈時面臨追繳風險，不太適合長期運行此配置。</span>';
      } else {
        warningBox.className = 'warning-box danger';
        warningBox.innerHTML = '<span>🚨 嚴重警告：歷史最低股票質押維持率已跌破 130% 斷頭線（最低僅達 ' + minMR.toFixed(1) + '%）！資產已被強制平倉處分，屬於極度危險的槓桿配置，強烈建議降低質押成數或提撥率！</span>';
      }
      
      // Update Chart
      updateChart(labels, totalAssetsList, liabilitiesList, netWorthList, m160List, m130List, firstLiquidationIndex, minMR);
    }

    function updateChart(labels, totalAssets, liabilities, netWorth, m160, m130, firstLiquidationIndex, minMR) {
      const ctx = document.getElementById('backtestChart').getContext('2d');
      
      if (chart) {
        chart.destroy();
      }
      
      const activeTheme = document.documentElement.getAttribute('theme') || 'dark';
      const gridColor = activeTheme === 'light' ? 'rgba(32, 33, 36, 0.06)' : 'rgba(255, 255, 255, 0.03)';
      const textColor = activeTheme === 'light' ? '#72706c' : '#707b85';
      const legendColor = activeTheme === 'light' ? '#202124' : '#e0e4e8';
      
      const liquidationLinePlugin = {
        id: 'liquidationLine',
        beforeDraw: (chart) => {
          const activeTheme = document.documentElement.getAttribute('theme') || 'dark';
          const lineCol = activeTheme === 'light' ? '#ad5147' : '#e67e80'; // soft red
          const labelCol = activeTheme === 'light' ? '#ad5147' : '#e67e80';
          const firstLiqIndex = chart.options.plugins.liquidationLine?.xIndex;
          if (firstLiqIndex !== undefined && firstLiqIndex !== -1) {
            const meta = chart.getDatasetMeta(0);
            const point = meta.data[firstLiqIndex];
            if (point) {
              const x = point.x;
              const ctx = chart.ctx;
              const yAxis = chart.scales.y;
              ctx.save();
              ctx.strokeStyle = lineCol;
              ctx.lineWidth = 1.5;
              ctx.setLineDash([5, 5]);
              ctx.beginPath();
              ctx.moveTo(x, yAxis.top);
              ctx.lineTo(x, yAxis.bottom);
              ctx.stroke();
              
              ctx.fillStyle = labelCol;
              ctx.font = 'bold 11px sans-serif';
              ctx.fillText('💥 首次觸發 130% 斷頭平倉', x + 6, yAxis.top + 30);
              ctx.restore();
            }
          }
        }
      };
      
      const chartDecorationsPlugin = {
        id: 'chartDecorations',
        afterDraw: (chart) => {
          const activeTheme = document.documentElement.getAttribute('theme') || 'dark';
          const ctx = chart.ctx;
          
          const textCol = activeTheme === 'light' ? '#202124' : '#d3c6aa';
          const accentCyan = activeTheme === 'light' ? '#3f7c68' : '#7fbbb3';
          const goldCol = activeTheme === 'light' ? '#ad865c' : '#dbbc7f';
          
          const totalAssetsData = chart.data.datasets[0].data;
          if (!totalAssetsData || totalAssetsData.length === 0) return;
          
          let minVal = Infinity;
          let minIdx = -1;
          for (let i = 0; i < totalAssetsData.length; i++) {
            if (totalAssetsData[i] < minVal) {
              minVal = totalAssetsData[i];
              minIdx = i;
            }
          }
          
          const latestIdx = totalAssetsData.length - 1;
          const latestVal = totalAssetsData[latestIdx];
          
          // Helper to draw a beautiful rounded pill badge above a point
          const drawBadge = (text, px, py, badgeBgColor, badgeTextColor) => {
            ctx.save();
            ctx.font = 'bold 11px sans-serif';
            const textWidth = ctx.measureText(text).width;
            const padX = 8;
            const padY = 4;
            const w = textWidth + padX * 2;
            const h = 14 + padY * 2;
            
            // Center the badge horizontally relative to the point
            let rx = px - w / 2;
            
            // Constrain horizontally within chartArea to avoid clipping at left/right edges
            if (chart.chartArea) {
              if (rx < chart.chartArea.left + 4) rx = chart.chartArea.left + 4;
              if (rx + w > chart.chartArea.right - 4) rx = chart.chartArea.right - w - 4;
            }
            
            // Position above the point (offset by height of badge + 8px gap)
            const ry = py - h - 8;
            
            // Draw rounded rectangle background
            ctx.fillStyle = badgeBgColor;
            ctx.beginPath();
            const radius = 4;
            ctx.moveTo(rx + radius, ry);
            ctx.lineTo(rx + w - radius, ry);
            ctx.quadraticCurveTo(rx + w, ry, rx + w, ry + radius);
            ctx.lineTo(rx + w, ry + h - radius);
            ctx.quadraticCurveTo(rx + w, ry + h, rx + w - radius, ry + h);
            ctx.lineTo(rx + radius, ry + h);
            ctx.quadraticCurveTo(rx, ry + h, rx, ry + h - radius);
            ctx.lineTo(rx, ry + radius);
            ctx.quadraticCurveTo(rx, ry, rx + radius, ry);
            ctx.closePath();
            ctx.fill();
            
            // Draw text
            ctx.fillStyle = badgeTextColor;
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(text, rx + w / 2, ry + h / 2 + 1);
            ctx.restore();
          };
          
          // Draw Min Point
          if (minIdx !== -1) {
            const meta = chart.getDatasetMeta(0);
            const minPoint = meta.data[minIdx];
            if (minPoint) {
              ctx.save();
              ctx.fillStyle = goldCol;
              ctx.beginPath();
              ctx.arc(minPoint.x, minPoint.y, 5, 0, Math.PI * 2);
              ctx.fill();
              
              ctx.strokeStyle = activeTheme === 'light' ? '#fff' : '#1e2326';
              ctx.lineWidth = 1.5;
              ctx.stroke();
              ctx.restore();
              
              const bg = activeTheme === 'light' ? '#f5eedb' : '#dbbc7f';
              const fg = activeTheme === 'light' ? '#8c5a2b' : '#1e2326';
              
              const minMR = chart.options.plugins.chartDecorations?.minMR;
              const hasMR = minMR !== undefined && minMR !== null && minMR !== Infinity;
              const mrText = (hasMR && liabilities[minIdx] > 0) ? ' (維持率 ' + minMR.toFixed(1) + '%)' : '';
              
              drawBadge(
                '📉 Minimum Assets (最低總資產): $' + Math.round(minVal).toLocaleString() + mrText,
                minPoint.x,
                minPoint.y,
                bg,
                fg
              );
            }
          }
          
          // Draw Latest Point
          const meta = chart.getDatasetMeta(0);
          const latestPoint = meta.data[latestIdx];
          if (latestPoint) {
            ctx.save();
            ctx.fillStyle = accentCyan;
            ctx.beginPath();
            ctx.arc(latestPoint.x, latestPoint.y, 5, 0, Math.PI * 2);
            ctx.fill();
            
            ctx.strokeStyle = activeTheme === 'light' ? '#fff' : '#1e2326';
            ctx.lineWidth = 1.5;
            ctx.stroke();
            ctx.restore();
            
            const bg = activeTheme === 'light' ? '#e8f0ec' : '#7fbbb3';
            const fg = activeTheme === 'light' ? '#2d5a4b' : '#1e2326';
            
            drawBadge(
              '📈 Latest Assets (最新總資產): $' + Math.round(latestVal).toLocaleString(),
              latestPoint.x,
              latestPoint.y,
              bg,
              fg
            );
          }
        }
      };
      
      chart = new Chart(ctx, {
        type: 'line',
        plugins: [liquidationLinePlugin, chartDecorationsPlugin],
        data: {
          labels: labels,
          datasets: [
            {
              label: 'Total Assets (投資組合總資產)',
              data: totalAssets,
              borderColor: activeTheme === 'light' ? '#3f7c68' : '#7fbbb3',
              backgroundColor: activeTheme === 'light' ? 'rgba(63, 124, 104, 0.02)' : 'rgba(127, 187, 179, 0.02)',
              borderWidth: 2.5,
              tension: 0.1,
              pointRadius: 0,
              fill: true
            },
            {
              label: 'Net Worth (投資組合淨值)',
              data: netWorth,
              borderColor: activeTheme === 'light' ? '#486f9c' : '#a7c080',
              borderWidth: 2,
              tension: 0.1,
              pointRadius: 0,
              fill: false
            },
            {
              label: 'Liabilities (投資組合負債)',
              data: liabilities,
              borderColor: activeTheme === 'light' ? '#ad5147' : '#e69875',
              borderWidth: 1.5,
              tension: 0.1,
              pointRadius: 0,
              fill: false
            },
            {
              label: '160% Safety Line (質押安全防護線)',
              data: m160,
              borderColor: activeTheme === 'light' ? 'rgba(173, 134, 92, 0.5)' : 'rgba(219, 188, 127, 0.45)',
              borderWidth: 1.2,
              borderDash: [5, 5],
              tension: 0.1,
              pointRadius: 0,
              fill: false
            },
            {
              label: '130% Liquidation Line (處分線)',
              data: m130,
              borderColor: activeTheme === 'light' ? 'rgba(173, 81, 71, 0.55)' : 'rgba(230, 126, 128, 0.55)',
              borderWidth: 1.2,
              borderDash: [3, 3],
              tension: 0.1,
              pointRadius: 0,
              fill: false
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: {
            mode: 'index',
            intersect: false,
          },
          scales: {
            x: {
              grid: {
                color: gridColor
              },
              ticks: {
                color: textColor,
                maxTicksLimit: 12
              }
            },
            y: {
              type: document.getElementById('select-scale').value,
              grid: {
                color: gridColor
              },
              ticks: {
                color: textColor,
                callback: function(value) {
                  return '$' + value.toLocaleString();
                }
              }
            }
          },
          plugins: {
            chartDecorations: {
              minMR: minMR
            },
            liquidationLine: {
              xIndex: firstLiquidationIndex
            },
            legend: {
              labels: {
                color: legendColor,
                boxWidth: 20,
                font: {
                  size: 11
                }
              }
            },
            tooltip: {
              callbacks: {
                label: function(context) {
                  let label = context.dataset.label || '';
                  if (label) {
                    label += ': ';
                  }
                  if (context.parsed.y !== null) {
                    label += '$' + Math.round(context.parsed.y).toLocaleString();
                  }
                  return label;
                }
              }
            }
          }
        }
      });
    }
  </script>
</body>
</html>
"""

    # Replace placeholder in template
    html_content = html_template.replace("DATA_PLACEHOLDER", data_json)

    # Write file
    out_dir = "raw_data/02_模型與數據/三大指數整合分析"
    os.makedirs(out_dir, exist_ok=True)
    out_html = os.path.join(out_dir, "backtest_lab.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Write to root directory for easy access
    root_html = "backtest_lab.html"
    with open(root_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Successfully generated eye-friendly interactive backtest lab HTML page at: {out_html} and {root_html}")

if __name__ == "__main__":
    main()
