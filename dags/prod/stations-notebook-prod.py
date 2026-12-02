# Généré par Kraken à partir du manifeste du dépôt stations-notebook.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-notebook-prod',
    schedule='20 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:a51b1073092c6765a2b99169b8d65f78c739b932'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-notebook:a51b1073092c6765a2b99169b8d65f78c739b932@sha256:afbc3c51805161364a4d8b132df49d326c628100df3b58c657bce91bc81c07b6',
        environment=literal({'OUTPUT_DIR': '/job/reports'}),
        mounts=[Mount(target=literal('/job/reports'), source='kraken-stations-notebook-output-prod', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
