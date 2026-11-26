#!/usr/bin/env python
# coding: utf-8

# In[6]:


#importing necessary packages and functiond from respective files to test

import unittest
from unittest.mock import MagicMock, patch
import pandas as pd
import numpy as np
from ipynb.fs.full.Dimensionality_reduction import Principal_Component_Analysis
from ipynb.fs.full.One_Hot_Encoding import ohe


# In[7]:


####OHE TESTING
# Mock data
mock_ohe_data = pd.DataFrame({
    'numeric': [1, 2, 3, 4, 5],
    'category': ['A', 'B', 'A', 'B', 'C'],
    'timestamp': pd.to_datetime(['2021-01-01', '2021-01-02', '2021-01-03', '2021-01-04', '2021-01-05'], utc=True)
})

# Expected output
expected_ohe_output = pd.DataFrame({
    'category_A': [1.0, 0.0, 1.0, 0.0, 0.0],
    'category_B': [0.0, 1.0, 0.0, 1.0, 0.0],
    'category_C': [0.0, 0.0, 0.0, 0.0, 1.0],
    'numeric': [1, 2, 3, 4, 5],
    'timestamp': [1609459200, 1609545600, 1609632000, 1609718400, 1609804800]
})
class TestOneHotEncoding(unittest.TestCase):

    def setUp(self):
        # Process the mock data once for all tests
        self.result_df = ohe(mock_ohe_data)

    def test_correctness_of_one_hot_encoding(self):
        # Check if categorical columns are correctly one-hot encoded
        for col in ['category_A', 'category_B', 'category_C']:
            self.assertIn(col, self.result_df.columns)

    def test_timestamp_conversion(self):
        # Check if timestamp column is converted to seconds
        self.assertTrue(np.issubdtype(self.result_df['timestamp'].dtype, np.number))
        self.assertNotEqual(self.result_df['timestamp'].iloc[0], mock_ohe_data['timestamp'].iloc[0])

    def test_numeric_column_unchanged(self):
        # Check if numeric column is unchanged
        self.assertIn('numeric', self.result_df.columns)
        self.assertTrue(np.array_equal(self.result_df['numeric'], mock_ohe_data['numeric']))

    def test_dataframe_structure(self):
        # Check the structure of the output DataFrame
        expected_columns = len(expected_ohe_output.columns)
        self.assertEqual(self.result_df.shape[1], expected_columns)
        self.assertEqual(list(self.result_df.columns), list(expected_ohe_output.columns))

    def test_output_dataframe_values(self):
        # Check if the values in the DataFrame match the expected values
        pd.testing.assert_frame_equal(self.result_df, expected_ohe_output, check_dtype=False)

# This will run the tests when the notebook cell is executed
if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[8]:


###TESTING PCA
#MOCK PCA DATA
mock_pca_data = pd.DataFrame({
    'category_A': [1.0, 0.0, 1.0, 0.0, 0.0],
    'category_B': [0.0, 1.0, 0.0, 1.0, 0.0],
    'category_C': [0.0, 0.0, 0.0, 0.0, 1.0],
    'numeric': [1, 2, 3, 4, 5],
    'timestamp': [1609459200, 1609545600, 1609632000, 1609718400, 1609804800]
})
class TestPrincipalComponentAnalysis(unittest.TestCase):

    def test_pca_output(self):
        # Process the mock data
        result_df = Principal_Component_Analysis(mock_pca_data)

        # Check if the output DataFrame has the new columns 'PC1' and 'PC2'
        self.assertIn('PC1', result_df.columns)
        self.assertIn('PC2', result_df.columns)

        # Check if the original columns are still present
        for col in mock_pca_data.columns:
            self.assertIn(col, result_df.columns)

        # Check the shape of the output DataFrame
        expected_columns = len(mock_pca_data.columns) + 2  # Original columns + 2 PCA components
        self.assertEqual(result_df.shape[1], expected_columns)

# This will run the tests when the notebook cell is executed
if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[ ]:




