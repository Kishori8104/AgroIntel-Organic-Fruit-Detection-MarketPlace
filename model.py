import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

train_path = "DataSet"

# IMAGE PREPROCESSING
train_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True
)

train_data = train_datagen.flow_from_directory(
    train_path,
    target_size=(128,128),
    batch_size=16,
    class_mode='binary',
    subset='training'
)

val_data = train_datagen.flow_from_directory(
    train_path,
    target_size=(128,128),
    batch_size=16,
    class_mode='binary',
    subset='validation'
)

# DNN MODEL (fully-connected)
# We flatten the image inputs and use dense layers for classification.
model = Sequential([
    tf.keras.layers.Input(shape=(128,128,3)),
    Flatten(),
    Dense(1024, activation='relu'),
    Dropout(0.5),
    Dense(512, activation='relu'),
    Dropout(0.4),
    Dense(128, activation='relu'),
    Dropout(0.3),
    Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# TRAIN
model.fit(
    train_data,
    validation_data=val_data,
    epochs=15
)

# SAVE MODEL
model.save("organic_model.h5")

print("MODEL TRAINED SUCCESSFULLY")