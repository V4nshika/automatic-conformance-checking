import pycelonis
import pm4py
from pm4py.objects.log.importer.xes import importer as xes_importer
from pycelonis.pql import PQL
from pycelonis.pql.pql import PQLColumn
import json
import requests
import warnings

warnings.filterwarnings("ignore")

def create_dfg(data_model, data_table):
    # Create a PQL object
    pql = PQL()

    # Queries to create DFG abstraction
    pql.columns.append(PQLColumn(name="source_activity", query=f'SOURCE("{data_table}"."concept:name")'))
    pql.columns.append(PQLColumn(name="target_activity", query=f'TARGET("{data_table}"."concept:name")'))
    pql.columns.append(PQLColumn(name="path_count", query=f'COUNT(SOURCE("{data_table}"."concept:name"))'))

    # Apply the query and export the result as dataframe
    df = data_model.export_data_frame(pql)
    
    return df

def create_variants(data_model, data_table):
    # Create a PQL object
    pql = PQL()

    # Create variants and count
    pql.columns.append(PQLColumn(name="variant", query=f'DISTINCT(VARIANT("{data_table}"."concept:name"))'))
    pql.columns.append(PQLColumn(name="variant_count", query=f'COUNT(VARIANT("{data_table}"."concept:name"))'))

    # Apply the query and export the result as datafram
    df = data_model.export_data_frame(pql)
    
    return df

def ask_gpt(url, headers, data):
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        print("===================================================================")
        print("The API is working. Here's the response:")
        # print(response.json()) use only when other factors other than content has to be inspected
        print(response.json()['choices'][0]['message']['content'])
        print("===================================================================")
        return response.json()['choices'][0]['message']['content']
    else:
        print("===================================================================")
        print(f"Failed to access the API. Status code: {response.status_code}")
        print("Response content:", response.text)
        print("===================================================================")
        return ''

def find_anomaly_with_gpt(data_model, data_table, openai_api_key):

    # Generate DFG
    df = create_dfg(data_model=data_model, data_table=data_table)

    # Converting dataframe to JSON to hit on the OpenAI API
    activity_dict = {(row['source_activity'], row['target_activity']): row['path_count'] for index, row in df.iterrows()}
    dfg_string_keys = {f'{key[0]}->{key[1]}': value for key, value in activity_dict.items()}
    dfg_json = json.dumps(dfg_string_keys)

    # OpenAI API setup
    headers = {
        'Authorization': f'Bearer {openai_api_key}',
        'Content-Type': 'application/json'
    }

    # The URL endpoint for OpenAI's chat completions API
    url = 'https://api.openai.com/v1/chat/completions'

    # The data to hit on the API
    input_data_dfg = {
        'model': 'gpt-4-1106-preview',
        'messages': [
            {"role": "system", "content": "You are Wil van der Aalst, known as the Godfather of Process Mining. Use your domain expertise to answer the questions"},
            {"role": "user", "content": "Given is a DFG which is formed from an event log, with the respective counts. Give a process description corresponding to the original event log from this. {}".format(dfg_json)}
        ]
    }

    response_text_process_desc_dfg = ask_gpt(url=url, headers=headers, data=input_data_dfg)

    if response_text_process_desc_dfg:
        input_data_dfg_2 = {
        'model': 'gpt-4-1106-preview',
        'messages': [
            {"role": "system", "content": "You are Wil van der Aalst, known as the Godfather of Process Mining. Use your domain expertise to answer the questions"},
            {"role": "user", "content": "Given is a DFG which is formed from an event log, with the respective counts. Give a process flow description corresponding to the original process from this. {}".format(dfg_json)},
            {"role": "assistant", "content": response_text_process_desc_dfg},
            {"role": "user", "content": "Now using the process description as context, find the anomalies in the process corresponding to the DFG and order them in decreasing order of severity."}
        ]
    }

    response_text_dfg = ask_gpt(url=url, headers=headers, data=input_data_dfg_2)

    # Generate variants
    variant_df = create_variants(data_model=data_model, data_table=data_table)

    # Converting dataframe to JSON to hit on the OpenAI API
    variant_dict = {row['variant']: row['variant_count'] for index, row in variant_df.iterrows()}
    variant_json = json.dumps(variant_dict)

    # The data to hit on the API
    input_data_variants = {
        'model': 'gpt-4-1106-preview',
        'messages': [
            {"role": "system", "content": "You are Wil van der Aalst, known as the Godfather of Process Mining. Use your domain expertise to answer the questions"},
            {"role": "user", "content": "Given is a variant abstraction which is formed from an event log. Give a process flow description corresponding to the original process from this. {}".format(variant_json)}
        ]
    }

    response_text_process_desc_variants = ask_gpt(url=url, headers=headers, data=input_data_variants)

    if response_text_process_desc_variants:
        input_data_variants_2 = {
        'model': 'gpt-4-1106-preview',
        'messages': [
            {"role": "system", "content": "You are Wil van der Aalst, known as the Godfather of Process Mining. Use your domain expertise to answer the questions"},
            {"role": "user", "content": "Given is a variant abstraction which is formed from an event log. Give a process flow description corresponding to the original process from this. {}".format(variant_json)},
            {"role": "assistant", "content": response_text_process_desc_variants},
            {"role": "user", "content": "Now using the process description as context, find the anomalies in the process corresponding to this variant abstraction and order them in decreasing order of severity."}
        ]
    }

    response_text_variants = ask_gpt(url=url, headers=headers, data=input_data_variants_2)

    return response_text_dfg, response_text_variants









