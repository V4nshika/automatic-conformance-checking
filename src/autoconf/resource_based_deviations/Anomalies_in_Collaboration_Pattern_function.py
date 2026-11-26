#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pycelonis.pql import PQL, PQLColumn
import pandas as pd
def export_resource_resource_data(data_model, table_name):
    """
    Exports resource-resource pair data from a given data model and table.

    Args:
    data_model: The data model object from Pycelonis.
    table_name (str): The name of the table to be queried.

    Returns:
    pandas.DataFrame: DataFrame containing Colaboration data.
    """
    pql = PQL() #Querying in pql with column object

    pql.columns.append(PQLColumn(name="Case_id", query='"data_table_CASES"."case:concept:name"')) # Case_id column
    pql.columns.append(PQLColumn(name="Source_Resource", query='SOURCE("data_table"."org:resource")')) #Creating Source Resource column
    pql.columns.append(PQLColumn(name="Target_Resource", query='TARGET("data_table"."org:resource")')) #Creating Target Resource column

    
    #Returning the exported dataframe from the olap table
    return data_model.export_data_frame(pql)

# Example usage
# Colab_df = export_resource_activity_data(data_model, 'your_table_name')


# In[3]:


import pandas as pd
def find_handover_anomalies(df, threshold):
    # Group by Source_Resource and Target_Resource, count unique cases and create a list of cases
    grouped = df.groupby(['Source_Resource', 'Target_Resource'])['Case_id'].agg(['nunique', list]).reset_index()
    grouped.columns = ['Source_Resource', 'Target_Resource', 'Cases_Count', 'Case_List']

    # Calculate the total cases each source resource is involved in handover
    total_cases_per_resource = grouped.groupby('Source_Resource')['Cases_Count'].sum()
    
    # Calculate the percentage of cases for each resource-resource pair
    grouped['Percentage'] = (grouped['Cases_Count'] / grouped['Source_Resource'].map(total_cases_per_resource)) * 100

    # Find anomalies and display them
    anomalies = grouped[grouped['Percentage'] < threshold]
    return anomalies

# Example usage
# Deviations = find_handover_anomalies(Colab_df, 1)
#user can input threshold accordingly


# In[ ]:




