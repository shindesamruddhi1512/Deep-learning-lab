# #3.	Implement forward propagation and backpropagation using TensorFlow/Keras. Analyze the effect of different learning rates and the number of epochs on model performance.


# #1
# !pip install tensorflow kagglehub -q

# import tensorflow as tf
# import numpy as np
# import matplotlib.pyplot as plt
# import kagglehub
# import os


# #2
# path = kagglehub.dataset_download("emmarex/plantdisease")

# print("Dataset downloaded:", path)

# # Locate tomato images
# tomato_path = os.path.join(path, "PlantVillage")

# print("Dataset Path:", tomato_path)
# print("Available Classes:", os.listdir(tomato_path)[:10])


# #3
# tomato_dirs = [
#     os.path.join(tomato_path, folder)
#     for folder in os.listdir(tomato_path)
#     if folder.startswith("Tomato")
# ]

# train_data = tf.keras.utils.image_dataset_from_directory(
#     tomato_path,
#     validation_split=0.2,
#     subset="training",
#     seed=42,
#     image_size=(64, 64),
#     batch_size=32,
#     labels="inferred",
#     class_names=[os.path.basename(d) for d in tomato_dirs]
# )

# test_data = tf.keras.utils.image_dataset_from_directory(
#     tomato_path,
#     validation_split=0.2,
#     subset="validation",
#     seed=42,
#     image_size=(64, 64),
#     batch_size=32,
#     labels="inferred",
#     class_names=[os.path.basename(d) for d in tomato_dirs]
# )

# num_classes = len(train_data.class_names)

# # Normalize images
# train_data = train_data.map(lambda x, y: (x / 255.0, y))
# test_data = test_data.map(lambda x, y: (x / 255.0, y))

# print("Number of Classes:", num_classes)



# #4
# def create_model(lr):
#     model = tf.keras.Sequential([
#         tf.keras.layers.Input(shape=(64, 64, 3)),
#         tf.keras.layers.Flatten(),
#         tf.keras.layers.Dense(128, activation='relu'),
#         tf.keras.layers.Dense(num_classes, activation='softmax')
#     ])

#     model.compile(
#         optimizer=tf.keras.optimizers.Adam(learning_rate=lr),
#         loss='sparse_categorical_crossentropy',
#         metrics=['accuracy']
#     )

#     return model


# #5
# learning_rates = [0.01, 0.001, 0.0001]
# results = {}

# for lr in learning_rates:
#     model = create_model(lr)

#     history = model.fit(
#         train_data,
#         epochs=5,
#         validation_data=test_data,
#         verbose=1
#     )

#     loss, accuracy = model.evaluate(test_data, verbose=0)
#     results[lr] = accuracy

#     print("Learning Rate:", lr, "Accuracy:", accuracy)
    
    
    
# #6
# plt.plot(list(results.keys()), list(results.values()), marker='o')

# plt.xscale('log')
# plt.xlabel("Learning Rate")
# plt.ylabel("Test Accuracy")
# plt.title("Effect of Learning Rate")
# plt.show()



# #7
# model = create_model(0.001)

# history = model.fit(
#     train_data,
#     epochs=15,
#     validation_data=test_data
# )

# plt.plot(history.history['accuracy'], label='Training Accuracy')
# plt.plot(history.history['val_accuracy'], label='Validation Accuracy')

# plt.xlabel("Epochs")
# plt.ylabel("Accuracy")
# plt.title("Effect of Epochs")
# plt.legend()
# plt.show()



