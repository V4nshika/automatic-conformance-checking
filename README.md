> **Note:** This project was originally developed and hosted on RWTH Aachen University's GitLab as a group lab project at the Process and Data Science (PADS) Chair (2023), supervised by Alessandro Berti. Team: Lilly Puppala, Gokul Sindhu Anil, Yue Zhang and Vanshika Mishra. It is re-uploaded here for portfolio purposes, without the original commit history.
>
> **My contributions (Vanshika Mishra):** the Isolation Forest anomaly-detection module (one-hot encoding, standardisation, PCA, Isolation Forest scoring and ranking, with unit tests); the declarative constraints module, together with a teammate (regex-based constraint templates and the constraint-checking pipeline); and, in the final phase, the comparison with existing methodologies and the requirements analysis.

# Automatic Conformance Checking with Pycelonis

## 1. Introduction

This project presents a comprehensive endeavor in the field of Automatic Conformance Checking, utilizing Pycelonis and various Python libraries. We have developed and seamlessly integrated a range of features and sub-features to conduct conformance checking and to identify anomalies and deviations in numerous potential domains of a process. The features implemented in this project are:

- **Exploiting Domain Knowledge using GPT-4 for Detecting Anomalies**
- **Resource-based Deviations Detection**, which includes:
  - a) Four Eyes Principle
  - b) Rework Identification
  - c) Identification of Batching
  - d) Resource-Activity Performance
  - e) Anomalies in Collaboration Pattern
- **Anomaly Detection using Isolation Forests**
- **Declarative Constraints**
- **Temporal Profile**

While the initial development utilized the receipt log, we have made considerable updates to ensure that our features can be applied to any log without requiring hardcoded preprocessing.

We have encapsulated these functionalities into a package named `autoconf`. This packaging makes the features accessible for application on any event log, facilitating conformance checking results from various perspectives. Furthermore, each function has undergone rigorous unit testing to ensure its individual correctness.

In the following sections, we explain:
2. How to install and run the package
3. Provide detailed descriptions and use cases for each feature
4. Describe our approach to unit testing
5. Discuss future updates, improvements, and limitations.


## How to Install and Run

### PIP Packaging
The whole project is wrapped into a pip package using setuptools and wheel. The package has been named `autoconf` and the package setup information can be found under `setup.py`.

### Installation from Source Code
Ensure setuptools and wheel are already installed and `setuptools >= 65.5.0` and `wheel >= 0.42.0`. To install the package locally, run

```
cd path\to\project\folder
python setup.py sdist bdist_wheel
pip install -e . #(To install the package in edit mode)
```

### Installation from PyPi
The package can be also installed from PyPi:

```
pip install -i https://test.pypi.org/autoconf/autoconf==0.0.1
```

### How to Run
Like any other normal python package, this package needs to be imported after installing it locally.

```
import autoconf
```
Information on how to set the package specific variables, and how to call each function after importing the package is explained in the following subsections.

### Package Specific Variables

**OP_DIRECTORY**:
This is a global variable used to set the output folder as per the user requirements. This is by default '', and can be set by the user anytime as `autoconf.OP_DIRECTORY = 'path\to\folder'`, but recommended to set at the earliest, else by default it will be saved to the current directory.

**DATA_MODEL**:
This is a global variable used to hold the data model under operation. This is by default '', and is set when `connect_celonis()` is called (will be explained in the next section).

### Package Specific Functions
#### Note: The working of each of the subfunctions are explained in detail in the next main section "Features Description".

- **connect_celonis**:
    - **Description**: This is a package specific handler function which calls `resource_based_deviationsPycelonis_Data_Connection_function.run_pycelonis_data_connection()`.
    - **Input**: Base URL, API token, event log path, data pool name, data model name, table name.
    - **Process**: Sets the `DATA_MODEL` variable.
    - **Output**: `DATA_MODEL`
    - **How to Run**: `autoconf.connect_celonis(base_url, api_token, event_log_path, data_pool_name, data_model_name, table_name)`.
    - **Example**: `autoconf.connect_celonis(base_url='academic-celonis-2rxnlf.eu-2.celonis.cloud', api_token='<YOUR_CELONIS_API_TOKEN>', event_log_path='path/to/receipt.xes', data_pool_name='data_pool', data_model_name='data_model', table_name='data_table')`

