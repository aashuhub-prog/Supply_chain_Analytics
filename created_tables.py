#Date Table#
import pandas as pd
date_range = pd.date_range(start='2025-03-01', end='2025-05-31', freq='D')
df = pd.DataFrame({
    'date': date_range,
    'year': date_range.year,
    'month': date_range.month,
    'day': date_range.day,
    'day_name': date_range.day_name(),
    'month_name': date_range.month_name(),
    'week_of_year': date_range.isocalendar().week,
    'is_weekend': date_range.dayofweek.isin([5, 6])
})
#exchange_rates table

import pandas as pd
import requests
from datetime import datetime, timedelta

APP_ID = "<REPLACE_YOUR_APP_ID>"

start_date = datetime(2025, 3, 1)
end_date   = datetime(2025, 5, 17)

dates_list = []
rates_list = []

current = start_date

while current <= end_date:
    date_str = current.strftime("%Y-%m-%d")       # for API
    display_date = current.strftime("%m/%d/%Y")   # for table
    
    # IMPORTANT: URL MUST BE ONE SINGLE LINE
    url = f'https://openexchangerates.org/api/historical/{date_str}.json?app_id=<APi>&symbols=INR' #9c7d3d25cb50461b9151ba9d2dc6f818

    try:
        response = requests.get(url)
        data = response.json()
        rate = data["rates"]["INR"]
    except Exception as e:
        print(f"Error fetching {date_str}: {e}")
        rate = None

    dates_list.append(display_date)
    rates_list.append(rate)

    current += timedelta(days=1)

exchange_rate = pd.DataFrame({
    "date": dates_list,
    "USD_INR_rate": rates_list
})

exchange_rate
# merged table #

import pandas as pd

orders_df = q.cells("Postgres9")
products_df = q.cells("Postgres6")
exchange_rates_df = q.cells("Python3")

orders_df['product_id'] = pd.to_numeric(orders_df['product_id'],errors = 'coerce')
orders_df['customer_id'] = pd.to_numeric(orders_df['customer_id'],errors = 'coerce')

orders_df = orders_df.dropna(subset=['product_id','customer_id'])
orders_df[['product_id','customer_id']] = orders_df[['product_id','customer_id']].astype(int)

orders_df['order_placement_date'] = pd.to_datetime(orders_df['order_placement_date'])

orders_df['agreed_delivery_date'] = pd.to_datetime(orders_df['agreed_delivery_date'])

orders_df['actual_delivery_date'] = pd.to_datetime(orders_df['actual_delivery_date'])

exchange_rates_df['date'] = pd.to_datetime(exchange_rates_df['date'])

merged_df = orders_df.merge(products_df,on='product_id',how='left')
merged_df = merged_df.merge(exchange_rates_df,left_on="order_placement_date",right_on="date",how="left")

merged_df['total_amount_INR'] = merged_df['price_INR'] * merged_df['order_qty']

final_df = merged_df[[
    'order_id','order_placement_date','customer_id','product_id','product_name','category','order_qty','agreed_delivery_date','actual_delivery_date','delivery_qty','In Full','On Time','On Time In Full','total_amount_INR'
]]

final_df

#KPI table calculations

import pandas as pd


order_lines = q.cells("'fact_order_line'!A2:K24532", first_row_header=True)
order_aggregate = q.cells("'fact_order_aggregate'!A2:F13654", first_row_header=True)



total_order_lines = len(order_lines)


line_fill_rate = order_lines['In Full'].mean() * 100
volume_fill_rate = (order_lines['delivery_qty'].sum() / 
                     order_lines['order_qty'].sum()) * 100

total_orders = len(order_aggregate)
on_time_delivery = (order_aggregate['on_time']).mean() * 100
order_aggregate['in_full'] = pd.to_numeric(order_aggregate['in_full'], errors='coerce')
in_full_delivery = (order_aggregate['in_full']).mean() * 100
order_aggregate['otif'] = pd.to_numeric(order_aggregate['otif'], errors='coerce')
otif_delivery = (order_aggregate['otif']).mean() * 100
dataf = pd.DataFrame({
    "KPI": [
        "total_order_lines",
        "Line_Fill_Rate",
        "Volume_fill_rate",
        "Total Orders",
        "On Time Delivery",
        "In Full Delivery",
        "otif_delivery"
    ],
    "Value": [
        total_order_lines,
        line_fill_rate,
        volume_fill_rate,
        total_orders,
        on_time_delivery,
        f"{in_full_delivery}",
        otif_delivery
    ]
})

dataf
#------

