# Fruit Detector 🍎🍌🍓

Fruit Detector is a deep learning project that detects and identifies different types of fruits in images or videos using advanced object detection techniques. The system is designed to be fast, accurate, and easy to use.

---

## Features

* Detects multiple fruit types with high accuracy.
* Uses YOLOv8, a state-of-the-art object detection model.
* Supports data augmentation techniques to improve performance.
* Visualizes detected fruits with bounding boxes and class labels.
* Easily configurable for different datasets and fruit classes.

---

## Dataset

* The original dataset annotations were in **XML format**.
* A custom Python script was used to **convert the XML annotations to YOLO format** for training.
* The dataset is organized into **training and validation sets** to ensure robust model performance.

---

## Training

The model is trained with the YOLOv8 architecture. Data augmentation, proper learning rate scheduling, and weight regularization are applied to improve accuracy and reduce overfitting. Training is performed over multiple epochs until the model converges.

---

## Inference

Once trained, the model can detect fruits in new images or video streams. Detected fruits are displayed with bounding boxes and labeled with their class names. The system can also count the number of fruits detected in a scene.

---

## Performance

* Accurate detection of multiple fruit types.
* Works efficiently on modern GPUs.
* Robust to variations in lighting and background.

---

## Notes

* Ensure the dataset is well-labeled for best results.
* Adjust training parameters and augmentation settings based on the dataset size and hardware.
* The trained model can be exported for deployment in various formats.
