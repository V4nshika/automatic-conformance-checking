#!/usr/bin/env python
# coding: utf-8



import pycelonis
import pm4py
from pycelonis.pql import PQL, PQLColumn, PQLFilter, OrderByColumn
import pandas as pd
import warnings

def run_pycelonis_data_connection(base_url, api_token, event_log_path, data_pool_name, data_model_name, table_name):
    """
    Runs the Pycelonis data connection process.
    
    Args:
    base_url (str): The base URL for the Celonis EMS API.
    api_token (str): The API token for accessing Celonis.
    event_log_path (str): Path to the event log file.
    data_pool_name (str): Name of the data pool.
    data_model_name (str): Name of the data model.
    table_name (str): Name of the data table.

    Returns:
    None
    """
    # Suppress warnings
    warnings.filterwarnings("ignore")

    # Establishing connection to the Celonis EMS API
    celonis = pycelonis.get_celonis(base_url=base_url, api_token=api_token, key_type='USER_KEY')

    # Importing the event log
    data = pm4py.read_xes(event_log_path)
    # Fetching/Creating the data pool
    data_pools_collection = celonis.data_integration.get_data_pools()
    existing_data_pools = [dp for dp in data_pools_collection if dp.name == data_pool_name]
    data_pool = existing_data_pools[0] if existing_data_pools else celonis.data_integration.create_data_pool(data_pool_name)

    # Fetching/Creating the data model
    data_models_collection = data_pool.get_data_models()
    existing_data_models = [dm for dm in data_models_collection if dm.name == data_model_name]
    data_model = existing_data_models[0] if existing_data_models else data_pool.create_data_model(data_model_name)
    # Fetching/Creating the data table
    try:
        data_pool.create_table(df=data, table_name=table_name, drop_if_exists=False)
    except:
        pass  # Assuming the table already exists
    
    # Adding the table from the pool to the model
    try:
        model_table = data_model.add_table(name=table_name, alias=table_name)
    except:
        pass  # Assuming the table already exists in the data model

    # Reloading the data model
    # data_model.reload()
    # Process Configuration
    tables = data_model.get_tables()
    activities = tables.find(table_name)
    process_configuration = data_model.create_process_configuration(
        activity_table_id=activities.id,
        case_id_column="case:concept:name",
        activity_column="concept:name",
        timestamp_column="time:timestamp",
    )
    return data_model

# Example usage
# data_model=run_pycelonis_data_connection('your_base_url', 'your_api_token', 'path_to_event_log.xes', 'data_pool_name', 'data_model_name', 'table_name')
