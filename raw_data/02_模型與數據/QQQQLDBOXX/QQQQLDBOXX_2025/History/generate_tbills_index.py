import urllib.request
import csv
import datetime
import os

def download_fred_csv(series_id):
    """Downloads CSV data from FRED for a given series_id."""
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    print(f"Downloading {series_id} data from FRED...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8').splitlines()
    return content

def parse_fred_csv(csv_lines):
    """Parses FRED CSV lines into a dictionary of {date_str: yield_rate_float}."""
    data = {}
    reader = csv.reader(csv_lines)
    header = next(reader)
    for row in reader:
        if len(row) < 2:
            continue
        date_str = row[0]
        val_str = row[1].strip()
        # FRED uses '.' to represent missing data on holidays/weekends
        if val_str and val_str != '.':
            try:
                data[date_str] = float(val_str)
            except ValueError:
                pass
    return data

def generate_weekly_index(rates_dict, start_date_str, end_date_str, fee_annual=0.0):
    """
    Generates a weekly Monday-to-Monday wealth index starting at 100.
    Aligns with FRED daily rates using a forward-fill method for holidays.
    """
    start_dt = datetime.datetime.strptime(start_date_str, "%Y-%m-%d")
    end_dt = datetime.datetime.strptime(end_date_str, "%Y-%m-%d")
    
    # Generate all Mondays from start to end
    current_dt = start_dt
    mondays = []
    while current_dt <= end_dt:
        if current_dt.weekday() == 0:  # Monday is 0
            mondays.append(current_dt)
        current_dt += datetime.timedelta(days=1)
        
    index_value = 100.0
    results = []
    
    # To forward-fill, we'll keep track of the last seen valid rate
    last_valid_rate = None
    
    # We will step week by week
    for i, mon_dt in enumerate(mondays):
        mon_str = mon_dt.strftime("%Y-%m-%d")
        
        # Find the rate for this Monday. If missing, look backward up to 7 days
        rate = None
        for days_back in range(8):
            check_dt = mon_dt - datetime.timedelta(days=days_back)
            check_str = check_dt.strftime("%Y-%m-%d")
            if check_str in rates_dict:
                rate = rates_dict[check_str]
                break
                
        if rate is None:
            # If no rate is found (e.g. before the series start), default to 0.0 or last valid
            rate = last_valid_rate if last_valid_rate is not None else 0.0
        else:
            last_valid_rate = rate
            
        # If this is the start date, index is exactly 100
        if i == 0:
            results.append({
                "Date": mon_str,
                "Yield_Annual_%": rate,
                "Weekly_Return_%": 0.0,
                "Bills_Index": index_value
            })
            continue
            
        # Calculate weekly return
        # Subtract annual fee (e.g. 0.20% manager fee for BOXX proxy)
        adjusted_annual_rate = max(0.0, rate - fee_annual)
        
        # Compound formula: weekly_return = (1 + adjusted_annual_rate/100)^(1/52) - 1
        weekly_return = (1 + adjusted_annual_rate / 100.0) ** (1.0 / 52.0) - 1.0
        
        index_value *= (1.0 + weekly_return)
        
        results.append({
            "Date": mon_str,
            "Yield_Annual_%": rate,
            "Weekly_Return_%": weekly_return * 100.0,
            "Bills_Index": index_value
        })
        
    return results

def main():
    # Use DGS3MO (3-Month Treasury Constant Maturity Rate) which is Bond Equivalent Yield (BEY)
    series_id = "DGS3MO" 
    start_date = "1985-09-30"
    end_date = "2025-07-14"
    
    # Replicating BOXX: subtract 0.20% fee. For pure T-bills, set fee_annual = 0.0
    fee_annual = 0.20 
    
    try:
        csv_lines = download_fred_csv(series_id)
        rates_dict = parse_fred_csv(csv_lines)
        
        print("Generating weekly compounding index...")
        results = generate_weekly_index(rates_dict, start_date, end_date, fee_annual)
        
        output_file = "raw_data/02_模型與數據/QQQQLDBOXX/QQQQLDBOXX_2025/History/real_t_bills_index_boxx_proxy.csv"
        
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Annual_Yield_Percent", "Weekly_Return_Percent", "T_Bill_Total_Return_Index"])
            for r in results:
                writer.writerow([r["Date"], f"{r['Yield_Annual_%']:.4f}", f"{r['Weekly_Return_%']:.6f}", f"{r['Bills_Index']:.6f}"])
                
        print(f"Successfully generated real T-bill wealth index and saved to: {output_file}")
        print("First 5 rows:")
        for r in results[:5]:
            print(f"  {r['Date']}: Yield={r['Yield_Annual_%']:.2f}%, Index={r['Bills_Index']:.4f}")
        print("Latest 5 rows:")
        for r in results[-5:]:
            print(f"  {r['Date']}: Yield={r['Yield_Annual_%']:.2f}%, Index={r['Bills_Index']:.4f}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
