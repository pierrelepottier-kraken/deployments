# Généré par Kraken à partir du manifeste du dépôt kraken-sample-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal

with DAG(
    dag_id='kraken-sample-python-dev',
    schedule='30 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'dev', 'commit:70e2d4b295f056a29d02b206f49f68829accbddd'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-sample-python:70e2d4b295f056a29d02b206f49f68829accbddd@sha256:2cf2ea159aa8d85a58a49265639464b1b9ace1629cf1c0866de18f710a1730b4',
        environment=literal({}),
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
