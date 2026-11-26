#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pycelonis.pql import PQL, PQLColumn, PQLFilter

def export_rework_data(data_model, table_name):
    """
    Executes a PQL query to identify rework activities.

    Args:
    data_model: The data model object from Pycelonis.
    table_name (str): The name of the table to be queried.

    Returns:
    pandas.DataFrame: Exported data frame with rework information.
    """
    # Creating PQL query
    pql = PQL()
    pql.columns.append(PQLColumn(name="Case_id", query=f'"{table_name}"."case:concept:name"'))  # Case_id column
    pql.columns.append(PQLColumn(name="Activity", query=f'"{table_name}"."CONCEPT:NAME"'))  # Activity column
    pql.columns.append(PQLColumn(name="Resource", query=f'"{table_name}"."org:resource"'))  # Resource column
    pql.columns.append(PQLColumn(name="Rework_act_count", query=f'CALC_REWORK (INDEX_ACTIVITY_TYPE ( "{table_name}"."concept:name" )>1,"{table_name}"."concept:name")'))  # Rework count column

    # Adding filter for rework
    pql.filters.append(PQLFilter(query=f'FILTER CALC_REWORK (INDEX_ACTIVITY_TYPE ( "{table_name}"."concept:name" )>1,"{table_name}"."concept:name")>0'))

    # Exporting data frame
    rework_df = data_model.export_data_frame(pql)
    
    return rework_df

# Example usage
# rework_df = export_rework_data(data_model, 'your_table_name')


# In[ ]:


import pandas as pd

def process_rework_data(rework_df):
    """
    Processes the rework data to identify activities and resources involved in rework.

    Args:
    rework_df (pandas.DataFrame): Data frame containing rework information.

    Returns:
    pandas.DataFrame: Processed data frame highlighting reworked activities and resources.
    """
    # Processing rework data
    rework_result_df = (
        rework_df[rework_df.duplicated(subset=['Case_id', 'Activity'], keep=False)]
        .assign(Resource_Same=lambda x: x.duplicated(subset=['Case_id', 'Activity', 'Resource'], keep=False).map({True: 'Yes', False: 'No'}))
        .query('Resource_Same == "No"')
        .groupby(['Case_id', 'Activity'])['Resource'].apply(list)
        .reset_index()
    )
    
    return rework_result_df

# Example usage
# processed_rework_df = process_rework_data(rework_df)

