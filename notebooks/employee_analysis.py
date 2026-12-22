#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## Week 1 Assessment
# 
# This notebook analyses employee salaries and departments using Pandas and NumPy.

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

employees = pd.read_csv("data/employees.csv")

print(employees.head())


# In[3]:


get_ipython().run_line_magic('timeit', 'employees["salary"].mean()')


# In[ ]:




