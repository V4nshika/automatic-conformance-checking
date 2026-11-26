#!/usr/bin/env python
# coding: utf-8

# In[8]:


import unittest
from unittest.mock import MagicMock, patch
import pandas as pd
import numpy as np
import re

from ipynb.fs.full.Contraint_Templates import Initial, Final, Atmost_Once, Atleast_Once, Never, Comes_Before,Always_Comes_Before, Right_Before, Dependency, Sequntial_Dependency, Strict_Dependency, Strict_Sequential_Dependency, Succession, Alternative_Succession, Immediate_Succession, Choice, Not_Succession, No_Concurrency


# In[14]:


import unittest
import re

class TestConstraintTemplates(unittest.TestCase):

    def test_initial(self):
        self.assertIsNotNone(re.match(Initial('A'), 'Abcd'))
        self.assertIsNone(re.match(Initial('A'), 'Bacd'))

    def test_final(self):
        self.assertIsNotNone(re.search(Final('A'), 'cdA'))
        self.assertIsNone(re.match(Final('A'), 'Acdb'))
        
    def test_atmost_once(self):
        self.assertIsNone(re.match(Atmost_Once('A'), 'AacdA'))
        self.assertIsNotNone(re.match(Atmost_Once('A'), 'Bacd'))
        self.assertIsNotNone(re.match(Atmost_Once('A'), 'Bcd'))
        
    def test_atmost_once(self):
        self.assertIsNotNone(re.search(Atmost_Once('A'), 'Bcd'))
        self.assertIsNone(re.search(Atmost_Once('A'), 'AacdA'))

    def test_atleast_once(self):
        self.assertIsNotNone(re.search(Atleast_Once('A'), 'Acd'))
        self.assertIsNone(re.search(Atleast_Once('A'), 'Bcd'))

    def test_never(self):
        self.assertIsNotNone(re.search(Never('A'), 'Bcd'))
        self.assertIsNone(re.search(Never('A'), 'Acd'))

    def test_comes_before(self):
        self.assertIsNotNone(re.search(Comes_Before('A', 'B'), 'ABcd'))  
        self.assertIsNone(re.search(Comes_Before('A', 'B'), 'BcdA'))   

    def test_always_comes_before(self):
        self.assertIsNotNone(re.search(Always_Comes_Before('A', 'B'), 'AcdB'))
        self.assertIsNone(re.search(Always_Comes_Before('A', 'B'), 'BcdA'))

    def test_right_before(self):
        self.assertIsNotNone(re.search(Right_Before('A', 'B'), 'ABcd'))
        self.assertIsNone(re.search(Right_Before('A', 'B'), 'AcdB'))

    def test_dependency(self):
        self.assertIsNotNone(re.search(Dependency('A', 'B'), 'AcdB'))
        self.assertIsNone(re.search(Dependency('A', 'B'), 'Acd'))

    def test_sequential_dependency(self):
        self.assertIsNotNone(re.match(Sequntial_Dependency('A', 'B'), 'ABcd'))  
        self.assertIsNotNone(re.search(Sequntial_Dependency('A', 'B'), 'AcBd'))  

    def test_strict_dependency(self):
        self.assertIsNone(re.match(Strict_Dependency('A', 'B'), 'AcA'))
        self.assertIsNotNone(re.match(Strict_Dependency('A', 'B'), 'ABcd'))

    def test_strict_sequential_dependency(self):
        self.assertIsNone(re.search(Strict_Sequential_Dependency('A', 'B'), 'ACBcd'))
        self.assertIsNotNone(re.search(Strict_Sequential_Dependency('A', 'B'), 'AABd'))

    def test_succession(self):
        self.assertIsNotNone(re.search(Succession('A', 'B'), 'AcdB'))
        self.assertIsNone(re.search(Succession('A', 'B'), 'Acd'))

    def test_alternative_succession(self):
        self.assertIsNotNone(re.search(Alternative_Succession('A', 'B'), 'ABAB'))
        self.assertIsNone(re.search(Alternative_Succession('A', 'B'), 'AAB'))

    def test_immediate_succession(self):
        self.assertIsNotNone(re.search(Immediate_Succession('A', 'B'), 'ABcd'))
        self.assertIsNone(re.search(Immediate_Succession('A', 'B'), 'AcdB'))

    def test_choice(self):
        self.assertIsNotNone(re.search(Choice('A', 'B'), 'Acd'))
        self.assertIsNone(re.search(Choice('A', 'B'), 'ABcd'))

    def test_not_succession(self):
        self.assertIsNotNone(re.search(Not_Succession('A', 'B'), 'Acd'))
        self.assertIsNone(re.search(Not_Succession('A', 'B'), 'AcdB'))

    def test_no_concurrency(self):
        self.assertIsNotNone(re.search(No_Concurrency('A', 'B'), 'AcBd'))  

# Run the tests
if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)


# In[ ]:




