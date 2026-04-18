import sys
from airflow import DAG
#from airflow.operators.python import PythonOperator
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta

sys.path.append('/opt/airflow/api-request')
from insert_records import main

# def safe_main_callable():
#     from insert_records import main
#     return main()
#     #print("This is an example task")

default_args = {
    'description':'A DAG to orchestrate data',
    'start_date':datetime(2026, 4, 12),
    'catchup':False,
}

dag = DAG(
    dag_id='weather-api-orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=5)
)

with dag:
    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=main
    )
    #task2


# from airflow import DAG
# from airflow.operators.python import PythonOperator
# from datetime import datetime, timedelta


# def example_task():
#     print("This is an example task")

# default_args = {
#     'description':'A DAG to orchestrate data',
#     'start_date':datetime(2026, 4, 9),
#     'catchup':False,
# }

# dag = DAG(
#     dag_id='weather-api-orchestrator',
#     default_args=default_args,
#     schedule=timedelta(minutes=1)
# )

# with dag:
#     task1 = PythonOperator(
#         task_id='example_task',
#         python_callable=example_task
#     )



