# pandas_investigation.py
import pandas as pd
df = pd.read_json("https://api.acodingtutor.com/sales")
pt = pd.pivot_table(df, index="Product", 
                        columns="Colour", 
                        values="Quantity", 
                        aggfunc="sum")
pt.fillna(0, inplace=True)
# add a new totals column
pt["Totals"] = pt.sum(axis=1)
# create a totals row
totals_row = pt.sum(axis=0).to_frame().T
totals_row.index = ["Totals"]
final_pivot_table = pd.concat([pt, totals_row])

print (final_pivot_table)



