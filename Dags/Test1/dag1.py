from airflow import DAG
#from airflow.operators.python_operator import PythonOperator
from airflow.operators.python import PythonOperator
from datetime import datetime

def tarea_prueba():
    print("¡Airflow funciona correctamente!")

default_args = {
    'owner': 'admin',
    'start_date': datetime(2025, 8, 16),
}

with DAG(
    dag_id='dag_prueba',
    default_args=default_args,
    schedule_interval=None,  # Ejecutar manualmente
    catchup=False
) as dag:

    t1 = PythonOperator(
        task_id='tarea_prueba',
        python_callable=tarea_prueba
    )