- **write_file**:
    - **Description**: This is a package specific function for writing and saving files locally.
    - **Input**: data, reference(optional), format(optional, default=csv).
    - **Process**: Writes the content in the `data` variable to a file, either `.csv` for dataframes or `.txt` for text based values. The user can also supply an optional reference string. The file is written to the location pointed by `OP_DIRECTORY`.
    - **Output**: The file is saved at `OP_DIRECTORY`.
    - **How to Run**: This is an accessory function which is not called by the user, but by other functions.

- **check_gpt**:
    - **Description**: This is a package specific handler function which calls `anomaly_check_gpt.gpt.find_anomaly_with_gpt()`.
    - **Input**: data_table name, openai_api_key.
    - **Process**: Calls `find_anomaly_with_gpt()` and prints the output to the screen, and also passes the output to `write_file()`.
    - **Output**: The response in terminal and the saved text file with response.
    - **How to Run**: `autoconf.check_gpt(data_table, openai_api_key)`.
    - **Example**: `autoconf.check_gpt('data_table_1', '<YOUR_OPENAI_API_KEY>')`

- **batching_identification**:
    - **Description**: This is a package specific handler function which calls `resource_based_deviations.Batching_Identification.export_batch_data(), process_batch_data()`.
    - **Input**: data_table name.
    - **Process**: Calls `export_batch_data()` first, followed by passing the output to `process_batch_data()` and the final output is passed to `write_file()`.
    - **Output**: The saved `.csv` file.
    - **How to Run**: `autoconf.batching_identification(data_table)`.
    - **Example**: `autoconf.batching_identification('data_table')`

- **four_eyes**:
    - **Description**: This is a package specific handler function which calls `resource_based_deviations.Four_eyes_principle_function.perform_four_eyes_principle_analysis()`.
    - **Input**: data_table name.
    - **Process**: Calls `perform_four_eyes_principle_analysis()` and the output is passed to `write_file()`.
    - **Output**: The saved `.csv` file.
    - **How to Run**: `autoconf.four_eyes(data_table)`.
    - **Example**: `autoconf.four_eyes('data_table')`

- **diff_res_rework**:
    - **Description**: This is a package specific handler function which calls `resource_based_deviations.Different_Resource_Rework_functions.export_rework_data(), process_rework_data()`.
    - **Input**: data_table name.
    - **Process**: Calls `export_rework_data()` first, followed by passing the output to `process_rework_data()` and the final output is passed to `write_file()`.
    - **Output**: The saved `.csv` file.
    - **How to Run**: `autoconf.diff_res_rework(data_table)`.
    - **Example**: `autoconf.diff_res_rework('data_table')`

- **anomalies_in_collaboration_pattern**:
    - **Description**: This is a package specific handler function which calls `resource_based_deviations.Anomalies_in_Collaboration_Pattern_function.export_resource_resource_data(), find_handover_anomalies()`.
    - **Input**: data_table name, threshold.
    - **Process**: Calls `export_resource_resource_data()` first, followed by passing the output to `find_handover_anomalies()` and the final output is passed to `write_file()`.
    - **Output**: The saved `.csv` file.
    - **How to Run**: `autoconf.anomalies_in_collaboration_pattern(data_table, threshold)`.
    - **Example**: `autoconf.anomalies_in_collaboration_pattern('data_table', 1)`

- **declarative_constraints_anomaly**:
    - **Description**: This is a package specific handler function which calls `declarative_constraints.Constraint_Handler.event_log_constraint_extraction()`.
    - **Input**: data_table, activities_to_constraint, constraints, percentage_of_instances
    - **Process**: Calls `event_log_constraint_extraction()` first, followed by passing the output, which is a list to `write_file()`.
    - **Output**: The saved `.txt` file.
    - **How to Run**: `autoconf.declarative_constraints_anomaly(data_table, activities_to_constraint, constraints, percentage_of_instances)`.
    - **Example**:  `autoconf.declarative_constraints_anomaly('data_table', [‘Confirmation of receipt’], [‘Initial’], 0.2)`

