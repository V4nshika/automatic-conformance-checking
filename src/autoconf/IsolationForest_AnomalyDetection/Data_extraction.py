#!/usr/bin/env python
# coding: utf-8

# In[4]:


from pycelonis.pql import PQL, PQLColumn
import pandas as pd

def data_extraction_for_isolation_forests(data_model, table_name):
    # Find the specified table
    table = data_model.get_tables().find(table_name)
    
    # Get the column names from the table
    column_names = [column.name for column in table.get_columns()]

    # Create a PQL object
    pql = PQL()

    # Create PQLColumns for each column name
    for name in column_names:
        query = f'"{table_name}"."{name}"'
        pql.columns.append(PQLColumn(name=name, query=query))

    # Export the data as a DataFrame
    df = data_model.export_data_frame(pql)
    df = pd.DataFrame(df)
    return df

# Usage example
# data_model=run_pycelonis_data_connection('your_base_url', 'your_api_token', 'path_to_event_log.xes', 'data_pool_name', 'data_model_name', 'table_name')
# table_name = "data_table"
# dataframe = data_extraction_for_isolation_forests(data_model, table_name)


# In[ ]:




