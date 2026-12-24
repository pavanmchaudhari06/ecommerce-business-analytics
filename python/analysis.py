import pandas as pd
from python.config import RAW_DIR,TABLE_FILES
def read(t): return pd.read_csv(RAW_DIR/TABLE_FILES[t])
def main():
 orders,items,customers=read('orders'),read('order_items'),read('customers'); products,payments,reviews=read('products'),read('payments'),read('reviews'); trans=read('category_translation')
 x=items.merge(products[['product_id','product_category_name']],on='product_id',how='left').merge(trans,on='product_category_name',how='left')
 x=x.merge(orders[['order_id','customer_id','order_status','order_purchase_timestamp','order_delivered_customer_date','order_estimated_delivery_date']],on='order_id',how='left').merge(customers[['customer_id','customer_unique_id','customer_state']],on='customer_id',how='left')
 d=x[x.order_status.eq('delivered')].copy(); d['revenue']=pd.to_numeric(d.price,errors='coerce'); d['purchase']=pd.to_datetime(d.order_purchase_timestamp,errors='coerce'); d['delivered']=pd.to_datetime(d.order_delivered_customer_date,errors='coerce'); d['estimated']=pd.to_datetime(d.order_estimated_delivery_date,errors='coerce'); d['delivery_days']=(d.delivered-d.purchase).dt.total_seconds()/86400; d['is_late']=d.delivered>d.estimated
 print('TOP CATEGORIES\n',d.groupby('product_category_name_english',dropna=False).revenue.sum().sort_values(ascending=False).head(10)); print('STATE SALES\n',d.groupby('customer_state').revenue.sum().sort_values(ascending=False).head(10))
 co=orders.merge(customers[['customer_id','customer_unique_id']],on='customer_id'); counts=co.groupby('customer_unique_id').order_id.nunique(); print(f'Repeat customer rate: {counts.ge(2).mean()*100:.2f}%')
 print('PAYMENT METHODS\n',payments.groupby('payment_type').order_id.nunique().sort_values(ascending=False))
 s=d.groupby('seller_id').agg(avg_days=('delivery_days','mean'),line_items=('order_id','count'),late_share=('is_late','mean')).query('line_items>=10').sort_values('avg_days',ascending=False); print('SELLER DELIVERY (min 10 items)\n',s.head(10))
 rv=orders[['order_id','order_delivered_customer_date','order_estimated_delivery_date']].merge(reviews[['order_id','review_score']],on='order_id',how='left'); a=pd.to_datetime(rv.order_delivered_customer_date,errors='coerce'); b=pd.to_datetime(rv.order_estimated_delivery_date,errors='coerce'); rv['delivery_group']='Unknown'; ok=a.notna()&b.notna(); rv.loc[ok,'delivery_group']='On time'; rv.loc[ok&(a>b),'delivery_group']='Late'; print('REVIEWS BY DELIVERY\n',rv.groupby('delivery_group').review_score.agg(['mean','count']))
if __name__=='__main__': main()
