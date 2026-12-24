import pandas as pd
from python.config import RAW_DIR,PROCESSED_DIR,TABLE_FILES
DATES={'orders':['order_purchase_timestamp','order_approved_at','order_delivered_carrier_date','order_delivered_customer_date','order_estimated_delivery_date'],'reviews':['review_creation_date','review_answer_timestamp'],'order_items':['shipping_limit_date']}
def main():
 PROCESSED_DIR.mkdir(parents=True,exist_ok=True)
 for table,filename in TABLE_FILES.items():
  path=RAW_DIR/filename
  if not path.exists(): raise FileNotFoundError(f'Missing source file: {path}')
  df=pd.read_csv(path)
  for col in DATES.get(table,[]):
   if col in df.columns: df[col]=pd.to_datetime(df[col],errors='coerce')
  df.to_csv(PROCESSED_DIR/f'{table}_clean.csv',index=False)
  print(f'{table}: {len(df):,} rows | missing cells: {df.isna().sum().sum():,}')
if __name__=='__main__': main()