# 2. Features Description

# 1. Exploiting Domain Knowledge using GPT-4 for Detecting Anomalies

## Description
The `find_anomaly_with_gpt` function is designed to detect anomalies in business processes by leveraging domain knowledge using GPT-4. It creates Directly-Follows Graphs (DFG) and variants from a provided event log and then uses GPT-4 to analyze these abstractions and generate process flow. This helps in understanding the process description and gaining domain knowledge of the process, identifying anomalies, and then ranking them. It employs libraries such as `pycelonis` for process mining, `pm4py` for process analysis, and `requests` for API communication.

## Input
- `data_model`: An object representing the data model in Pycelonis.
- `data_table`: The name of the data table in the data model.
- `openai_api_key`: The API key for accessing OpenAI's GPT-4 service.

## Process Flow
### Creating Directly-Follows Graph (DFG):
- The function `create_dfg` uses Pycelonis PQL (Process Query Language) queries to create a DFG abstraction from the event log. This graph represents the transitions between activities in the process.
- It retrieves `source_activity`, `target_activity`, and `path_count` (the count of occurrences of these transitions) and forms a DataFrame.

### Creating Variants:
- Similarly, `create_variants` generates another abstraction called 'variants', which are unique sequences of activities in the process. It counts how often each variant occurs.
- This data is also converted into a DataFrame.

### Interacting with GPT-4:
- The DFG and variant data are then converted to JSON strings.
- The function `ask_gpt` is used to send these strings to the OpenAI API, along with a context setup that simulates a conversation with Wil van der Aalst, a renowned figure in process mining. This simulation aims to extract domain-specific insights from GPT-4.
- Two sets of API calls are made for each abstraction (DFG and variants): one to get a process description and then use the description to identify anomalies and rank them.

### Extracting and Returning Analysis:
- The responses from GPT-4, which include both a process description and an anomaly analysis for each of the DFG and variant abstractions, are captured.
- These responses are returned by the function, providing insights into potential anomalies and patterns within the business process.

## Output
The function outputs two strings:
- `response_text_dfg`: Contains GPT-4's analysis of the DFG abstraction, including process description and identified anomalies.
- `response_text_variants`: Contains GPT-4's analysis of the variant abstraction, including process description and identified anomalies.

## How to Run
To execute the function, call `find_anomaly_with_gpt(data_model, data_table, openai_api_key)`, ensuring that the `data_model`, `data_table`, and `openai_api_key` are correctly set.

## Example Usage
`dfg_analysis, variant_analysis = find_anomaly_with_gpt(data_model, data_table, openai_api_key)`



## Use Cases 
A user aims to uncover inefficiencies in their business process, but their only resource is the event log, and they lack domain expertise. They wish to understand anomalies related to the process flow and variants, especially those odd cases causing noise. To facilitate this, they can employ the `find_anomaly_with_gpt` function for AI-assisted analysis. This function will not only elucidate the process flow but also pinpoint and rank anomalies, assisting the user in identifying...
## Limitations/Warning
Since the output is generated by AI, there is no guarantee of the complete correctness of the results. The accuracy depends on how well GPT-4 is informed in the field of process mining. Users should consider this when interpreting the findings and potentially use them as a starting point for further investigation rather than as definitive conclusions.

# 2. Resource-based Deviations Detection

This feature specifically focuses on identifying resource-based deviations that could occur in a process. The primary goal is to extract meaningful insights from event logs, such as identifying rework activities, batch processing characteristics, violations of the four eyes principle, resource-activity performance, and anomalies in collaboration patterns.

## 1. Four Eyes Principle Analysis

### Description
This function performs an analysis based on the Four Eyes Principle, a concept in process management where two different resources (people) must approve an action before it is finalized. The function uses Pycelonis PQL (Process Query Language) queries to identify cases where the same resource performs both the source and target activities, potentially violating this principle.

