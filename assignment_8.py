# #8.	Perform image classification using a pre-trained Vision Transformer (ViT) model and compare its performance with a CNN model.


# #1
# !pip install transformers -q

# import tensorflow as tf
# import numpy as np
# import matplotlib.pyplot as plt

# from transformers import ViTImageProcessor, TFViTForImageClassification
# from sklearn.metrics import accuracy_score


# #2
# (X_train, y_train), (X_test, y_test) = tf.keras.datasets.cifar10.load_data()

# X_train = X_train[:5000]
# y_train = y_train[:5000].flatten()

# X_test = X_test[:1000]
# y_test = y_test[:1000].flatten()

# X_train = X_train.astype('float32') / 255.0
# X_test = X_test.astype('float32') / 255.0

# print("Training Shape:", X_train.shape)
# print("Testing Shape:", X_test.shape)


# #3
# cnn = tf.keras.Sequential([
#     tf.keras.layers.Input(shape=(32, 32, 3)),
#     tf.keras.layers.Conv2D(32, 3, activation='relu'),
#     tf.keras.layers.MaxPooling2D(),
#     tf.keras.layers.Conv2D(64, 3, activation='relu'),
#     tf.keras.layers.MaxPooling2D(),
#     tf.keras.layers.Flatten(),
#     tf.keras.layers.Dense(128, activation='relu'),
#     tf.keras.layers.Dense(10, activation='softmax')
# ])

# cnn.compile(
#     optimizer='adam',
#     loss='sparse_categorical_crossentropy',
#     metrics=['accuracy']
# )

# cnn_history = cnn.fit(
#     X_train, y_train,
#     epochs=5,
#     batch_size=64,
#     validation_split=0.2
# )



# #4
# cnn_loss, cnn_accuracy = cnn.evaluate(X_test, y_test)

# print("CNN Accuracy:", cnn_accuracy * 100, "%")


# #5
# processor = ViTImageProcessor.from_pretrained(
#     "google/vit-base-patch16-224"
# )

# vit = TFViTForImageClassification.from_pretrained(
#     "google/vit-base-patch16-224"
# )


# #6
# def preprocess_vit(images):
#     images = tf.image.resize(images, (224, 224))
#     images = images * 255.0

#     inputs = processor(
#         images.numpy().astype('uint8'),
#         return_tensors="tf"
#     )

#     return inputs["pixel_values"]

# X_test_vit = preprocess_vit(tf.constant(X_test))



# #7
# predictions = vit(pixel_values=X_test_vit).logits

# vit_pred = tf.argmax(predictions, axis=1).numpy()

# vit_accuracy = accuracy_score(y_test, vit_pred)

# print("ViT Accuracy:", vit_accuracy * 100, "%")



# #8
# models = ['CNN', 'ViT']
# accuracies = [cnn_accuracy, vit_accuracy]

# plt.bar(models, accuracies)

# plt.title("CNN vs ViT Accuracy Comparison")
# plt.xlabel("Models")
# plt.ylabel("Accuracy")
# plt.ylim(0, 1)
# plt.show()

# print("CNN Accuracy:", cnn_accuracy * 100, "%")
# print("ViT Accuracy:", vit_accuracy * 100, "%")