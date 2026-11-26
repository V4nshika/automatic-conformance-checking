#!/usr/bin/env python
# coding: utf-8

# In[7]:


#importing necessary packages and functiond from respective files to test
import unittest
from unittest.mock import MagicMock, patch
import pandas as pd
from Four_eyes_principle_function import perform_four_eyes_principle_analysis  
from Resource_activity_performance_function import calculate_and_identify_efficiency
from Different_Resource_Rework_functions import process_rework_data  
from Batching_Identification import process_batch_data  
from Anomalies_in_Collaboration_Pattern_function import export_resource_resource_data , find_handover_anomalies


# In[3]:


####Four eyes principle testing 
# Sample mock data for input 
mock_fep_df = pd.DataFrame({
    'Case_id': ['case-1', 'case-1', 'case-2', 'case-2', 'case-3'],
    'Activity_1': ['Activity A', 'Activity B', 'Activity C', 'Activity D', 'Activity E'],
    'Activity_2': ['Activity B', 'Activity C', 'Activity D', 'Activity E', 'Activity A'],
    'Resource': ['Resource1', 'Resource2', 'Resource3', 'Resource4', 'Resource5'],
    'Number of times violating in a case': [1, 2, 1, 3, 1]
})

# expected result
expected_fep_df = pd.DataFrame({
    'Activity_1': ['Activity A', 'Activity B', 'Activity C', 'Activity D', 'Activity E'],
    'Activity_2': ['Activity B', 'Activity C', 'Activity D', 'Activity E', 'Activity A'],
    'Violating_Cases_count': [1, 1, 1, 1, 1],
    'Resources_involved': [['Resource1'], ['Resource2'], ['Resource3'], ['Resource4'], ['Resource5']]
})

class TestFourEyesPrincipleAnalysis(unittest.TestCase):

    def setUp(self):
        
        self.mock_data_model = MagicMock()
        self.mock_data_model.export_data_frame.return_value = mock_fep_df
        self.actual_result_df = perform_four_eyes_principle_analysis(self.mock_data_model, 'mock_table')

    def test_output_shape(self):
        self.assertEqual(self.actual_result_df.shape, expected_fep_df.shape)

    def test_column_names(self):
        expected_columns = ['Activity_1', 'Activity_2', 'Violating_Cases_count', 'Resources_involved']
        self.assertListEqual(list(self.actual_result_df.columns), expected_columns)

    def test_values(self):
        # Test for exact matches in values for each column
        for col in expected_fep_df.columns:
            if expected_fep_df[col].dtype == 'object' and expected_fep_df[col].apply(lambda x: isinstance(x, list)).any():
                
                for i in range(len(expected_fep_df)):
                    self.assertListEqual(self.actual_result_df[col].iloc[i], expected_fep_df[col].iloc[i])
            else:
                
                pd.testing.assert_series_equal(self.actual_result_df[col], expected_fep_df[col])

    def test_output_data(self):
        pd.testing.assert_frame_equal(self.actual_result_df, expected_fep_df)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[4]:


####Resource-Activity Performance testing
# Mock data
mock_RA_df = pd.DataFrame({
    'Case_id': ['case-101', 'case-101', 'case-102', 'case-102', 'case-103', 'case-104', 'case-104', 'case-105', 'case-105', 'case-106'],
    'Source_Activity': ['Activity A', 'Activity B', 'Activity A', 'Activity B', 'Activity C', 'Activity D', 'Activity E', 'Activity F', 'Activity G', 'Activity H'],
    'Resource': ['Resource1', 'Resource2', 'Resource2', 'Resource3', 'Resource3', 'Resource4', 'Resource5', 'Resource6', 'Resource7', 'Resource8'],
    'Execution_time_for_activity (hours)': [12.5, 24.7, 8.3, 15.2, 6.1, 3.4, 2.8, 7.0, 5.6, 9.1]
})