### Libraries Used
- `pycelonis.pql`: For constructing and executing PQL queries.
- `pandas`: For data manipulation and aggregation.

### Input
- `data_model`: The data model object from Pycelonis.
- `table_name`: The name of the table to be queried.

### Process Flow
- Construct a PQL query to fetch relevant columns (Case ID, Activities, Resource, and count of violations).
- Apply a filter to identify potential violations where the same resource performs both activities.
- Export the data frame and aggregate results by grouping similar activities.

### Output
- A pandas DataFrame with aggregated results, showcasing activities, resources involved, and the count of violating cases.

### How to Run

`result_df = perform_four_eyes_principle_analysis(data_model, 'table_name')`

## 2. Resource Rework Analysis

### Description
This set of functions (`export_rework_data` and `process_rework_data`) identifies activities in a process that have been repeated (rework) and which resources were involved in these reworks. It's essential for detecting inefficiencies in the process.

### Libraries Used
- `pycelonis.pql`: For PQL queries.
- `pandas`: For data processing.

### Input
- `data_model`: Data model object from Pycelonis.
- `table_name`: Name of the table in the data model.
- `rework_df`: DataFrame containing rework information.

### Process Flow
- `export_rework_data`: Constructs a PQL query to identify rework activities and exports the data frame.
- `process_rework_data`: Processes the exported data to highlight reworked activities and resources involved.

### Output
- A pandas DataFrame indicating activities with rework and the involved resources.

### How to Run

`rework_df = export_rework_data(data_model, 'your_table_name')
processed_rework_df = process_rework_data(rework_df)`

## 3. Batching Identification

### Description
Batching Identification is key in analyzing the grouping of activities within a business process. Depending on the nature (simultaneous, sequential, or concurrent), types of batching are identified. 

### Libraries Used
- `pycelonis.pql`: For constructing and executing PQL (Process Query Language) queries in Pycelonis.
- `pandas`: Essential for data manipulation and analysis.
- `collections.defaultdict`, `itertools.combinations`: Used for efficient data structuring and combination logic in the batching analysis.

### Input
- `data_model`: The data model object from Pycelonis.
- `table_name`: The name of the table in the data model.

### Process Flow
- **Construct PQL Queries**: Create queries to fetch relevant data including Case ID, Activities, Resources, Start and End times.
- **Export Data Frame**: Extract a data frame containing the necessary information for batch analysis.
- **Process Batch Data**:
  - Classify each pair of activities as simultaneous, sequential, or concurrent based on their start and end times.
  - Organize the data into separate DataFrames for each batch type.

### Types of Batches
- **Simultaneous batches**: Multiple instances of an activity start and end at the same time.
- **Sequential batches**: Activities occur one after the other, with the end time of one activity being on or before the start time of the next.
- **Concurrent batches**: Activities overlap in time but are not simultaneous.

### Output
- A dictionary containing DataFrames for each batch type: Simultaneous, Sequential, and Concurrent. Each DataFrame includes information about activities, resources involved, and the count of cases in each batch type.

### How to Run
`iob_df = export_batch_data(data_model, 'your_table_name')
batch_type_dfs = process_batch_data(iob_df)`

## 4. Resource-Activity Performance

### Description
The Resource-Activity Performance analysis focuses on evaluating the efficiency of resources in executing various activities within a business process. It involves examining the time taken by different resources to perform specific activities, thereby identifying variations in performance and efficiency across the activities.

### Libraries Used
- `pycelonis.pql`: Utilized for constructing and executing PQL (Process Query Language) queries within Pycelonis.
- `pandas`: Essential for data manipulation, particularly for grouping and aggregating data to derive insights.

### Input
- `data_model`: The data model object from Pycelonis.
- `table_name`: The name of the table in the data model.

### Process Flow
- **Create PQL Queries**: Construct PQL queries to fetch relevant data such as Case ID, Source Activity, Resource, and Execution Time for each activity.
- **Export Data Frame**: Use the PQL query to extract a DataFrame containing the necessary performance data.
- **Calculate and Identify Efficiency**:
  - Group the data by Activity and Resource to calculate the average execution time for each activity-resource pair.
  - Identify the most and least efficient resources for each activity based on execution times.

