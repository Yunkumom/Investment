import os
import csv
import datetime
import json
import urllib.request

def load_weekly_csv(filepath):
    """Loads a CSV with columns (Date, Adj Close) into a dictionary {date_str: price_float}."""
    data = {}
    if not os.path.exists(filepath):
        print(f"Warning: File {filepath} not found.")
        return data
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader) # skip header
        for row in reader:
            if len(row) >= 2:
                date_str = row[0]
                try:
                    price = float(row[1])
                    data[date_str] = price
                except ValueError:
                    pass
    return data

def fetch_irx_yields(start_timestamp, end_timestamp):
    """Fetches daily historical yields for ^IRX (13-week T-bill yield) from Yahoo Finance."""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/^IRX?period1={start_timestamp}&period2={end_timestamp}&interval=1d"
    print(f"Fetching ^IRX yield data from Yahoo Finance chart API...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    with urllib.request.urlopen(req, timeout=15) as response:
        data = json.loads(response.read().decode('utf-8'))
        
    result = data['chart']['result'][0]
    timestamps = result['timestamp']
    close_prices = result['indicators']['quote'][0]['close']
    
    yields = {}
    for ts, close in zip(timestamps, close_prices):
        if close is not None:
            # Convert timestamp to YYYY-MM-DD
            dt = datetime.datetime.fromtimestamp(ts)
            date_str = dt.strftime("%Y-%m-%d")
            yields[date_str] = float(close)
            
    print(f"Loaded {len(yields)} daily yield data points for ^IRX.")
    return yields

def get_nearest_yield(date_str, yields_dict):
    """Finds the yield for date_str. If missing (holiday/weekend), looks backward up to 7 days."""
    target_dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    for days_back in range(8):
        check_dt = target_dt - datetime.timedelta(days=days_back)
        check_str = check_dt.strftime("%Y-%m-%d")
        if check_str in yields_dict:
            return yields_dict[check_str]
    return None

def calculate_max_drawdown(nav_series):
    """Calculates the maximum drawdown of a NAV series."""
    peak = nav_series[0]
    max_dd = 0.0
    for val in nav_series:
        if val > peak:
            peak = val
        dd = (val - peak) / peak
        if dd < max_dd:
            max_dd = dd
    return max_dd * 100.0

def main():
    # File paths
    ndx_file = 'raw_data/02_模型與數據/NDX_那斯達克100指數/NDX_history_1wk_yahoo_adj_close.csv'
    spx_file = 'raw_data/02_模型與數據/SPX_標普500指數/SPX_history_1wk_yahoo_adj_close.csv'
    sox_file = 'raw_data/02_模型與數據/SOX_半導體指數/SOX_history_1wk_yahoo_adj_close.csv'
    
    # Load prices
    ndx_prices = load_weekly_csv(ndx_file)
    spx_prices = load_weekly_csv(spx_file)
    sox_prices = load_weekly_csv(sox_file)
    
    # Get all weekly dates from NDX file (which starts in 1985-09-30)
    dates = sorted(list(ndx_prices.keys()))
    print(f"Total weekly dates in NDX history: {len(dates)} (from {dates[0]} to {dates[-1]})")
    
    # Fetch yields
    # 1985-09-30 timestamp is 496924800, 2026-05-28 is 1780000000
    yields = fetch_irx_yields(496924800, 1780000000)
    
    # Generate BOXX Proxy Price (starting at $10.00)
    boxx_price = 10.00
    fee_annual = 0.20  # BOXX expense ratio
    
    # Generate QLD Proxy Price with Cost Drag (starting at $10.00)
    qld_price = 10.00
    qld_expense_ratio = 0.95  # QLD expense ratio (0.95% annual)
    qld_borrow_spread = 0.40   # Financing cost spread (0.40% annual)
    
    combined_rows = []
    last_valid_yield = None
    
    for i, date_str in enumerate(dates):
        # 1. Fetch yield for this week
        y_val = get_nearest_yield(date_str, yields)
        if y_val is None:
            y_val = last_valid_yield if last_valid_yield is not None else 7.04
        else:
            last_valid_yield = y_val
            
        # 2. Compound weekly BOXX and QLD prices
        if i == 0:
            boxx_price = 10.00
            qld_price = 10.00
        else:
            # BOXX
            adj_annual = max(0.0, y_val - fee_annual)
            weekly_ret_boxx = (1 + adj_annual / 100.0) ** (1.0 / 52.0) - 1.0
            boxx_price *= (1.0 + weekly_ret_boxx)
            
            # QLD (2x NDX weekly returns minus financing cost and manager fee)
            prev_ndx = ndx_prices[dates[i-1]]
            curr_ndx = ndx_prices[date_str]
            ndx_ret = (curr_ndx / prev_ndx) - 1.0
            
            # Borrowing rate = T-bill yield + spread
            borrow_annual = max(0.0, y_val + qld_borrow_spread)
            weekly_borrow_cost = (1 + borrow_annual / 100.0) ** (1.0 / 52.0) - 1.0
            
            # Manager fee rate
            weekly_fee_cost = (1 + qld_expense_ratio / 100.0) ** (1.0 / 52.0) - 1.0
            
            # Leveraged return with cost drag
            qld_ret = 2.0 * ndx_ret - weekly_borrow_cost - weekly_fee_cost
            qld_price *= (1.0 + qld_ret)
            
        # 3. Get SPX, SOX and NDX prices
        spx_val = spx_prices.get(date_str, "")
        sox_val = sox_prices.get(date_str, "")
        ndx_val = ndx_prices.get(date_str, "")
        
        combined_rows.append({
            "Date": date_str,
            "SPX_Price": spx_val,
            "SOX_Price": sox_val,
            "NDX_Price": ndx_val,
            "T_Bill_Yield_%": y_val,
            "BOXX_Proxy_Price": boxx_price,
            "QLD_Proxy_Price": qld_price
        })
        
    # Write to CSV
    out_dir = "raw_data/02_模型與數據/三大指數整合分析"
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "portfolio_backtest_data_since_1985.csv")
    
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "SPX_Price", "SOX_Price", "NDX_Price", "T_Bill_Yield_Annual_Percent", "BOXX_Proxy_Price", "QLD_Proxy_Price"])
        for r in combined_rows:
            spx_s = f"{r['SPX_Price']:.2f}" if r['SPX_Price'] else ""
            sox_s = f"{r['SOX_Price']:.4f}" if r['SOX_Price'] else ""
            ndx_s = f"{r['NDX_Price']:.2f}" if r['NDX_Price'] else ""
            writer.writerow([r["Date"], spx_s, sox_s, ndx_s, f"{r['T_Bill_Yield_%']:.2f}", f"{r['BOXX_Proxy_Price']:.4f}", f"{r['QLD_Proxy_Price']:.6f}"])
            
    print(f"Successfully wrote combined weekly dataset (with QLD cost drag) to: {out_file}")
    
    # 4. Perform basic asset allocation analysis
    # Let's analyze from 1994-05-02 (since SOX data starts there)
    analysis_rows = [r for r in combined_rows if r["SOX_Price"] and r["SPX_Price"]]
    
    if len(analysis_rows) > 1:
        start_r = analysis_rows[0]
        end_r = analysis_rows[-1]
        
        years = (datetime.datetime.strptime(end_r["Date"], "%Y-%m-%d") - datetime.datetime.strptime(start_r["Date"], "%Y-%m-%d")).days / 365.25
        
        def cagr(start_v, end_v, yrs):
            return ((end_v / start_v) ** (1/yrs) - 1) * 100
            
        boxx_start = start_r["BOXX_Proxy_Price"]
        boxx_end = end_r["BOXX_Proxy_Price"]
        
        spx_start = start_r["SPX_Price"]
        spx_end = end_r["SPX_Price"]
        
        sox_start = start_r["SOX_Price"]
        sox_end = end_r["SOX_Price"]
        
        ndx_start = start_r["NDX_Price"]
        ndx_end = end_r["NDX_Price"]
        
        qld_start = start_r["QLD_Proxy_Price"]
        qld_end = end_r["QLD_Proxy_Price"]
        
        # Calculate portfolios
        nav_boxx = [10000.0]
        nav_spx = [10000.0]
        nav_sox = [10000.0]
        nav_ndx = [10000.0]
        nav_qld = [10000.0]
        
        for k in range(1, len(analysis_rows)):
            prev = analysis_rows[k-1]
            curr = analysis_rows[k]
            
            r_spx = (curr["SPX_Price"] / prev["SPX_Price"]) - 1
            r_sox = (curr["SOX_Price"] / prev["SOX_Price"]) - 1
            r_ndx = (curr["NDX_Price"] / prev["NDX_Price"]) - 1
            r_boxx = (curr["BOXX_Proxy_Price"] / prev["BOXX_Proxy_Price"]) - 1
            r_qld = (curr["QLD_Proxy_Price"] / prev["QLD_Proxy_Price"]) - 1
            
            nav_boxx.append(nav_boxx[-1] * (1 + r_boxx))
            nav_spx.append(nav_spx[-1] * (1 + r_spx))
            nav_sox.append(nav_sox[-1] * (1 + r_sox))
            nav_ndx.append(nav_ndx[-1] * (1 + r_ndx))
            nav_qld.append(nav_qld[-1] * (1 + r_qld))
            
        print("\n=== Asset Performance & Risk Analysis (1994-05-02 to 2026-05-28) ===")
        print(f"Analysis Period: {years:.2f} years")
        print(f"BOXX (Cash Proxy)   : CAGR = {cagr(10000, nav_boxx[-1], years):.2f}%, Max Drawdown = {calculate_max_drawdown(nav_boxx):.2f}%")
        print(f"SPX (S&P 500)       : CAGR = {cagr(10000, nav_spx[-1], years):.2f}%, Max Drawdown = {calculate_max_drawdown(nav_spx):.2f}%")
        print(f"NDX (Nasdaq-100)    : CAGR = {cagr(10000, nav_ndx[-1], years):.2f}%, Max Drawdown = {calculate_max_drawdown(nav_ndx):.2f}%")
        print(f"QLD (2x Nasdaq-100) : CAGR = {cagr(10000, nav_qld[-1], years):.2f}%, Max Drawdown = {calculate_max_drawdown(nav_qld):.2f}%")
        print(f"SOX (Semiconductor) : CAGR = {cagr(10000, nav_sox[-1], years):.2f}%, Max Drawdown = {calculate_max_drawdown(nav_sox):.2f}%")
        
        # Standalone from 1985
        spx_85 = [r["SPX_Price"] for r in combined_rows]
        boxx_85 = [r["BOXX_Proxy_Price"] for r in combined_rows]
        qld_85 = [r["QLD_Proxy_Price"] for r in combined_rows]
        yrs_85 = (datetime.datetime.strptime(combined_rows[-1]["Date"], "%Y-%m-%d") - datetime.datetime.strptime(combined_rows[0]["Date"], "%Y-%m-%d")).days / 365.25
        
        print("\n=== Long-Term Performance & Risk (1985-09-30 to 2026-05-28) ===")
        print(f"Period: {yrs_85:.2f} years")
        print(f"BOXX (Cash Proxy)   : CAGR = {cagr(boxx_85[0], boxx_85[-1], yrs_85):.2f}%, Max Drawdown = {calculate_max_drawdown(boxx_85):.2f}%")
        print(f"SPX (S&P 500)       : CAGR = {cagr(spx_85[0], spx_85[-1], yrs_85):.2f}%, Max Drawdown = {calculate_max_drawdown(spx_85):.2f}%")
        print(f"QLD (2x Nasdaq-100) : CAGR = {cagr(qld_85[0], qld_85[-1], yrs_85):.2f}%, Max Drawdown = {calculate_max_drawdown(qld_85):.2f}%")

if __name__ == "__main__":
    main()
