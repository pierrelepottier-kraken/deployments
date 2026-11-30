# Généré par Kraken à partir du manifeste du dépôt stations-notebook.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-notebook',
    schedule='20 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=["kraken", 'a655bbde61472da6d6e2782686c97f9128c90266'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-notebook:a655bbde61472da6d6e2782686c97f9128c90266',
        environment=literal({'OUTPUT_DIR': '/job/reports'}),
        mounts=[Mount(target=literal('/job/reports'), source='kraken-stations-notebook-output', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