### Output
- A pandas DataFrame that presents the most and least efficient resources along with their respective average execution times for activities. This information helps in understanding which resources are performing well and which are causing delays.

### How to Run

`RA_df = export_resource_activity_data(data_model, 'your_table_name')
performance_df = calculate_and_identify_efficiency(RA_df)`

## 5. Anomalies in Collaboration Pattern

### Description
The Anomalies in Collaboration Pattern analysis is designed to identify unusual patterns in how different resources collaborate within a business process. It focuses on detecting infrequent handovers or imbalances in workload distribution between resources.

### Libraries Used
- `pycelonis.pql`: For constructing and executing PQL (Process Query Language) queries within Pycelonis.
- `pandas`: Essential for data manipulation, especially for grouping, aggregating, and calculating percentages.

### Input
- `data_model`: The data model object from Pycelonis.
- `table_name`: The name of the table in the data model.
- `threshold`: A numerical value defining the threshold for identifying anomalies in collaboration.

### Process Flow
- **Export Resource-Resource Data**:
  - Construct PQL queries to fetch data about interactions between resources, including case IDs, source and target resources.
  - Export the data frame from the Pycelonis data model.
- **Find Handover Anomalies**:
  - Group the data by source and target resources, count unique cases, and list these cases.
  - Calculate the total cases for each source resource and the percentage of cases for each resource pair.
  - Identify anomalies where the percentage of handovers is below the defined threshold.

### Output
- A pandas DataFrame highlighting resource-resource pairs that have anomalously low collaboration percentages, indicating infrequent handovers or potential collaboration issues.

### How to Run

`Colab_df = export_resource_resource_data(data_model, 'your_table_name')
Deviations = find_handover_anomalies(Colab_df, threshold)`

## Use Case
A user seeks to identify and mitigate bottlenecks to enhance the efficiency of resource utilization in their process. They aim to explore various potential resource-based anomalies that could occur within the workflow. From uncovering collaboration issues to evaluating the performance of individual resources, it's crucial to determine if any resource-resource or resource-activity combinations are contributing to bottlenecks. Additionally, the user wants to verify if delays in activity completion are due to batching issues, or if activities are repeatedly executed due to miscommunication. To ensure that critical tasks comply with regulations, requiring approval from multiple, distinct resources, the user opts to employ the Resource-based Deviations feature. This comprehensive approach allows for a holistic assessment of resource efficiency and collaboration within their business process.

## Limitations
This feature relies heavily on resource data to identify various anomalies within a process. However, it is important to note that it functions effectively only with data sets that contain comprehensive resource information. Moreover, the results produced by this feature should be interpreted with caution, as there is a risk that what might be identified as anomalies could actually be mere exceptions. These results, therefore, should be considered as potential indicators rather than definitive proof of inefficiencies or bottlenecks within the process.

# 3. Anomaly Detection Using Isolation Forests

## Description
This feature implements anomaly detection in business process data using the Isolation Forest algorithm. The process includes data extraction, preprocessing through one-hot encoding and Principal Component Analysis (PCA), followed by anomaly detection with Isolation Forest.

## Libraries Used
- `pandas`: For data manipulation and DataFrame operations.
- `numpy`: For numerical and array operations.
- `sklearn.preprocessing`: For OneHotEncoder and StandardScaler.
- `sklearn.decomposition`: For Principal Component Analysis (PCA).
- `sklearn.ensemble`: For the Isolation Forest algorithm.
- `datetime`: For handling date and time data.
- `Data_extraction`: Custom module for extracting data from Pycelonis.
- `One_Hot_Encoding` and `Dimensionality_reduction`: Custom modules for preprocessing.

## Input
- `data_model`: Object representing the data model from Pycelonis.
- `table_name`: Name of the table in the data model to analyze.

## Process Flow
### Data Extraction:
- Extract the required data from the specified `data_model` and `table_name`.

### One-Hot Encoding (OHE):
- Separate categorical columns and other types of columns.
- Convert timestamp columns to seconds.
- Perform one-hot encoding on categorical columns.
- Combine encoded categorical data with other columns.

