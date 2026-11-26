import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

def Principal_Component_Analysis_(data):

    non_numeric_columns = data.select_dtypes(exclude=['number']).columns.tolist()
    timestamp_columns = []
    for column in data.columns:
        if pd.api.types.is_datetime64_any_dtype(data[column]):
            timestamp_columns.append(column)

    df_numeric = data.drop(columns=non_numeric_columns)

    for column in timestamp_columns:
        df_numeric[column] = pd.to_datetime(data[column]).astype(int) / 10 ** 9  # Convert to seconds

    scaler = StandardScaler()
    df_scaled = scaler.fit_transform(df_numeric)
    non_numeric_columns = data.select_dtypes(exclude=['number']).columns.tolist()


    pca = PCA(n_components=2)
    pca_result = pca.fit_transform(df_scaled)

    pca_df = pd.DataFrame(data=pca_result, columns=['PC1', 'PC2'])

    final_df = pd.concat([data, pca_df], axis=1)

    return final_df