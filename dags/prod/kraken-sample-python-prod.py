# Généré par Kraken à partir du manifeste du dépôt kraken-sample-python.
from datetime import datetime, timedelta, timezone

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG, literal

with DAG(
    dag_id='kraken-sample-python-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    is_paused_upon_creation=False,
    tags=['kraken', 'prod', 'commit:cacfd3973386724654eb6eb2898bbda7d1792be3'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/kraken-sample-python:cacfd3973386724654eb6eb2898bbda7d1792be3@sha256:ed1b5a8e857a1351c212a5fd06798129939049ee0d99056e0681588c341ff1c8',
        environment=literal({}),
        retries=2,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=30),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
