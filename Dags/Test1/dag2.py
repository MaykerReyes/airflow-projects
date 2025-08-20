# Import the necessary modules from Airflow
from __future__ import annotations
import pendulum
from airflow.models.dag import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# Define the default arguments for the DAG. These will be applied to all tasks unless overridden.
with DAG(
    dag_id="simple_linear_dag2",
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    schedule=None,  # This DAG will not run automatically
    catchup=False,  # If true, backfills runs for any missed schedule intervals
    tags=["example", "basics"],
) as dag:
    
    # Task 1: A BashOperator that simply prints a message.
    # This is often used for simple shell commands.
    start_task = BashOperator(
        task_id="start_workflow",
        bash_command="echo 'Starting the simple linear workflow'",
    )

    # Task 2: A PythonOperator that calls a Python function.
    # This is great for custom logic that you write in Python.
    def process_data_function():
        """A simple Python function to simulate data processing."""
        print("Processing data...")
        # In a real-world scenario, you might read a file, process data,
        # and then write it to a database.
        print("Data processed successfully!")

    process_data_task = PythonOperator(
        task_id="process_data",
        python_callable=process_data_function,
    )

    # Task 3: Another BashOperator to indicate the end of the workflow.
    end_task = BashOperator(
        task_id="end_workflow",
        bash_command="echo 'Workflow finished!'",
    )

    # Define the dependencies between the tasks.
    # This shows the order of execution: start_task runs first, then
    # process_data_task, and finally end_task.
    start_task >> process_data_task >> end_task