### Principal Component Analysis (PCA):
- Standardize the data.
- Apply PCA to reduce dimensionality.

### Isolation Forest:
- Fit the Isolation Forest model to the processed data.
- Identify and score anomalies.

## Output
- `Anomalies_IF`: DataFrame containing the anomalies identified in the event log.
- `anomalies_ranked_IF`: DataFrame with anomalies ranked based on their scores.

## How to Run

`Anomalies_IF, anomalies_ranked_IF = Isolation_Forest(data_model, table_name)`

## Use Case

If a user aims to leverage machine learning techniques for a comprehensive analysis of their event log, focusing on anomaly detection without being confined to specific perspectives such as data, control, temporal, or resource-based aspects, they can utilize this feature. This approach is particularly beneficial when the objective is to apply an algorithm, namely Isolation Forests, to learn from the various features of the event log. 

## Limitations
- The accuracy of anomaly detection is highly dependent on the quality of the event log and the chosen parameters for the Isolation Forest.
- One-hot encoding and PCA can lead to loss of information, especially in the case of high-dimensional data.

# 4. Declarative constraints

## Description
The `event_log_constraint_extraction` function aims to analyze an event log, specifically focusing on certain activities, to identify constraints based on preset patterns or regular expressions stored in a `CONSTRAINT_LIBRARY`.

## Input
- `data_model`: An object representing the data model in Pycelonis.
- `table_name`: The name of the data table in the data model.
- `activities_to_constraint`: The list of activities that we want to put the constraints on.
- `constraints `: A list containing names of the constraints.
- `percentage_of_instances `: The value indicating the minimum percentage of instances that a constraint must hold for in order for it to be deemed valid.

## Process Flow
### Extracting the Data Table:
- The function `Data_Extraction` uses Pycelonis PQL (Process Query Language) queries to extract data tables from the given data model.e
- It returns a Dataframe.

### Creating Traces:
- The function `create_traces`  takes the event log, the case id column name and activity column name to produce a trace list and their frequencies.
- This data is also converted into a DataFrame.

### Generating Constraints:
- The function `constraints_generation` is called using activities to constraint and the constraints to attain a constraint list that has constraints and the regex template.
- this function returns a dictionary.

### Building Regular Expressions for Constraints:
- Tries to retrieve patterns or regular expressions for constraints from `CONSTRAINT_LIBRARY`.
- Generates regular expressions for the given constraints and stores them in `regex4constraints`.

### Processing Event Log Traces:
- The function `mapping` encodes activity traces and iterates through the traces from the event log.
- Counts occurrences of patterns that match the generated regular expressions in the encoded traces.

### Reverse mapping:
- the function `reverse_mapping` creates a reverse mapping to decode the matched patterns back to their original representation.

## Output
The function outputs a filtered list of established constraints and their decoded parameters based on the reverse mapping.

## How to Run
To execute the function, call ` event_log_constraint_extraction (data_model, data_table, activities_to_constraint, constraints, percentage_of_instances)`, ensuring that the `data_model`, `data_table`, `activities_to_constraint`, `constraints` and `percentage_of_instances` are correctly set.

## Example Usage
`Constraints = (data_model, data_table, activities_to_constraint, constraints, percentage_of_instances)`

## Use Case
If the user aims to streamline and optimize their business processes by identifying constraints and irregularities within their operational workflows, they can utilize this Python function tailored for the analysis of event logs and constraint analysis. By analyzing event log data, applying pre-made constraint templates, and extracting set constraints, the core function manages the constraint recognition process. In order to facilitate the extraction and translation of identified constraints and their parameters, this function asks the user for input for specific columns pertaining to case IDs and activities.

## Limitations
This feature allows for the extraction of constraints from data and offers enhanced event log analysis capabilities. There are, however, some drawbacks to take into account: making assumptions about the existence of columns in data frames could result in mistakes, and processing big logs could tax system resources because of memory usage. Because it depends on outside libraries, changes in dependencies will affect it. Automation may be hampered by inadequate error handling and a reliance on human input. Despite this, the module can successfully extract constraints from event logs to support compliance verification and process optimization with careful validation and better error handling.

