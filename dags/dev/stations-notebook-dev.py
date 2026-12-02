# Généré par Kraken à partir du manifeste du dépôt stations-notebook.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-notebook-dev',
    schedule='20 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'dev', 'commit:a51b1073092c6765a2b99169b8d65f78c739b932'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-notebook:a51b1073092c6765a2b99169b8d65f78c739b932@sha256:4f6db1ff2541b9cb54b28c0e8dd82578af110ded178c1ca9498be97c47e6cace',
        environment=literal({'OUTPUT_DIR': '/job/reports'}),
        mounts=[Mount(target=literal('/job/reports'), source='kraken-stations-notebook-dev-output', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
