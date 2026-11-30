# #6.	Design and implement a Convolutional Neural Network (CNN) for image classification (CIFAR-10 / Tomato disease dataset).


# #1
# import tensorflow as tf
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.metrics import classification_report, confusion_matrix
# import seaborn as sns


# #2
# (X_train, y_train), (X_test, y_test) = tf.keras.datasets.cifar10.load_data()

# # Normalize images
# X_train = X_train / 255.0
# X_test = X_test / 255.0

# class_names = ['Airplane', 'Automobile', 'Bird', 'Cat', 'Deer',
#                'Dog', 'Frog', 'Horse', 'Ship', 'Truck']

# print("Training Shape:", X_train.shape)
# print("Testing Shape:", X_test.shape)


# #3
# plt.figure(figsize=(8, 5))

# for i in range(10):
#     plt.subplot(2, 5, i + 1)
#     plt.imshow(X_train[i])
#     plt.title(class_names[y_train[i][0]])
#     plt.axis('off')

# plt.tight_layout()
# plt.show()


# #4
# model = tf.keras.Sequential([
#     tf.keras.layers.Input(shape=(32, 32, 3)),

#     tf.keras.layers.Conv2D(32, (3, 3), activation='relu'),
#     tf.keras.layers.MaxPooling2D((2, 2)),

#     tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
#     tf.keras.layers.MaxPooling2D((2, 2)),

#     tf.keras.layers.Flatten(),
#     tf.keras.layers.Dense(128, activation='relu'),
#     tf.keras.layers.Dense(10, activation='softmax')
# ])

# model.compile(
#     optimizer='adam',
#     loss='sparse_categorical_crossentropy',
#     metrics=['accuracy']
# )

# model.summary()


# #5
# history = model.fit(
#     X_train, y_train,
#     epochs=10,
#     batch_size=64,
#     validation_split=0.2
# )


# #6
# loss, accuracy = model.evaluate(X_test, y_test)

# print("Test Accuracy:", accuracy * 100, "%")
# print("Test Loss:", loss)



# #7
# plt.plot(history.history['accuracy'], label='Training Accuracy')
# plt.plot(history.history['val_accuracy'], label='Validation Accuracy')

# plt.title("CNN Model Accuracy")
# plt.xlabel("Epochs")
# plt.ylabel("Accuracy")
# plt.legend()
# plt.show()


# #8
# y_pred = np.argmax(model.predict(X_test), axis=1)

# cm = confusion_matrix(y_test, y_pred)

# sns.heatmap(
#     cm, annot=True, fmt='d', cmap='Blues',
#     xticklabels=class_names,
#     yticklabels=class_names
# )

# plt.xlabel("Predicted")
# plt.ylabel("Actual")
# plt.title("Confusion Matrix")
# plt.show()



# #9
# print(classification_report(
#     y_test,
#     y_pred,
#     target_names=class_names
# ))


