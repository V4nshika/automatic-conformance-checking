#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pycelonis.pql import PQL, PQLColumn

def export_batch_data(data_model, table_name):
    """
    Executes a PQL query to fetch data for batch analysis.

    Args:
    data_model: The data model object from Pycelonis.
    table_name (str): The name of the table to be queried.

    Returns:
    pandas.DataFrame: Exported data frame with batch information.
    """
    # Creating PQL query
    pql = PQL()
    pql.columns.append(PQLColumn(name="Case_id", query=f'"{table_name}_CASES"."case:concept:name"'))  # Case_id column
    pql.columns.append(PQLColumn(name="Activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'))  # Activity column
    pql.columns.append(PQLColumn(name="Resource", query=f'TARGET("{table_name}"."org:resource")'))  # Resource column
    pql.columns.append(PQLColumn(name="Start_time", query=f'SOURCE("{table_name}"."time:timestamp")'))  # Start_time column
    pql.columns.append(PQLColumn(name="End_time", query=f'TARGET("{table_name}"."time:timestamp")'))  # End_time column

    # Exporting data frame
    iob_df = data_model.export_data_frame(pql)
    
    return iob_df

# Example usage
# iob_df = export_batch_data(data_model, 'your_table_name')


# In[2]:


from collections import defaultdict
import pandas as pd
from itertools import combinations

def process_batch_data(iob_df):
    """
    Processes batch data to classify batch types and create separate DataFrames for each type.

    Args:
    iob_df (pandas.DataFrame): Data frame containing initial batch information.

    Returns:
    dict: A dictionary containing DataFrames for simultaneous, sequential, and concurrent batches.
    """
    def classify_batch_type(row1, row2):
        if row1.Start_time == row2.Start_time and row1.End_time == row2.End_time:
            return 'Simultaneous'
        elif row1.End_time <= row2.Start_time or row2.End_time <= row1.Start_time:
            return 'Sequential'
        else:
            return 'Concurrent'

    # Creating an activity-resource mapping
    distinct_activities = iob_df['Activity'].unique()
    activity_resource_map = {a: list(iob_df[iob_df['Activity'] == a]['Resource'].unique()) for a in distinct_activities}

    # Initializing structure to store batches
    activity_batches = defaultdict(lambda: defaultdict(list))

    for activity, resources in activity_resource_map.items():
        for resource in resources:
            filtered_df = iob_df[(iob_df['Activity'] == activity) & (iob_df['Resource'] == resource)]
            filtered_df = filtered_df.assign(Start_time=filtered_df['Start_time'].round('T'),
                                             End_time=filtered_df['End_time'].round('T'))
            filtered_df = filtered_df.sort_values(['Start_time', 'End_time'])

            for row1, row2 in combinations(filtered_df.itertuples(index=False), 2):
                relation = classify_batch_type(row1, row2)
                activity_batches[(activity, resource)][relation].append(row1)

    simultaneous_data, sequential_data, concurrent_data = [], [], []

    for (activity, resource), relations in activity_batches.items():
        for relation_type, rows in relations.items():
            if rows:
                rows_df = pd.DataFrame(rows).drop_duplicates()
                count = len(rows_df)
                if relation_type == 'Simultaneous':
                    simultaneous_data.append([activity, resource, count])
                elif relation_type == 'Sequential':
                    sequential_data.append([activity, resource, count])
                elif relation_type == 'Concurrent':
                    concurrent_data.append([activity, resource, count])

    columns = ['Activity', 'Resource', 'Cases_Count']
    simultaneous_df = pd.DataFrame(simultaneous_data, columns=columns)
    sequential_df = pd.DataFrame(sequential_data, columns=columns)
    concurrent_df = pd.DataFrame(concurrent_data, columns=columns)

    return {
        "Simultaneous": simultaneous_df,
        "Sequential": sequential_df,
        "Concurrent": concurrent_df
    }

# Example usage
# batch_type_dfs = process_batch_data(iob_df)


# In[ ]:




