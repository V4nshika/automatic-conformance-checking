import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from datetime import datetime

def ohe(data):
    """
    Performs one_hot_encoding on categorical columns of the provided datset/log
    as well as changes timestamp columns to seconds

    Args:
    data: The event log with anomalies that we need to detect.

    Returns:
    pandas.DataFrame: One hot encoded data.
    """

    #Separating categorical columns from the rest
    categorical_columns = pd.DataFrame()
    rest = pd.DataFrame()
    for column in data.columns:
        if data[column].dtype == 'object':
            categorical_columns[column] = data[column]
        else:
            rest[column] = data[column]

    #Converting timestamp columns from dtype Datetime to seconds(int/float)
    timestamp_columns = data.select_dtypes(include=['datetime64']).columns.tolist()
    timestamp_column = data.select_dtypes(include=['datetime64[ns, UTC]']).columns.tolist()
    rest[timestamp_column] = rest[timestamp_column].astype(int) // 10 ** 9
    for column in timestamp_columns:
        rest[column] = pd.to_datetime(data[column]).astype('int64') // 10 ** 9
        rest[column] = rest[column].astype('int32')

    #One hot endocing the categorical columns
    ohe = OneHotEncoder()
    encoded_categorical = ohe.fit_transform(categorical_columns)
    encoded_categorical_df = pd.DataFrame(encoded_categorical.toarray(),
                                          columns=ohe.get_feature_names_out(categorical_columns.columns))

    one_hot_encoded_data = pd.concat([encoded_categorical_df, rest], axis=1)
    #returning the one hot encoded data
    return one_hot_encoded_data
