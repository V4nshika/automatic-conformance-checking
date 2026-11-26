#!/usr/bin/env python
# coding: utf-8

# In[3]:

from pycelonis.pql import PQL, PQLColumn
import pandas as pd
def export_resource_activity_data(data_model, table_name):
    """
    Exports resource-activity performance data from a given data model and table.

    Args:
    data_model: The data model object from Pycelonis.
    table_name (str): The name of the table to be queried.

    Returns:
    pandas.DataFrame: DataFrame containing resource-activity performance data.
    """
    pql = PQL() #Querying in pql with column object

    pql.columns.append(PQLColumn(name="Case_id", query=f'"{table_name}_CASES"."case:concept:name"')) #Creating Case_id Column
    pql.columns.append(PQLColumn(name="Source_Activity", query=f'SOURCE("{table_name}"."CONCEPT:NAME")')) #Creating Activity Column
    pql.columns.append(PQLColumn(name="Resource", query=f'SOURCE("{table_name}"."org:resource")')) #Creating Resource column
    pql.columns.append(PQLColumn(name="Execution_time_for_activity (hours)", query=f'HOURS_BETWEEN(SOURCE("{table_name}"."time:timestamp"),TARGET("{table_name}"."time:timestamp"))'))
    #Calculating Execution time of each activity in hours
    
    #Returning the exported dataframe from the olap table
    return data_model.export_data_frame(pql)

# Example usage
# RA_df = export_resource_activity_data(data_model, 'your_table_name')


# In[4]:


def calculate_and_identify_efficiency(RA_df):
    """
    Calculates average execution times and identifies the most and least efficient resources.

    Args:
    RA_df (pandas.DataFrame): DataFrame containing resource-activity performance data.

    Returns:
    pandas.DataFrame: DataFrame with the most and least efficient resources and times.
    """
    avg_execution_time_df = RA_df.groupby(['Source_Activity', 'Resource'])['Execution_time_for_activity (hours)'].mean().reset_index()
    avg_execution_time_df.columns = ['Activity_Name', 'Resource', 'Avg_Execution_Time'] #Remaining columns for clarity

    def efficiency(row):
        min_row = row.loc[row['Avg_Execution_Time'].idxmin()]
        max_row = row.loc[row['Avg_Execution_Time'].idxmax()]
        return pd.Series({
            'Most_Efficient_Resource': min_row['Resource'],
            'Most_Efficient_Time (hours)': min_row['Avg_Execution_Time'],
            'Least_Efficient_Resource': max_row['Resource'],
            'Least_Efficient_Time (hours)': max_row['Avg_Execution_Time']
        })
    
    
    return avg_execution_time_df.groupby('Activity_Name').apply(efficiency).reset_index()

# Example usage
# performance_df = calculate_and_identify_efficiency(RA_df)


# In[ ]:




