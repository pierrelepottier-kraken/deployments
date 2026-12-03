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
    tags=['kraken', 'prod', 'commit:29a25dce3f24585e453a47601b47f6e222da5568'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-notebook:29a25dce3f24585e453a47601b47f6e222da5568@sha256:adeffe0d1ba691cc212a91a9e7394d6b85b96fd1febf2fcdc0939cfb17d0e0a2',
        environment=literal({'OUTPUT_DIR': '/job/reports'}),
        mounts=[Mount(target=literal('/job/reports'), source='kraken-stations-notebook-output-prod', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