# 5. temporal_divation
- **Description**: This set of functions is designed for anomaly detection in the context of task durations and time distances, allowing for customization of thresholds based on box plot.

#### calculate_duration_distance

##### execute_PQL_query
- **Description**:This function is designed to execute a PQL (Process Query Language) query using a given data model. PQL is often used in the context of process mining and analysis. The function takes various parameters to construct and execute the query, and it returns the result as a DataFrame.
- **Input**:data_model: The data model used for querying.
columns: A list of PQLColumn instances representing the columns to retrieve.
filters: A list of PQLFilter instances representing filters to apply.
order_by_columns: A list of OrderByColumnOrderByColumn instances for specifying the order of the result.
distinct: Boolean indicating whether to return distinct values.
limit: Limit parameter for controlling the number of rows in the result.
offset: Offset parameter for pagination.
- **Output**:A DataFrame with the result of the PQL query.

##### calculate_temporal_profile_task_duration
- **Description**: This function calculates the temporal profile for task duration using PQL queries.
- **Input**: data_model: The data model used for querying.
table_name: The name of the table containing the data.

- **Details**: 
case_column: The column representing case IDs.
activity_column: The column representing activity names.
time_column: The column representing timestamps.
lifecycle_column: The column representing the lifecycle phase of an activity.
1. Filters Definition: Filters are defined based on activity and lifecycle phases.
2. Columns Definition: Columns for the PQL queries are defined, including case_id, activity, and task_duration.
3. PQL Queries Execution: Two PQL queries are executed to retrieve information about task duration.
4. Result Handling: The results of the queries are stored in result1 and result2.
5. Check and Return: If either result is empty, the function returns None, None. Otherwise, it returns the results as a tuple. 

##### calculate_temporal_profile_temporal_distance
- **Description**: This function calculates the temporal profile for time distance using PQL queries.
- **Input**: Same parameters as in calculate_temporal_profile_task_duration.
- **Details**: 
1. Filters Definition: Filters are defined to exclude records where the lifecycle phase is 'start'.
2. Columns Definition: Columns for the PQL queries are defined, including case_id, start/end activity, and temporal distance.
3. PQL Queries Execution: Two PQL queries are executed to retrieve information about temporal distance.
4. Result Handling: The results of the queries are stored in result1 and result2.
5. Check and Return: If either result is empty, the function returns None, None. Otherwise, it returns the results as a tuple.

#### deviation_based_boxplot
- **Description**:Computes a temporal deviation cost function based on the boxplot.The Box plot method is a common technique for detecting outliers based on the distribution of data. It involves calculating the interquartile range (IQR) and defining a range for normal values. Values outside this range are considered outliers.
- **Input**:task_duration: DataFrame with columns 'case_id', 'activity', and 'task_duration(min)'.
time_distance: DataFrame with columns 'case_id', 'start_activity', 'end_activity', and 'temporal_distance(min)'.
temp_profile_dur: DataFrame with statistical information about task durations (e.g., quartiles, min, max).
temp_profile_dis: DataFrame with statistical information about temporal distances (e.g., quartiles, min, max).
k: Threshold for the Box plot method.
- **Output**:Lists of normal and anomaly values for both task duration and time distance.
- **Details**: 
1. Initialize empty lists (normal_dur, anomaly_dur, normal_dis, anomaly_dis) to store the results.

2. Task Duration Outliers Detection:

For each row in the task_duration DataFrame:
Extract the 'activity' value from the row.
Filter the temp_profile_dur DataFrame to get statistics for the current 'activity'.
Calculate the lower and upper bounds using the Box plot method (Q1 - k * IQR, Q3 + k * IQR).
Check if the 'task_duration(min)' value falls outside the bounds. Append the line to the appropriate list.
3. Time Distance Outliers Detection:

