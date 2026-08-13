# 🚦 Traffic Sign Recognition Using CNN

A Deep Learning-based **Traffic Sign Recognition System** that classifies traffic sign images into **43 different categories** using a Convolutional Neural Network (CNN).

The project uses the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset and applies image preprocessing, normalization, data augmentation, CNN model training, and performance evaluation.

## 📌 Project Overview

Traffic Sign Recognition is an important application of Computer Vision and Artificial Intelligence, particularly for **Advanced Driver Assistance Systems (ADAS)** and autonomous vehicles.

This project aims to automatically identify traffic signs from images and classify them into their corresponding categories.

The system takes a traffic sign image as input and predicts which of the **43 traffic sign classes** it belongs to.

## ✨ Features

* 🚦 Recognition of 43 different traffic sign classes
* 🖼️ Image preprocessing and resizing
* 🔄 Image normalization
* 📈 Data augmentation
* 🧠 CNN-based image classification
* 📊 Model performance evaluation
* 📉 Accuracy and loss visualization
* 🎯 Confusion matrix and classification metrics
* 🔍 Prediction on individual traffic sign images

## 🗂️ Dataset

This project uses the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset.

The dataset contains thousands of traffic sign images belonging to **43 different classes**.

Each class represents a different type of traffic sign, such as:

* Speed limit signs
* No entry
* Stop
* Yield
* Priority road
* Pedestrian crossing
* Road work
* No overtaking
* Dangerous curve
* And many others

### Dataset Structure

```text
dataset/
├── Train/
│   ├── 0/
│   ├── 1/
│   ├── 2/
│   ├── ...
│   └── 42/
│
├── Test/
│   └── test images
│
└── Meta/
    └── metadata
```

> **Note:** The dataset is not included in this repository. Download it separately and place it in the appropriate directory.

## 🧠 Model

A **Convolutional Neural Network (CNN)** is used for traffic sign classification.

The general architecture consists of:

```text
Input Image
     ↓
Image Resizing
     ↓
Normalization
     ↓
Convolutional Layers
     ↓
Pooling Layers
     ↓
Flatten
     ↓
Fully Connected Layers
     ↓
Dropout
     ↓
Output Layer
     ↓
43 Traffic Sign Classes
```

CNNs are suitable for this task because they can automatically learn important visual features such as:

* Edges
* Shapes
* Colors
* Patterns
* Sign symbols

## ⚙️ Technologies Used

* **Python**
* **TensorFlow / Keras**
* **OpenCV**
* **NumPy**
* **Pandas**
* **Matplotlib**
* **Scikit-learn**
* **Pillow**

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/traffic-sign-recognition.git
cd traffic-sign-recognition
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on macOS/Linux:

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 How to Run

### 1. Prepare the Dataset

Download the GTSRB dataset and place it inside the project directory.

### 2. Train the Model

Run the training script:

```bash
python train.py
```

The trained model can then be saved for later predictions.

### 3. Test the Model

Run the evaluation script:

```bash
python evaluate.py
```

### 4. Make Predictions

Provide a traffic sign image to the prediction script:

```bash
python predict.py
```

The model will return the predicted traffic sign class.

## 📊 Model Evaluation

The model can be evaluated using several performance metrics:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix
* Training and Validation Loss
* Training and Validation Accuracy

Example evaluation outputs include:

```text
Accuracy
Precision
Recall
F1 Score
Confusion Matrix
```

## 📈 Results

The trained CNN model is evaluated on unseen traffic sign images to determine its classification performance.

Evaluation visualizations include:

* Training vs. Validation Accuracy
* Training vs. Validation Loss
* Confusion Matrix
* Classification Report
* Sample Predictions

> Add your final model accuracy here after training, for example:
>
> **Test Accuracy: XX.XX%**

## 📁 Project Structure

```text
Traffic-Sign-Recognition/
│
├── dataset/
│   └── GTSRB/
│
├── notebooks/
│   └── traffic_sign_recognition.ipynb
│
├── src/
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── models/
│   └── traffic_sign_model.h5
│
├── results/
│   ├── confusion_matrix.png
│   ├── accuracy.png
│   └── loss.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

> You can modify this structure according to your actual project files.

## 🔮 Future Improvements

Possible improvements include:

* Use deeper CNN architectures
* Transfer learning using models such as ResNet or MobileNet
* Real-time traffic sign detection using a camera
* Object detection using YOLO
* Deploy the model as a web application
* Deploy the model as a mobile application
* Improve performance using additional data augmentation
* Optimize the model for edge devices

## 🎯 Applications

Traffic Sign Recognition can be used in:

* 🚗 Autonomous Vehicles
* 🛣️ Advanced Driver Assistance Systems
* 🚘 Intelligent Transportation Systems
* 📱 Mobile Computer Vision Applications
* 🚦 Smart Traffic Management
* 🤖 Robotics

## 👨‍💻 Author

**Sejan Shrestha**

Information Technology Student

This project was developed as part of my learning and practical work in **Artificial Intelligence, Machine Learning, and Computer Vision**.

## 📄 License

This project is intended for educational and research purposes.
