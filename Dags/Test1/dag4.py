from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def saludar():
    print("Hola desde Python en Airflow")

default_args = {
    'owner': 'admin',
    'start_date': datetime(2025, 8, 16),
}

with DAG(
    dag_id='dag_4',
    default_args=default_args,
    schedule_interval=None,
    catchup=False
) as dag:

    tarea_python = PythonOperator(
        task_id="saludar_python",
        python_callable=saludar
    )
