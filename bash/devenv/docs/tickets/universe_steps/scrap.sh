## comands for testing
python3 ~/bi_etl/bi_load_bigquery_db/backfill.py \
    --target_schema premium_v2 \
    --target_table universe_steps \
    --query premium_v2_universe_steps \
    --upsert_table False \
    --truncate_table True \
    --config ~/bi_airflow/utilities/config.yml \
    --gcp_credpath ~/bi_airflow//utilities/infrastructure_serviceaccount.json

python3 ~/bi_etl/bi_load_bigquery_db/backfill.py \
    --target_schema premium_v2 \
    --target_table universe_step_components \
    --query premium_v2_universe_step_components \
    --upsert_table False \
    --truncate_table True \
    --config ~/bi_airflow/utilities/config.yml \
    --gcp_credpath ~/bi_airflow//utilities/infrastructure_serviceaccount.json
