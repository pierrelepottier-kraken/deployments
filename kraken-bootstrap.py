# Généré par Kraken à partir du manifeste du dépôt kraken-bootstrap.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=["kraken", '7a0e95bf39e47af8afbba4b1ef15d2cb0cc46283'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-bootstrap:7a0e95bf39e47af8afbba4b1ef15d2cb0cc46283',
        environment=literal({'OUTPUT_DIR': '/job/output'}),
        mounts=[Mount(target="/job/output", source='kraken-kraken-bootstrap-output', type="volume")],
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
