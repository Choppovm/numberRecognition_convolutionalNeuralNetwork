import sys
import tensorflow
mnist = tensorflow.keras.datasets.mnist
(xTrain, yTrain), (xTest, yTest) = mnist.load_data()
xTrain, xTest = xTrain / 255.0, xTest / 255.0
yTrain = tensorflow.keras.utils.to_categorical(yTrain)
yTest = tensorflow.keras.utils.to_categorical(yTest)
xTrain = xTrain.reshape(
    xTrain.shape[0], xTrain.shape[1], xTrain.shape[2], 1
)
xTest = xTest.reshape(
    xTest.shape[0], xTest.shape[1], xTest.shape[2], 1
)
model = tensorflow.keras.models.Sequential([
    tensorflow.keras.layers.Conv2D(
        32, (3, 3), activation="relu", input_shape=(28, 28, 1)
    ),
    tensorflow.keras.layers.MaxPooling2D(pool_size=(2, 2)),
    tensorflow.keras.layers.Flatten(),
    tensorflow.keras.layers.Dense(128, activation="relu"),
    tensorflow.keras.layers.Dropout(0.5),
    tensorflow.keras.layers.Dense(10, activation="softmax")
])
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)
model.fit(xTrain, yTrain, epochs=10)
model.evaluate(xTest,  yTest, verbose=2)
if len(sys.argv) == 2:
    fileName = sys.argv[1]
    model.save(fileName)
    print(f"Model saved to {fileName}.")