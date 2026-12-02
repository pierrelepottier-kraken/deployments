# Généré par Kraken à partir du manifeste du dépôt kraken-sample-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal

with DAG(
    dag_id='kraken-sample-python-prod',
    schedule='30 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:d3624e632bb9e8ba1ed2b70e577dd52adb88bb96'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-sample-python:d3624e632bb9e8ba1ed2b70e577dd52adb88bb96@sha256:dc591e02a43342fa7db4a3afcdfaf4a4da44b763840f02f0601778a58f906d58',
        environment=literal({}),
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
