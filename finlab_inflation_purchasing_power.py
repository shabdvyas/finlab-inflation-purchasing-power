import math
def future_cost(today_cost, inflation, years): return today_cost*(1+inflation)**years
def real_value(future_amount, inflation, years): return future_amount/(1+inflation)**years
def halving_years(inflation): return math.log(0.5)/math.log(1+inflation)
def main():
    for item,cost in [("Monthly groceries",15000),("School fees/year",120000),("House rent/month",25000)]:
        print(f"{item}: Rs {cost:,} today -> Rs {future_cost(cost,0.06,10):,.0f} in 10 yrs @6% inflation")
    print(f"Rs 10,00,000 kept idle for 10 yrs @6% buys like Rs {real_value(1000000,0.06,10):,.0f} today")
    print(f"Purchasing power halves in {halving_years(0.06):.1f} years at 6% inflation")
    assert abs(real_value(future_cost(1000,0.05,7),0.05,7)-1000)<1e-6
    assert future_cost(100,0.10,2)==121.00000000000001 or abs(future_cost(100,0.10,2)-121)<1e-9
if __name__=="__main__": main()