# Expected output
expected_RA_df = pd.DataFrame({
    'Activity_Name': ['Activity A', 'Activity B', 'Activity C', 'Activity D', 'Activity E', 'Activity F', 'Activity G', 'Activity H'],
    'Most_Efficient_Resource': ['Resource2', 'Resource3', 'Resource3', 'Resource4', 'Resource5', 'Resource6', 'Resource7', 'Resource8'],
    'Most_Efficient_Time (hours)': [8.3, 15.2, 6.1, 3.4, 2.8, 7.0, 5.6, 9.1],
    'Least_Efficient_Resource': ['Resource1', 'Resource2', 'Resource3', 'Resource4', 'Resource5', 'Resource6', 'Resource7', 'Resource8'],
    'Least_Efficient_Time (hours)': [12.5, 24.7, 6.1, 3.4, 2.8, 7.0, 5.6, 9.1]
})
class TestCalculateAndIdentifyEfficiency(unittest.TestCase):

    def setUp(self):
        self.actual_result_df = calculate_and_identify_efficiency(mock_RA_df)

    def test_output_shape(self):
        self.assertEqual(self.actual_result_df.shape, expected_RA_df.shape)

    def test_column_names(self):
        self.assertListEqual(list(self.actual_result_df.columns), list(expected_RA_df.columns))

    def test_data_types(self):
        self.assertEqual(self.actual_result_df['Activity_Name'].dtype, expected_RA_df['Activity_Name'].dtype)
        self.assertEqual(self.actual_result_df['Most_Efficient_Resource'].dtype, expected_RA_df['Most_Efficient_Resource'].dtype)
        self.assertEqual(self.actual_result_df['Least_Efficient_Resource'].dtype, expected_RA_df['Least_Efficient_Resource'].dtype)

    def test_values(self):
        pd.testing.assert_frame_equal(self.actual_result_df, expected_RA_df, check_like=True)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[5]:


###Different_Resource_Rework testing
# Mock data
mock_rework_df = pd.DataFrame({
    'Case_id': ['case-1', 'case-1', 'case-2', 'case-2', 'case-3', 'case-3', 'case-4', 'case-4'],
    'Activity': ['Activity A', 'Activity A', 'Activity B', 'Activity B', 'Activity C', 'Activity C', 'Activity D', 'Activity D'],
    'Resource': ['Resource1', 'Resource2', 'Resource3', 'Resource4', 'Resource5', 'Resource6', 'Resource7', 'Resource8']
})

# Expected output
expected_rework_df = pd.DataFrame({
    'Case_id': ['case-1', 'case-2', 'case-3', 'case-4'],
    'Activity': ['Activity A', 'Activity B', 'Activity C', 'Activity D'],
    'Resource': [['Resource1', 'Resource2'], ['Resource3', 'Resource4'], ['Resource5', 'Resource6'], ['Resource7', 'Resource8']]
})
class TestProcessReworkData(unittest.TestCase):

    def setUp(self):
        self.actual_result_df = process_rework_data(mock_rework_df)

    def test_output_shape(self):
        self.assertEqual(self.actual_result_df.shape, expected_rework_df.shape)

    def test_column_names(self):
        self.assertListEqual(list(self.actual_result_df.columns), list(expected_rework_df.columns))

    def test_data_types(self):
        self.assertEqual(self.actual_result_df['Case_id'].dtype, expected_rework_df['Case_id'].dtype)
        self.assertEqual(self.actual_result_df['Activity'].dtype, expected_rework_df['Activity'].dtype)
        self.assertEqual(self.actual_result_df['Resource'].apply(lambda x: isinstance(x, list)).all(), True)

    def test_values(self):
        pd.testing.assert_frame_equal(self.actual_result_df, expected_rework_df)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[6]:


