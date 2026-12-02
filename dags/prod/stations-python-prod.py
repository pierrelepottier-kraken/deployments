# Généré par Kraken à partir du manifeste du dépôt stations-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal
from docker.types import Mount

with DAG(
    dag_id='stations-python-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:009193d218221455102b6d4817fda92ec51f423c'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-python:009193d218221455102b6d4817fda92ec51f423c@sha256:61891b6bd590de6b5cbef249b4d008d116b996292a5c024d6eca454e0d5f5010',
        environment=literal({'OUTPUT_DIR': '/job/output'}),
        mounts=[Mount(target=literal('/job/output'), source='kraken-stations-python-output-prod', type="volume")],
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
