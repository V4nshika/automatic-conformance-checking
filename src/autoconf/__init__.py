from .anomaly_check_gpt.gpt import find_anomaly_with_gpt

from .resource_based_deviations.Pycelonis_Data_Connection_function import run_pycelonis_data_connection
from .resource_based_deviations.Batching_Identification import export_batch_data, process_batch_data
from .resource_based_deviations.Four_eyes_principle_function import perform_four_eyes_principle_analysis
from .resource_based_deviations.Different_Resource_Rework_functions import export_rework_data, process_rework_data
from .resource_based_deviations.Anomalies_in_Collaboration_Pattern_function import export_resource_resource_data, find_handover_anomalies

from .IsolationForest_AnomalyDetection.Isolation_Forest import Isolation_Forest

from .declarative_constraints.Constraint_Handler import event_log_constraint_extraction
import string
import random
import os
import pycelonis

OP_DIRECTORY = ''
DATA_MODEL = ''

def write_file(data, reference='', format='.csv'):
    filename = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(10)) + format
    file_path = os.path.join(OP_DIRECTORY, filename)

    if format == '.csv':
        data.to_csv(file_path, index=False)
    elif format == '.txt':
        with open(file_path, 'w') as file:
            file.write(data)

    print(f"Output created at {OP_DIRECTORY} with the name: {filename} and reference: {reference}") if reference else print(f"Output created at {OP_DIRECTORY} with the name: {filename}")

def connect_celonis(base_url, api_token, event_log_path, data_pool_name, data_model_name, table_name):
    global DATA_MODEL
    DATA_MODEL = run_pycelonis_data_connection(base_url, api_token, event_log_path, data_pool_name, data_model_name, table_name)

def check_gpt(data_table, openai_api_key):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        dfg_text, variants_text = find_anomaly_with_gpt(DATA_MODEL, data_table, openai_api_key)
        write_file(dfg_text, reference='DFG', format='.txt')
        write_file(variants_text, reference='Variants', format='.txt')
    else:
        print("DATA_MODEL not set")

def batching_identification(data_table):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        iob_df = export_batch_data(DATA_MODEL, data_table)
        result_dict = process_batch_data(iob_df)
        for key, value in result_dict.items():
            write_file(value, key)
    else:
        print("DATA_MODEL not set")

def four_eyes(data_table):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        result_df = perform_four_eyes_principle_analysis(DATA_MODEL, data_table)
        write_file(result_df)
    else:
        print("DATA_MODEL not set")   


def diff_res_rework(data_table):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        rework_df = export_rework_data(DATA_MODEL, data_table)
        rework_result_df = process_rework_data(rework_df)
        write_file(rework_result_df)
    else:
        print("DATA_MODEL not set")

def anomalies_in_collaboration_pattern(data_table, threshold):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        coll_df = export_resource_resource_data(DATA_MODEL, data_table)
        anomalies = find_handover_anomalies(coll_df, threshold)
        write_file(anomalies)
    else:
        print("DATA_MODEL not set")

def isolation_forest(data_table):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        Anomalies_IF, anomaly_ranked_IF = Isolation_Forest(DATA_MODEL, data_table)
        write_file(Anomalies_IF, reference='anomalies out of event log')
        write_file(anomaly_ranked_IF, reference='ranked anomalies')
    else:
        print("DATA_MODEL not set")

def declarative_constraints_anomaly(data_table, activities_to_constraint, constraints, percentage_of_instances):
    if isinstance(DATA_MODEL, pycelonis.ems.data_integration.data_model.DataModel):
        value_list = event_log_constraint_extraction(DATA_MODEL, data_table, activities_to_constraint, constraints, percentage_of_instances)
        value = str(value_list)
        write_file(value, format='.txt')
    else:
        print("DATA_MODEL not set")