# bacterial-antibiotic-resistance-kk
# use a random forest to predict whether bacteria are resistant

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report , confussion_matrix


# 1. load the data
file_name  = "bacterial_resistance_data.csv"


try:
  data = pd.read_csv(file_name)
