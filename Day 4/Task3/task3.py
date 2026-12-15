#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("hello")


# # Markdown Learning
# 

# In[2]:


numbers = list(range(1000))
get_ipython().run_line_magic('timeit', 'sum(numbers)')


# 

# In[5]:


get_ipython().run_cell_magic('timeit', '', 'numbers = list(range(1000))\ntotal = 0\nfor n in numbers:\n    total += n\n')


# # Use a notebook (.ipynb) for data exploration, quick experiments, and inline charts.
# # Use a .py file for reusable code, automation, and production scripts. 
# # Notebooks are best while you are testing ideas and checking outputs step-by-step.
# # Switch to a .py file once your code is clean, finalized, and ready to run reliably. -->
