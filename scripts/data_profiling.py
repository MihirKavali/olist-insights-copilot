SRC = f"/Volumes/databricks_ws/olist_bronze/landing"
DST = f"/Volumes/databricks_ws/olist_ops/staging/raw"
for f in dbutils.fs.ls(SRC):
    if f.name.endswith(".csv"):
        dbutils.fs.cp(f.path, f"{DST}/{f.name}")
        dbutils.fs.rm(f.path)




catalog="databricks_ws"
RAW="/Volumes/databricks_ws/olist_ops/staging/raw"
display(dbutils.fs.ls(RAW))

 
def read(name):
    return(
        spark.read.option("header","True").option("multiline","True").option("escape",'"').csv(f"{RAW}/{name}"
    ))
orders=read("olist_orders_dataset.csv")
items=read("olist_order_items_dataset.csv")
products=read("olist_products_dataset.csv")
sellers=read("olist_sellers_dataset.csv")
payments=read("olist_order_payments_dataset.csv")
customers=read("olist_customers_dataset.csv")
reviews=read("olist_order_reviews_dataset.csv")
cat_tr=read("product_category_name_translation.csv")

 
import pyspark.sql.functions as F
def null_profile(df, name):
    total = df.count()
    nulls = df.select([F.sum(F.col(c).isNull().cast("int")).alias(c) for c in df.columns]).first().asDict()
    rows = [(c, n, round(100 * n / total, 2)) for c, n in nulls.items()]
    print(f"{name}: {total} rows")
    display(spark.createDataFrame(rows, ["column", "nulls", "null_pct"]))

for name, df in [("orders", orders), ("items", items), ("payments", payments),
                 ("reviews", reviews), ("customers", customers),
                 ("sellers", sellers), ("products", products)]:
    null_profile(df, name)

# COMMAND ----------
# Duplicate keys
print("orders dup order_id:", orders.groupBy("order_id").count().filter("count > 1").count())
print("reviews dup review_id:", reviews.groupBy("review_id").count().filter("count > 1").count())
print("reviews with >1 row per order:", reviews.groupBy("order_id").count().filter("count > 1").count())
print("items dup (order_id, order_item_id):",
      items.groupBy("order_id", "order_item_id").count().filter("count > 1").count())
print("customers dup customer_id:", customers.groupBy("customer_id").count().filter("count > 1").count())

# COMMAND ----------
# Order status and timestamp logic
display(orders.groupBy("order_status").count())

delivered = orders.filter("order_status = 'delivered'")
print("delivered but no delivery date:", delivered.filter("order_delivered_customer_date IS NULL").count())
print("delivered before purchase:", orders.filter(
    F.col("order_delivered_customer_date") < F.col("order_purchase_timestamp")).count())

# COMMAND ----------
# Text consistency: states, cities, categories, scores
display(customers.groupBy("customer_state").count().orderBy("customer_state"))
print("distinct cities:", customers.select("customer_city").distinct().count(),
      "| distinct after lower+trim:",
      customers.select(F.lower(F.trim("customer_city"))).distinct().count())

print("review scores outside 1-5:", reviews.filter(~F.col("review_score").isin("1","2","3","4","5")).count())

missing_cat = (products.join(cat_tr, "product_category_name", "left_anti")
               .filter("product_category_name IS NOT NULL")
               .select("product_category_name").distinct())
display(missing_cat)



