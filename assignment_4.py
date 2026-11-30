# #4.	Develop an LSTM-based model for time-series forecasting using a stock price, weather, or sales dataset.



# #1
# !pip install yfinance tensorflow -q

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import tensorflow as tf
# import yfinance as yf

# from sklearn.preprocessing import MinMaxScaler
# from sklearn.metrics import mean_squared_error


# #2
# data = yf.download('AAPL', start='2020-01-01', end='2025-01-01')

# prices = data[['Close']].dropna()

# print(prices.head())



# #3
# scaler = MinMaxScaler(feature_range=(0, 1))

# scaled_data = scaler.fit_transform(prices)

# train_size = int(len(scaled_data) * 0.8)

# train_data = scaled_data[:train_size]
# test_data = scaled_data[train_size:]

# def create_sequences(data, steps=60):
#     X, y = [], []
#     for i in range(steps, len(data)):
#         X.append(data[i-steps:i, 0])
#         y.append(data[i, 0])
#     return np.array(X), np.array(y)

# X_train, y_train = create_sequences(train_data)
# X_test, y_test = create_sequences(test_data)

# X_train = X_train.reshape(-1, 60, 1)
# X_test = X_test.reshape(-1, 60, 1)



# #4
# model = tf.keras.Sequential([
#     tf.keras.layers.Input(shape=(60, 1)),
#     tf.keras.layers.LSTM(50, return_sequences=True),
#     tf.keras.layers.LSTM(50),
#     tf.keras.layers.Dense(1)
# ])

# model.compile(
#     optimizer='adam',
#     loss='mean_squared_error'
# )

# model.summary()



# #5
# history = model.fit(
#     X_train, y_train,
#     epochs=10,
#     batch_size=32,
#     validation_split=0.1
# )



# #6
# predictions = model.predict(X_test)

# predictions = scaler.inverse_transform(predictions)
# actual = scaler.inverse_transform(y_test.reshape(-1, 1))

# mse = mean_squared_error(actual, predictions)

# print("Mean Squared Error:", mse)



# #7
# plt.figure(figsize=(10, 5))

# plt.plot(actual, label='Actual Prices')
# plt.plot(predictions, label='Predicted Prices')

# plt.title("Stock Price Prediction using LSTM")
# plt.xlabel("Days")
# plt.ylabel("Stock Price")
# plt.legend()
# plt.show()




# #8
# plt.plot(history.history['loss'], label='Training Loss')
# plt.plot(history.history['val_loss'], label='Validation Loss')

# plt.title("Model Loss")
# plt.xlabel("Epochs")
# plt.ylabel("Loss")
# plt.legend()
# plt.show()