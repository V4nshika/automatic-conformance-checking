import pandas as pd
from pycelonis.pql import  PQL, PQLColumn, PQLFilter
import pycelonis
import pm4py
import warnings
from pycelonis_core.utils.errors import PyCelonisNotFoundError

base_url = "academic-celonis-k0otve.eu-2.celonis.cloud"
api_token = "<YOUR_CELONIS_API_TOKEN>"
event_log_path = "src/autoconf/datasets/receipt.xes"
data_pool_name = "Data_Pool_ACC"
data_model_name = "Data_Model_ACC"
table_name = "Receipt_ACC"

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
    # # Process Configuration
    # tables = data_model.get_tables()
    # activities = tables.find(table_name)
    # process_configuration = data_model.create_process_configuration(
    #     activity_table_id=activities.id,
    #     case_id_column="case:concept:name",
    #     activity_column="concept:name",
    #     timestamp_column="time:timestamp",
    # )
    return data_model

data_model = run_pycelonis_data_connection(base_url, api_token, event_log_path, data_pool_name, data_model_name, table_name)


def execute_PQL_query(data_model=None, columns=None, filters=None, order_by_columns=None, distinct=False, limit=None,
                      offset=None):
    """
    Get dataframe executing PQL query
    :param data_model: The data model used for querying.
    :param columns: list of PQLColumn
    :param filters: list of PQLFilter
    :param order_by_columns: list of OrderByColumnOrderByColumn
    :param distinct: True/False
    :param limit: limit parameter
    :param offset: offset parameter
    :return: dataframe with the result of the query
    """
    query = PQL(distinct=distinct, limit=limit, offset=offset)
    if columns:
        for c in columns:
            query += c
    if filters:
        for f in filters:
            query += f
    if order_by_columns:
        for o in order_by_columns:
            query += o

    result_df = data_model.export_data_frame(query)
    return result_df



def calculate_temporal_profile_task_duration(data_model, table_name):
                                             
    """
    Calculate the temporal profile for task duration.

    Parameters:
    - data_model: The data model used for querying.
    - table_name: The name of the table containing the data.

    Returns:
    - A tuple of DataFrames containing temporal profiles for aggregated statistics and detailed information.
    """

    filters = [
        PQLFilter(
            query=f'FILTER SOURCE("{table_name}"."CONCEPT:NAME") = TARGET("{table_name}"."CONCEPT:NAME");'),
        PQLFilter(
            query=f'FILTER SOURCE("{table_name}"."CONCEPT:NAME") = \'start\' AND TARGET("{table_name}"."lifecycle:transition") = \'complete\';')
    ]

    columns_dur1 = [PQLColumn(name="case_id", query=f'SOURCE("{table_name}_CASES"."case:concept:name"'),
                    PQLColumn(name="activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'),
                    PQLColumn(name="task_duration(min)",
                              query=f'minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp"))')
                    ]
    result1 = execute_PQL_query(data_model, columns_dur1, filters=filters)

    cols_dur2 = [PQLColumn(name="Activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'),
                 PQLColumn(name="max_task_duration(min)",
                           query=f'MAX(minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp"))'),
                 PQLColumn(name="min_task_duration(min)",
                           query=f'MIN(minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp")))'),
                 ]

    result2 = execute_PQL_query(data_model, cols_dur2, filters=filters)

    if result1.empty or result2.empty:
        return None, None

    return result2, result1

def calculate_temporal_profile_temporal_distance(data_model, table_name):
    """
    Calculate the temporal profile for task duration and time distance.

    Parameters:
    - data_model: The data model used for querying.
    - table_name: The name of the table containing the data.

    Returns:
    - A tuple of DataFrames containing temporal profiles for aggregated statistics and detailed information.
    """

    filters = [
        PQLFilter(query=f'FILTER SOURCE("{table_name}"."lifecycle:transition") != \'start\';')
    ]

    columns_dis1 = [PQLColumn(name="case_id", query=f'SOURCE("{table_name}_CASES"."case:concept:name")'),
                    PQLColumn(name="start_activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'),
                    PQLColumn(name="end_activity", query=f'TARGET("{table_name}"."CONCEPT:NAME")'),
                    PQLColumn(name="start_life", query=f'SOURCE("{table_name}"."lifecycle:transition")'),
                    PQLColumn(name="end_life", query=f'TARGET("{table_name}"."lifecycle:transition")'),
                    PQLColumn(name="temporal_distance(min)",
                              query=f'minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp"))')
                    ]
    result1 = execute_PQL_query(data_model, columns_dis1, filters=filters)
    cols_dis2 = [PQLColumn(name="Start_Activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'),
                 PQLColumn(name="End_Activity", query=f'TARGET("{table_name}"."CONCEPT:NAME")'),
                 PQLColumn(name="max_temporal_distance(min)",
                           query=f'MAX(minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp")))'),
                 PQLColumn(name="min_temporal_distance(min)",
                           query=f'MIN(minutes_between(SOURCE("{table_name}"."time:timestamp"), TARGET("{table_name}"."time:timestamp")))'),
                 ]
    result2 = execute_PQL_query(data_model, cols_dis2, filters=filters)
    if result1.empty or result2.empty:
        return None, None

    return result2, result1