For each row in the time_distance DataFrame:
Extract 'start_activity' and 'end_activity' values from the row.
Filter the temp_profile_dis DataFrame to get statistics for the current pair of 'start_activity' and 'end_activity'.
Calculate the lower and upper bounds using the Box plot method (Q1 - k * IQR, Q3 + k * IQR).
Check if the 'temporal_distance(min)' value falls outside the bounds. Append the line to the appropriate list.
4. Return the lists of normal and anomaly values for both task duration and time distance.

## Testing

The implemented features have been thoroughly unit tested to ensure reliability and accuracy of the results.
Unit test:
A unit test is a small piece of code written by a developer to verify the correctness of a very small, well-defined function of the code under test. Typically, a unit test is used to determine the behavior of a particular function under a particular condition (or scenario).

#### Testing Process

- Unit testing was conducted for the provided functions using mock input data and expected output based on logic.
- The `unittest` framework was employed to rigorously evaluate the functions for correctness.
### 1. Resource_based_deviations testing
##### Testing Criteria for All subfeature functions(except Batching Identification Testing)

1. **Test Output Shape:** This test ensured that the shape (number of rows and columns) of the output DataFrame matches the expected shape, validating the size of the result.

2. **Test Column Names:** Verification was done to ensure that the column names in the output match the expected names, confirming the correctness of the data structure.

3. **Test Values:** The values within the output DataFrame were compared against the expected values. This comprehensive check verified the accuracy of the function's computations.

4. **Test Output Data:** This final test ensured that the entire output DataFrame is an exact match to the expected result, confirming the correctness of the function's output.

##### Testing Results

- The unit tests were successful, yielding positive results for all functions.

###### Batching Identification Testing

- Different tests were conducted to ensure the structure of the output, which was expected to be a dictionary with specific keys.
- Each DataFrame within the output was meticulously tested for shape, column names, data types, and values to guarantee the correctness of the batch processing identification.

### 2. GPT FEATURE TESTING
Testing Criteria for `TestAskGPT` Function:

- **Test Output Shape:** Ensures that the `ask_gpt` function returns the expected response.
- **Test Output Data:** Validates that the `ask_gpt` function interacts correctly with external APIs and returns the expected GPT response.

Testing Criteria for `TestFindAnomalyWithGPT` Function:

- **Test Output Shape:** Verifies that the `find_anomaly_with_gpt` function returns the expected responses for `anomaly_dfg` and `anomaly_variants`.
- **Test Output Data:** Ensures that the `find_anomaly_with_gpt` function correctly interacts with GPT, creates variants and dataframes, and returns expected responses.

##### Testing Results:

The unit tests for both `TestAskGPT` and `TestFindAnomalyWithGPT` were successful, yielding positive results.
These tests validate the proper behavior and accuracy of the functions when interacting with GPT and processing data for anomaly detection.

### 3. Anomaly Detection using Isolation Forests TESTING
##### Testing Criteria for `TestOneHotEncoding` Function:

- **Test Correctness of One-Hot Encoding:** This test checks if the categorical columns are correctly one-hot encoded, ensuring the presence of 'category_A', 'category_B', and 'category_C' columns.
- **Test Timestamp Conversion:** Ensures that the 'timestamp' column is correctly converted to seconds.
- **Test Numeric Column Unchanged:** Checks if the 'numeric' column remains unchanged.
- **Test DataFrame Structure:** Verifies the structure of the output DataFrame, including the correct number of columns and their names.
- **Test Output DataFrame Values:** Validates if the values in the DataFrame match the expected values.

##### Testing Criteria for `TestPrincipalComponentAnalysis` Function:

- **Test PCA Output:** Processes the mock data and checks if the output DataFrame contains the new columns 'PC1' and 'PC2', while retaining the original columns.
- **Test DataFrame Shape:** Ensures that the output DataFrame has the expected number of columns, including the original columns and the two PCA components.

##### Testing Results:

The unit tests for both `TestOneHotEncoding` and `TestPrincipalComponentAnalysis` were successful, yielding positive results.
These tests validate the correctness of the one-hot encoding and principal component analysis functions and their adherence to expected behavior.


## Future Updates

Further improvements covering any limitations would be updated based on the feedback and integrated testing would be performed. Temporal profile would be improved and tested.  
 



