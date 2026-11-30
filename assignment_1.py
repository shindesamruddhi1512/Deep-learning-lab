##1.	Install and configure TensorFlow/Keras in Google Colab. Perform data preprocessing, normalization, train-test splitting, and data visualization on a sample dataset (Wine).


# #1
# !pip install tensorflow -q

# import tensorflow as tf
# from tensorflow import keras
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# from sklearn.datasets import load_wine
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler

# print("TensorFlow Version:", tf.__version__)
# print("Keras Version:", keras.__version__)


# #2
# wine = load_wine()

# df = pd.DataFrame(wine.data, columns=wine.feature_names)
# df['target'] = wine.target

# display(df.head())
# print("Dataset Shape:", df.shape)


# #3
# # Check missing values
# print(df.isnull().sum())

# # Separate features and target
# X = df.drop('target', axis=1)
# y = df['target']

# # Train-test splitting
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42, stratify=y
# )

# print("Training Shape:", X_train.shape)
# print("Testing Shape:", X_test.shape)



# #4
# scaler = StandardScaler()

# X_train = scaler.fit_transform(X_train)
# X_test = scaler.transform(X_test)

# print("Normalization Completed!")


# #5
# sns.countplot(x=df['target'])
# plt.title("Wine Class Distribution")
# plt.xlabel("Wine Class")
# plt.ylabel("Count")
# plt.show()


# #6
# df[['alcohol', 'malic_acid', 'ash', 'color_intensity']].hist(
#     figsize=(10, 6), bins=15
# )

# plt.suptitle("Feature Distribution")
# plt.tight_layout()
# plt.show()


# #7
# plt.figure(figsize=(10, 7))

# sns.heatmap(df.corr(), cmap='coolwarm', annot=False)

# plt.title("Correlation Heatmap")
# plt.show()



# #8
# plt.figure(figsize=(12, 5))

# plt.subplot(1, 2, 1)
# sns.boxplot(data=pd.DataFrame(
#     load_wine().data, columns=wine.feature_names
# ))
# plt.title("Before Normalization")
# plt.xticks(rotation=90)

# plt.subplot(1, 2, 2)
# sns.boxplot(data=X_train)
# plt.title("After Normalization")
# plt.xticks(rotation=90)

# plt.tight_layout()
# plt.show()


