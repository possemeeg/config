# Running manual steps example
source ~/bi_etl/bi_etl_venv/bin/activate
python3 ./bi_sql_queries/app_main.py --query premium_v2_marketing.sql --config ../bi_airflow/utilities/config.yml --start_date 2021-12-08 --end_date 2021-12-09
