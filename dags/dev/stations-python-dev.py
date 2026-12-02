# Généré par Kraken à partir du manifeste du dépôt stations-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-python-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'dev', 'commit:4eaf27602f90564bea3b0629b367fa747927cca9'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-python:4eaf27602f90564bea3b0629b367fa747927cca9@sha256:3e9abc9c61aba26a3bea86b5b6721c4a74ac9bf581168ab597cbbe05949adfb9',
        environment=literal({'OUTPUT_DIR': '/job/output'}),
        mounts=[Mount(target=literal('/job/output'), source='kraken-stations-python-dev-output', type="volume")],
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
