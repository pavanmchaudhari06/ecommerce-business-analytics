import pandas as pd
from sqlalchemy import create_engine
from python.config import RAW_DIR,TABLE_FILES,DATABASE_URL
def main():
 if not DATABASE_URL: raise RuntimeError('Set DATABASE_URL before loading data.')
 engine=create_engine(DATABASE_URL)
 for table,filename in TABLE_FILES.items():
  path=RAW_DIR/filename
  if not path.exists(): raise FileNotFoundError(f'Missing source file: {path}')
  df=pd.read_csv(path); df.to_sql(table,engine,if_exists='replace',index=False,chunksize=5000,method='multi')
  print(f'Loaded {table}: {len(df):,} rows')
if __name__=='__main__': main()
