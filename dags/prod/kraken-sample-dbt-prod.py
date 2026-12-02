# Généré par Kraken à partir du manifeste du dépôt kraken-sample-dbt.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal

with DAG(
    dag_id='kraken-sample-dbt-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:c3c36350cb3cbfcaf2cbb0701a9c5ae315bcbefa'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-sample-dbt:c3c36350cb3cbfcaf2cbb0701a9c5ae315bcbefa@sha256:f2832069933c02299d54eca36b162b685593a5b0ff5ac15c6cb429038c01ad43',
        environment=literal({}),
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
