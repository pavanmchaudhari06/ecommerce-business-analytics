from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
RAW_DIR=ROOT/'data'/'raw'
PROCESSED_DIR=ROOT/'data'/'processed'
DATABASE_URL=os.getenv('DATABASE_URL')
TABLE_FILES={'orders':'olist_orders_dataset.csv','order_items':'olist_order_items_dataset.csv','customers':'olist_customers_dataset.csv','products':'olist_products_dataset.csv','sellers':'olist_sellers_dataset.csv','payments':'olist_order_payments_dataset.csv','reviews':'olist_order_reviews_dataset.csv','geolocation':'olist_geolocation_dataset.csv','category_translation':'product_category_name_translation.csv'}
