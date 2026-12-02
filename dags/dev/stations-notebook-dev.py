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
    tags=['kraken', 'dev', 'commit:32c69bf5a2195f5637d8b4123b796f1c3a29502d'],
) as dag:
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/pierrelepottier-kraken/stations-notebook:32c69bf5a2195f5637d8b4123b796f1c3a29502d@sha256:1a4940111c080a65a7eba9b6c1031d889e4050f9b359efeebeda28e5d35e850f',
        environment=literal({'OUTPUT_DIR': '/job/reports'}),
        mounts=[Mount(target=literal('/job/reports'), source='kraken-stations-notebook-dev-output', type="volume")],
        retries=0,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(minutes=60),
        force_pull=True,
        mount_tmp_dir=False,
        auto_remove="success",
    )
