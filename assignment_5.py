# #5.	Implement and compare RNN, LSTM, and GRU models for sequence classification (IMDB), and analyze their performance using appropriate evaluation metrics.


# #1
# import tensorflow as tf
# import numpy as np
# import matplotlib.pyplot as plt

# from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# #2
# from tensorflow.keras.datasets import imdb
# from tensorflow.keras.preprocessing.sequence import pad_sequences

# vocab_size = 10000
# max_length = 200

# (X_train, y_train), (X_test, y_test) = imdb.load_data(num_words=vocab_size)

# X_train = pad_sequences(X_train, maxlen=max_length)
# X_test = pad_sequences(X_test, maxlen=max_length)

# print("Training Shape:", X_train.shape)
# print("Testing Shape:", X_test.shape)


# #3
# def create_model(model_type):
#     model = tf.keras.Sequential([
#         tf.keras.layers.Embedding(vocab_size, 64),
#         model_type(64),
#         tf.keras.layers.Dense(1, activation='sigmoid')
#     ])

#     model.compile(
#         optimizer='adam',
#         loss='binary_crossentropy',
#         metrics=['accuracy']
#     )

#     return model


# #4
# rnn_model = create_model(tf.keras.layers.SimpleRNN)

# rnn_history = rnn_model.fit(
#     X_train, y_train,
#     epochs=3,
#     batch_size=64,
#     validation_split=0.2
# )


# #5
# lstm_model = create_model(tf.keras.layers.LSTM)

# lstm_history = lstm_model.fit(
#     X_train, y_train,
#     epochs=3,
#     batch_size=64,
#     validation_split=0.2
# )


# #6
# gru_model = create_model(tf.keras.layers.GRU)

# gru_history = gru_model.fit(
#     X_train, y_train,
#     epochs=3,
#     batch_size=64,
#     validation_split=0.2
# )


# #7
# models = {
#     'RNN': rnn_model,
#     'LSTM': lstm_model,
#     'GRU': gru_model
# }

# results = {}

# for name, model in models.items():
#     y_pred = (model.predict(X_test) > 0.5).astype(int).flatten()

#     results[name] = [
#         accuracy_score(y_test, y_pred),
#         precision_score(y_test, y_pred),
#         recall_score(y_test, y_pred),
#         f1_score(y_test, y_pred)
#     ]

#     print("\n", name)
#     print("Accuracy:", results[name][0])
#     print("Precision:", results[name][1])
#     print("Recall:", results[name][2])
#     print("F1 Score:", results[name][3])
    
    
    
# #8
# metrics = ['Accuracy', 'Precision', 'Recall', 'F1 Score']

# results_df = pd.DataFrame(results, index=metrics)

# display(results_df)

# results_df.plot(kind='bar', figsize=(9, 5))

# plt.title("RNN vs LSTM vs GRU Performance")
# plt.ylabel("Score")
# plt.ylim(0, 1)
# plt.xticks(rotation=0)
# plt.legend(title="Models")
# plt.show()


# #9
# plt.plot(rnn_history.history['val_accuracy'], label='RNN')
# plt.plot(lstm_history.history['val_accuracy'], label='LSTM')
# plt.plot(gru_history.history['val_accuracy'], label='GRU')

# plt.title("Validation Accuracy Comparison")
# plt.xlabel("Epochs")
# plt.ylabel("Accuracy")
# plt.legend()
# plt.show()

