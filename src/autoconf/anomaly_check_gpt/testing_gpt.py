#!/usr/bin/env python
# coding: utf-8

# In[9]:


#importing necessary packages and functiond from respective files to test
import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
from ipynb.fs.full.gpt import create_dfg, create_variants, ask_gpt, find_anomaly_with_gpt


# Mock DFG and variants data
mock_dfg = pd.DataFrame({
    'source_activity': ['A', 'B', 'C'],
    'target_activity': ['B', 'C', 'A'],
    'path_count': [10, 15, 5]
})

mock_variants = pd.DataFrame({
    'variant': ['A-B-C', 'C-A-B', 'B-C-A'],
    'variant_count': [10, 5, 15]
})


# In[6]:


# Mock response for ask_gpt function
mock_gpt_response = {
    'choices': [{
        'message': {
            'content': 'Mocked GPT Response'
        }
    }]
}


# In[7]:


###Testing ask_gpt function
class TestAskGPT(unittest.TestCase):

    @patch('requests.post')
    def test_ask_gpt(self, mock_post):
        # Setup mock response for requests.post
        mock_post.return_value.json.return_value = mock_gpt_response
        mock_post.return_value.status_code = 200

        # Call the function
        response = ask_gpt("mock_url", {"headers": "mock"}, {"data": "mock"})

        self.assertEqual(response, 'Mocked GPT Response')
        mock_post.assert_called_once()

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False, verbosity=2)


# In[8]:


###Testing for find_anamoly_wuth_gpt function
class TestFindAnomalyWithGPT(unittest.TestCase):

    @patch('ipynb.fs.full.gpt.ask_gpt', return_value='Mocked GPT Response')
    @patch('ipynb.fs.full.gpt.create_variants', return_value=pd.DataFrame({'variant': ['A'], 'variant_count': [1]}))
    @patch('ipynb.fs.full.gpt.create_dfg', return_value=pd.DataFrame({'source_activity': ['A'], 'target_activity': ['B'], 'path_count': [1]}))
    def test_find_anomaly_with_gpt(self, mock_create_dfg, mock_create_variants, mock_ask_gpt):
        anomaly_dfg, anomaly_variants = find_anomaly_with_gpt(mock_data_model, mock_data_table, mock_openai_api_key)

        self.assertEqual(anomaly_dfg, 'Mocked GPT Response')
        self.assertEqual(anomaly_variants, 'Mocked GPT Response')
        self.assertEqual(mock_ask_gpt.call_count, 4)
        mock_create_dfg.assert_called_once()
        mock_create_variants.assert_called_once()

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False, verbosity=2)


# In[ ]:




