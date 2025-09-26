# numberRecognition_convolutionalNeuralNetwork
Train an AI to recognize drawn numbers. Testing around with convolutional neural networks for a larger project and made this as a basic test.

## Requirements
You'll need a few python libaries installed on your device to run this.

These are listed in requirements.txt.

## Instructions
See instructions.txt.

## How do I increase the accuracy?
Go to trainNumberAI.py, and head to line 29. It should look something like the following:

```
model.fit(xTrain, yTrain, epochs=10)
```

Change the number of epochs - it'll train itself more, becoming more and more accurate.
Bare in mind it trains itself on the database - the font and style of writing matter heavily.
This means you need to write numbers in basically the same way the training data does.

## Does the model already exist?
no. train it yourself by reading instructions.txt. you'll get to see how it works, too.