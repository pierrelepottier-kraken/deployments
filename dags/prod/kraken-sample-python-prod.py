# Généré par Kraken à partir du manifeste du dépôt kraken-sample-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal

with DAG(
    dag_id='kraken-sample-python-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:e3b5782305eb10ddfd5a3373c2dcb7c117e931b9'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-sample-python:e3b5782305eb10ddfd5a3373c2dcb7c117e931b9@sha256:941193887d00c276c0bb415a6f6c7873d050da4ba02836486388e3d9dab9d844',
        environment=literal({}),
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