###Batching_Identification testing
class TestProcessBatchData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Mock data 
        cls.iob_df = pd.DataFrame({
            "Case_id": [1, 2, 3, 4, 5, 6, 7, 8],
            "Activity": ["A", "B", "A", "B", "A", "B", "A", "B"],
            "Resource": ["X", "Y", "X", "Y", "X", "Y", "X", "Y"],
            "Start_time": pd.to_datetime(["2023-01-01 10:00:00", "2023-01-01 09:05:00",
                                          "2023-01-01 10:00:00", "2023-01-01 09:20:00",
                                          "2023-01-01 10:10:00", "2023-01-01 11:05:00",
                                          "2023-01-01 11:00:00", "2023-01-01 11:05:00"]),
            "End_time": pd.to_datetime(["2023-01-01 10:10:00", "2023-01-01 09:20:00",
                                        "2023-01-01 10:10:00", "2023-01-01 10:20:00",
                                        "2023-01-01 11:10:00", "2023-01-01 11:20:00",
                                        "2023-01-01 11:10:00", "2023-01-01 11:20:00"])
        })

        # Expected output 
        cls.expected_output = {
            'Simultaneous': pd.DataFrame({
                'Activity': ['A', 'B'],
                'Resource': ['X', 'Y'],
                'Cases_Count': [1, 1]
            }),
            'Sequential': pd.DataFrame({
                'Activity': ['A', 'B'],
                'Resource': ['X', 'Y'],
                'Cases_Count': [2, 2]
            }),
            'Concurrent': pd.DataFrame({
                'Activity': ['A'],
                'Resource': ['X'],
                'Cases_Count': [1]
            })
        }

        # Running the function
        cls.actual_output = process_batch_data(cls.iob_df)

    def test_output_structure(self):
        self.assertIsInstance(self.actual_output, dict)
        self.assertSetEqual(set(self.actual_output.keys()), set(self.expected_output.keys()))

    def test_each_dataframe(self):
        for key in self.expected_output.keys():
            with self.subTest(batch_type=key):
                expected_df = self.expected_output[key]
                actual_df = self.actual_output[key]

                # Check DataFrame shape
                self.assertEqual(actual_df.shape, expected_df.shape)

                # Check column names
                self.assertListEqual(list(actual_df.columns), list(expected_df.columns))

                # Check data types
                for col in expected_df.columns:
                    self.assertEqual(actual_df[col].dtype, expected_df[col].dtype)

                # Check values
                pd.testing.assert_frame_equal(actual_df, expected_df)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


#Testing Anomalies in Collaboration Pattern
class TestExportResourceResourceData(unittest.TestCase):
    def setUp(self):
        self.data_model = MagicMock()
        self.data_model.export_data_frame.return_value = pd.DataFrame({
            'Case_id': [1, 2, 3],
            'Source_Resource': ['Resource_A', 'Resource_B', 'Resource_A'],
            'Target_Resource': ['Resource_B', 'Resource_C', 'Resource_B']
        })

    def test_output_type(self):
        result = export_resource_resource_data(self.data_model, 'your_table_name')
        self.assertIsInstance(result, pd.DataFrame)

    def test_column_names(self):
        result = export_resource_resource_data(self.data_model, 'your_table_name')
        expected_columns = ['Case_id', 'Source_Resource', 'Target_Resource']
        self.assertCountEqual(result.columns.tolist(), expected_columns)

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)

class TestFindHandoverAnomalies(unittest.TestCase):
    def setUp(self):
        self.sample_df = pd.DataFrame({
            'Case_id': [1, 2, 3],
            'Source_Resource': ['Resource_A', 'Resource_B', 'Resource_A'],
            'Target_Resource': ['Resource_B', 'Resource_C', 'Resource_B']
        })

    def test_output_type(self):
        result = find_handover_anomalies(self.sample_df, 1)
        self.assertIsInstance(result, pd.DataFrame)

    def test_column_names(self):
        result = find_handover_anomalies(self.sample_df, 1)
        expected_columns = ['Source_Resource', 'Target_Resource', 'Cases_Count', 'Case_List', 'Percentage']
        self.assertCountEqual(result.columns.tolist(), expected_columns)


if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)

