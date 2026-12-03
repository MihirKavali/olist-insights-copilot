use catalog databricks_ws;

create schema if not exists databricks_ws.olist_bronze;

create schema if not exists databricks_ws.olist_silver;

create schema if not exists databricks_ws.olist_gold;

CREATE SCHEMA IF NOT EXISTS olist_ops;

create volume if not exists olist_bronze.landing;
create volume if not exists olist_ops.staging;