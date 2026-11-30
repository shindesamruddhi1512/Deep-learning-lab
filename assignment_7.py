# #7.	Implement a pre-trained BERT model for sentiment analysis or text classification on a sample dataset.


# #1
# !pip install transformers datasets -q

# import tensorflow as tf
# import numpy as np
# import matplotlib.pyplot as plt

# from transformers import AutoTokenizer, TFAutoModelForSequenceClassification
# from datasets import load_dataset
# from sklearn.metrics import accuracy_score, classification_report


# #2
# dataset = load_dataset("imdb")

# train_data = dataset["train"].shuffle(seed=42).select(range(2000))
# test_data = dataset["test"].shuffle(seed=42).select(range(500))

# print("Training Samples:", len(train_data))
# print("Testing Samples:", len(test_data))



# #3
# model_name = "bert-base-uncased"

# tokenizer = AutoTokenizer.from_pretrained(model_name)

# model = TFAutoModelForSequenceClassification.from_pretrained(
#     model_name,
#     num_labels=2
# )


# #4
# def tokenize_data(data):
#     return tokenizer(
#         data["text"],
#         padding="max_length",
#         truncation=True,
#         max_length=128
#     )

# train_tokens = tokenize_data(train_data)
# test_tokens = tokenize_data(test_data)

# X_train = dict(train_tokens)
# X_test = dict(test_tokens)

# y_train = np.array(train_data["label"])
# y_test = np.array(test_data["label"])


# #5
# model.compile(
#     optimizer=tf.keras.optimizers.Adam(learning_rate=2e-5),
#     loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
#     metrics=['accuracy']
# )

# history = model.fit(
#     X_train,
#     y_train,
#     epochs=2,
#     batch_size=8,
#     validation_split=0.1
# )


# #6
# predictions = model.predict(X_test)

# y_pred = np.argmax(predictions.logits, axis=1)

# accuracy = accuracy_score(y_test, y_pred)

# print("BERT Test Accuracy:", accuracy * 100, "%")

# print("\nClassification Report:")
# print(classification_report(y_test, y_pred))


# #7
# plt.plot(history.history['accuracy'], label='Training Accuracy')
# plt.plot(history.history['val_accuracy'], label='Validation Accuracy')

# plt.title("BERT Model Accuracy")
# plt.xlabel("Epochs")
# plt.ylabel("Accuracy")
# plt.legend()
# plt.show()



# #8
# review = ["This movie was amazing and I really enjoyed it!"]

# inputs = tokenizer(
#     review,
#     return_tensors="tf",
#     padding=True,
#     truncation=True,
#     max_length=128
# )

# prediction = model(inputs).logits
# result = tf.argmax(prediction, axis=1).numpy()[0]

# print("Sentiment:", "Positive" if result == 1 else "Negative")

