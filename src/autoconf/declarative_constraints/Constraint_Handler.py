import re
from collections import defaultdict, Counter
from pycelonis.pql import PQL, PQLColumn
from .Contraint_Templates  import *
from itertools import product
from itertools import combinations


CONSTRAINT_LIBRARY = {"Initial": Initial, "Final": Final, "Atmost_Once": Atmost_Once,
                      "Atleast_Once": Atleast_Once, "Never": Never,
                      "Comes_Before": Comes_Before, "Always_Comes_Before": Always_Comes_Before,
                      "Right_Before": Right_Before, "Dependency": Dependency,
                      "Sequntial_Dependency": Sequntial_Dependency, "Strict_Dependency": Strict_Dependency,
                      "Strict_Sequential_Dependency": Strict_Sequential_Dependency, "Succession": Succession,
                      "Alternative_Succession": Alternative_Succession, "Immediate_Succession": Immediate_Succession,
                      "Choice": Choice, "Not_Succession": Not_Succession,
                      "No_Concurrency": No_Concurrency}


def encode_trace(trace, mapping):
    return "".join(mapping[act] for act in trace.split(", "))


def constraints_generation(encoded_input_symbols, constraint_names):
    """
    Generates constraints based on inputs

    Args:
    encoded_input_symbols: encoded input
    constraint_names: templates of the constraints
    constraint_library: to make sure that the inputs are well defined

    Returns:
    constraint_list: Dictionary with 
                        -keys:- Constraint template
                        -values:- Parameters

    """
    constraint_list = defaultdict(list)
    global CONSTRAINT_LIBRARY
    for name in constraint_names:
        template = CONSTRAINT_LIBRARY[name]

        if template.__code__.co_argcount == 1:
            # 1 parameter: input actA
            for act in encoded_input_symbols:
                constraint_list[f"{name}"].append({"parameters": act, "regex": template(act)})

        elif template.__code__.co_argcount == 2:
            # 2 parameters: input actA, actB
            for actA, actB in combinations(encoded_input_symbols, 2):
                constraint_list[f"{name}"].append({"parameters": (actA, actB), "regex": template(actA, actB)})

    return constraint_list

def create_traces(event_log, case_id_column, activity_column):
    """
    Generate traces and their corresponding case counts from an event log DataFrame.

    Args:
    event_log (pd.DataFrame): DataFrame containing the event log data.
    case_id_column (str): Name of the column representing the Case_ID.
    activity_column (str): Name of the column representing the Activity.

    Returns:
    pd.DataFrame: DataFrame with columns for activity traces and their case counts.
    """

    # Check if the specified columns exist in the DataFrame
    if case_id_column not in event_log.columns or activity_column not in event_log.columns:
        raise ValueError("Specified columns not found in the DataFrame.")

    # Group activities by Case_ID and count the occurrences
    grouped_activities = event_log.groupby(case_id_column)[activity_column].apply(lambda x: ', '.join(x.dropna())).reset_index()
    trace_counts = grouped_activities[activity_column].value_counts().reset_index()
    trace_counts.columns = ['Activity_Trace', 'Case_Count']

    return trace_counts

def create_identity_mapping(activities):
    '''
    generates identity mapping when given a list of activities
    Args:
        activities: list of activities in the evevnt_log

    Returns: an identity mapping of the activities

    '''
    return {act: act for act in activities}
def create_reverse_mapping(mapping):
    '''
    Generates reverse mapping when provided with a mapping
    Args:
        mapping: dict, any mapping

    Returns: reverse mapping of the mapping provided

    '''
    return {v: k for k, v in mapping.items()}


def data_extraction(data_model, table_name):
    table = data_model.get_tables().find(table_name)
    column_names = [column.name for column in table.get_columns()]
    pql = PQL()
    for name in column_names:
        query = f'"{table_name}"."{name}"'
        pql.columns.append(PQLColumn(name=name, query=query))
    return data_model.export_data_frame(pql)

def event_log_constraint_extraction(data_model,table_name, activities_to_constraint, constraints, percentage_of_instances):
    '''
    Generate and recognise constraints from an event log using preset patterns or regular expressions kept in a constraint library.

    Args:
    data_model: data model from where the table can be extracted
    activities to constraint: activities that we want o put the oncstraints on
    constraints: names of the constraints.
    table name: name of the table we need to perform contraint extraction on.
    percentage_of_instances: Indicates the minimum number of instances that a constraint must hold for in order for it to be deemed valid.

    Returns:
    res_: established constraints and, if available, the corresponding decoded parameters, as found in the reverse mapping.

    '''

    global CONSTRAINT_LIBRARY
    regex4constraints = {}

    event_log=data_extraction(data_model,table_name)

    #event_log=pm4py.read_xes("datasets/receipt.xes")
    print(event_log.columns)
    case_id= input("please enter the name of your Case ID column: ")
    activity = input("please enter the name of your Activity column: ")
    trace_list = create_traces(event_log, case_id, activity)
    constraint_list=constraints_generation(activities_to_constraint, constraints)
    try:
        for key, value in constraint_list.items():
            template = CONSTRAINT_LIBRARY[key]
            arg_count = 2 if template.__code__.co_argcount == 2 else 1
            regex4constraints.update({f"{key}:{','.join(map(str, item)) if arg_count == 2 else str(item)}": template(
                *item) if arg_count == 2 else template(item) for item in value})
    except KeyError:
        pass

    sum_case = sum(trace_list["Case_Count"])
    cnt = Counter()
    mapping=create_identity_mapping(event_log['concept:name'].unique())
    reverse_mapping=create_reverse_mapping(mapping)
    for _, rows in trace_list.iterrows():
        encoded_trace = encode_trace(rows["Activity_Trace"],mapping)
        cnt.update({key: rows["Case_Count"] for key, regex in regex4constraints.items() if
                    (flag := re.fullmatch(regex, encoded_trace)) and flag.group() != ''})

    return [
        f"{split[0]}:{', '.join(reverse_mapping[p] for p in split[1].split(',')) if len(split[1].split(',')) > 1 else reverse_mapping[split[1]]}"
        for split, value in cnt.items() if value >= sum_case * percentage_of_instances]

