
from .Data_extraction import data_extraction_for_isolation_forests
from ..resource_based_deviations.Pycelonis_Data_Connection_function import run_pycelonis_data_connection
import pandas as pd
from .One_Hot_Encoding import ohe
from .Dimensionality_reduction import Principal_Component_Analysis_
from sklearn.ensemble import IsolationForest
import numpy as np
import matplotlib.pyplot as plt


def Isolation_Forest(data_model,table_name):
    """
    Performs Isolation forest algorithm on given event log.

    Args:
    data_model: The data_model from where the table can be extracted.
    table_name (str): Name of the table we need to perform isolation forest on.

    Returns:
    Anomalies_IF: pandas.DataFrame that contains the anomalies out of the event log.
    anomalies_ranked_IF: pandas.DataFrame that contains ranked anomalies.
    """

    log = data_extraction_for_isolation_forests(data_model,table_name)

    log_ohe=ohe(log)

    log_pca=Principal_Component_Analysis_(log_ohe)

    Iso_For = IsolationForest(n_estimators=100, contamination=0.05, bootstrap=False)

    Iso_For.fit(log_pca)

    scores=Iso_For.decision_function(log_pca)
    
    case_ranks_if = pd.DataFrame(
        {'case:concept:name': log['case:concept:name'], 'concept:name': log['concept:name'],
         'AnomalyScore':scores, 'AnomalyLabel': Iso_For.predict(log_pca)})

    Anomalies_IF = case_ranks_if[case_ranks_if['AnomalyLabel'] == -1]

    anomaly_ranked_IF = case_ranks_if.sort_values('AnomalyScore')
    return Anomalies_IF, anomaly_ranked_IF

