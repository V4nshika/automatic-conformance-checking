#!/usr/bin/env python
# coding: utf-8

# In[ ]:


from pycelonis.pql import PQL, PQLColumn, PQLFilter
import pandas as pd

def perform_four_eyes_principle_analysis(data_model, table_name):
    """
    Performs PQL querying and aggregation for the Four Eyes Principle analysis.

    Args:
    data_model: The data model object from Pycelonis.
    table_name (str): The name of the table to be queried.

    Returns:
    pandas.DataFrame: Aggregated results of the analysis.
    """
    # Creating PQL query
    pql = PQL()
    pql.columns.append(PQLColumn(name="Case_id", query=f'"{table_name}_CASES"."case:concept:name"'))  # Case_id column
    pql.columns.append(PQLColumn(name="Activity_1", query=f'SOURCE("{table_name}"."CONCEPT:NAME")'))  # Activity_1 column
    pql.columns.append(PQLColumn(name="Activity_2", query=f'TARGET("{table_name}"."CONCEPT:NAME")'))  # Activity_2 column
    pql.columns.append(PQLColumn(name="Resource", query=f'TARGET("{table_name}"."org:resource")'))  # Resource column
    pql.columns.append(PQLColumn(name="Number of times violating in a case", query=f'Sum(CASE WHEN SOURCE("{table_name}"."org:resource")=TARGET("{table_name}"."org:resource") THEN 1 ELSE 0 END)'))  # Count of violations

    # Adding filter
    pql.filters.append(PQLFilter(query=f'FILTER SOURCE("{table_name}"."org:resource")= TARGET("{table_name}"."org:resource")'))  # Filter for same resource

    # Exporting data frame
    fep_df = data_model.export_data_frame(pql)

    # Aggregating results
    fep_result_df = fep_df.groupby(['Activity_1', 'Activity_2']).agg({'Case_id': 'nunique', 'Resource': lambda x: list(set(x))}).reset_index()
    fep_result_df.rename(columns={'Case_id': 'Violating_Cases_count', 'Resource': 'Resources_involved'}, inplace=True)

    return fep_result_df

# Example usage
# result_df = perform_four_eyes_principle_analysis(data_model, 'table_name')

