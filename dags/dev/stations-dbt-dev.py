# Généré par Kraken à partir du manifeste du dépôt stations-dbt.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-dbt-dev',
    schedule='15 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'dev', 'commit:c542299fe6ccd8f51964e5cc801ba765998471ff'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-dbt:c542299fe6ccd8f51964e5cc801ba765998471ff@sha256:81163b50bf44f4cf6b79f0dda2ff2c1828de4fccdaa6b1501b6bd4913ac29f03',
        environment=literal({'OUTPUT_DIR': '/job/output'}),
        mounts=[Mount(target=literal('/job/output'), source='kraken-stations-dbt-dev-output', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
