"""
Sample DAG for data pipeline
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

# Default arguments for DAG
default_args = {
    'owner': 'data-team',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2024, 1, 1),
}

# Define DAG
dag = DAG(
    'sample_data_pipeline',
    default_args=default_args,
    description='Sample data pipeline DAG',
    schedule_interval='@daily',
    catchup=False,
)


def extract_data():
    """Extract data task"""
    print("Extracting data...")
    # Add extraction logic here


def transform_data():
    """Transform data task"""
    print("Transforming data...")
    # Add transformation logic here


def load_data():
    """Load data task"""
    print("Loading data...")
    # Add loading logic here


# Define tasks
extract_task = PythonOperator(
    task_id='extract_data',
    python_callable=extract_data,
    dag=dag,
)

transform_task = PythonOperator(
    task_id='transform_data',
    python_callable=transform_data,
    dag=dag,
)

load_task = PythonOperator(
    task_id='load_data',
    python_callable=load_data,
    dag=dag,
)

# Define dependencies
extract_task >> transform_task >> load_task
