import tensorflow as tf

print("TensorFlow is working!")
print("TensorFlow Version:", tf.__version__)

print("\nAvailable devices:")
print(tf.config.list_physical_devices())