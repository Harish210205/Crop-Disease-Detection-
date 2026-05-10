# Crop Disease Detection using AI and Image Classification

An AI-powered crop disease detection system that identifies plant leaf diseases from images using a Vision Transformer (ViT) model. The project provides real-time predictions through a web-based interface and is designed to support precision agriculture by enabling early and accurate disease diagnosis.

---

## Overview

Plant diseases significantly reduce agricultural productivity and can lead to substantial financial losses for farmers. Traditional diagnosis often depends on manual inspection by experts, which is time-consuming and not always accessible.

This project automates disease detection using deep learning and computer vision. Users can upload an image of a plant leaf, and the system returns the predicted disease class along with a confidence score.

### Key Highlights

* Vision Transformer (ViT)-based image classification
* Transfer learning for improved performance
* Real-time disease prediction via web application
* Confidence score output
* Fast inference (< 2 seconds)
* Designed for practical agricultural use

---

## Features

* Classifies healthy and diseased crop leaves
* Supports multiple disease categories
* Applies image preprocessing and data augmentation
* Displays prediction confidence
* User-friendly web interface
* Easily extensible to new crops and disease classes

---

## Model Performance

|         Metric |       Value |
| -------------: | ----------: |
|       Accuracy |       96.0% |
|      Precision |       95.0% |
|         Recall |       94.0% |
|       F1-Score |       94.5% |
|    Specificity |       95.0% |
| Inference Time | < 2 seconds |

---

## Tech Stack

### Programming Language

* Python

### Deep Learning & Data Science

* TensorFlow / Keras
* PyTorch (optional implementation)
* NumPy
* Pandas
* Matplotlib
* scikit-learn

### Computer Vision

* OpenCV
* Pillow

### Model Architecture

* Vision Transformer (ViT)
* Transfer Learning

### Web Framework

* Flask

### Deployment

* Docker (optional)

---

## Project Structure

```text
Crop-Disease-Detection/
│── data/
│   ├── train/
│   ├── validation/
│   └── test/
│
│── models/
│   └── vit_model.h5
│
│── notebooks/
│   └── training.ipynb
│
│── static/
│── templates/
│   └── index.html
│
│── app.py
│── train.py
│── predict.py
│── requirements.txt
│── README.md
```

---

## Dataset

This project can be trained on publicly available plant disease datasets such as:

* PlantVillage Dataset

The dataset includes images of healthy and diseased leaves across multiple crops.

---

## Methodology

1. **Data Collection** – Gather labeled plant leaf images.
2. **Preprocessing** – Resize, normalize, and clean images.
3. **Data Augmentation** – Apply rotation, flipping, zoom, and brightness adjustments.
4. **Model Training** – Fine-tune a Vision Transformer using transfer learning.
5. **Evaluation** – Measure accuracy, precision, recall, and F1-score.
6. **Deployment** – Serve predictions through a Flask-based web application.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/crop-disease-detection.git
cd crop-disease-detection
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Train the Model

```bash
python train.py
```

### Run the Web Application

```bash
python app.py
```

### Open in Browser

```text
http://127.0.0.1:5000
```

### Predict from a Script

```bash
python predict.py --image sample_leaf.jpg
```

---

## Sample Workflow

1. Open the web application.
2. Upload a plant leaf image.
3. Click **Predict**.
4. View the predicted disease name and confidence score.

---

## Example Output

```text
Prediction: Tomato Early Blight
Confidence: 98.2%
Suggested Action: Remove infected leaves and apply appropriate fungicide.
```

---

## Research Publication

**Crop Disease Detection using AI and Image Classification**

Published in the **ICAEM 2026 Conference**.

---

## Applications

* Precision agriculture
* Crop health monitoring
* Early disease diagnosis
* Decision support for farmers
* Agricultural advisory platforms

---

## Future Enhancements

* Mobile application for field use
* Multilingual support
* Treatment recommendations
* Explainable AI (Grad-CAM)
* Cloud deployment
* Offline inference for low-connectivity regions

---

## Results Summary

Compared with traditional machine learning and CNN-based models, the Vision Transformer achieved superior classification performance and better generalization across visually similar disease categories.

| Model                       | Accuracy |
| --------------------------- | -------: |
| Threshold-Based Method      |      82% |
| Support Vector Machine      |      88% |
| CNN                         |      93% |
| Hybrid CNN + LSTM           |      95% |
| Proposed Vision Transformer |      96% |

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

## License

This project is licensed under the MIT License.

---

## Author

**Harish Sharma**
B.Tech Computer Science Engineering
SRM Institute of Science and Technology

* GitHub: [https://github.com/Arthhh65](https://github.com/Arthhh65)
* LinkedIn: [https://www.linkedin.com/in/arth-joshi-76927b2b3](https://www.linkedin.com/in/arth-joshi-76927b2b3)

---

## Acknowledgements

* PlantVillage Dataset
* TensorFlow and PyTorch comm
