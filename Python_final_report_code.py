import pandas as pd
import numpy_financial as npf
import random

def get_natural_inflation(years):
    # 保持原有邏輯：模擬 2.0% - 2.5% 的自然通膨率 [cite: 5, 9, 30]
    return [round(random.uniform(0.02, 0.025), 4) for _ in range(years)]

def run_final_project():
    print("\n" + "=" * 50)
    print("              資產未來價值計算器")
    print("=" * 50)
    
    try:
        # 1. 互動式輸入 (保持不變)
        stock_amt = float(input("請輸入『全球股票ETF』金額 (預設 600,000): ") or 600000)
        bond_amt = float(input("請輸入『美國國債』金額 (預設 300,000): ") or 300000)
        cash_amt = float(input("請輸入『現金』金額 (預設 100,000): ") or 100000)
        years = int(input("請輸入預測年數 (預設 20): ") or 20)
        
        # 2. 核心財務計算 (保持不變) [cite: 8, 20-25]
        assets = ['全球股票ETF', '美國國債', '現金']
        amounts = [stock_amt, bond_amt, cash_amt]
        returns = [0.08, 0.04, 0.01] 
        
        total_amt = sum(amounts)
        weights = [a / total_amt for a in amounts]
        weighted_return = sum(w * r for w, r in zip(weights, returns))

        # --- 功能一：資產配置摘要表 --- [cite: 20-25]
        print("\n【資產配置摘要表】")
        line1 = "+-----------------+------------+----------+--------------+"
        print(line1)
        print(f"| {'資產名稱':<12} | {'金額':^10} | {'權重':^8} | {'預期報酬率':^10} |")
        print(line1)
        for a, am, w, r in zip(assets, amounts, weights, returns):
            print(f"| {a:<12} | {am:>10,.0f} | {w:>8.0%} | {r:>12.1%} |")
        print(line1)
        print(f"| 總計/加權金額: {total_amt:>12,.0f} TWD  回報率: {weighted_return:>9.2%} |")
        print("+--------------------------------------------------------+")

        # 3. 通膨侵蝕模擬計算 (保持不變) [cite: 17, 31-32]
        inflation_path = get_natural_inflation(years)
        curr_nominal = total_amt
        curr_real = total_amt
        
        # --- 功能二輸出：修復對齊線條 --- [cite: 27-32]
        print("\n【通膨侵蝕與實質價值模擬器】")
        line2 = "+------+------------+----------------+----------------+"
        print(line2)
        print(f"| {'年份':^4} | {'預估通膨':^8} | {'名目資產(帳面)':^14} | {'實質購買力':^14} |")
        print(line2)
        
        display_years = [1, 5, 10, 15, years]
        for i in range(1, years + 1):
            curr_nominal *= (1 + weighted_return)
            curr_real = curr_real * (1 + weighted_return) / (1 + inflation_path[i-1])
            
            if i in display_years:
                print(f"|  {i:02d}  |   {inflation_path[i-1]:>6.2%}   | {curr_nominal:>14,.0f} | {curr_real:>14,.0f} |")
        
        print(line2)

        # 4. 最終目標折現摘要 [cite: 10, 31-32]
        avg_inflation = sum(inflation_path) / len(inflation_path)
        print("\n【未來目標折現分析】")
        print("-" * 50)
        print(f"• 目前總資產: {total_amt:,.0f} TWD")
        print(f"• 預測組合年化報酬率: {weighted_return:.2%}")
        print(f"• 假設平均年自然通膨率: {avg_inflation:.2%}")
        print(f"● {years} 年後名目資產 (帳面): {curr_nominal:,.0f} TWD")
        print(f"● {years} 年後實質購買力 (現值): {curr_real:,.0f} TWD")
        print("-" * 50 + "\n")

    except ValueError:
        print("!! 錯誤：請輸入正確的數字格式 !!")

if __name__ == "__main__":
    run_final_project()