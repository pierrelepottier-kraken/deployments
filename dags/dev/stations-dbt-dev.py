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
    tags=['kraken', 'dev', 'commit:c2356e084b40538ae038bb567f3aa82a160bb208'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-dbt:c2356e084b40538ae038bb567f3aa82a160bb208@sha256:e225f4028eb9710d45d67ed665ce40bb4a7b32e05e1a8f4b18b362e8fa1cd3a6',
        environment=literal({'OUTPUT_DIR': '/job/output'}),
        mounts=[Mount(target=literal('/job/output'), source='kraken-stations-dbt-dev-output', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
