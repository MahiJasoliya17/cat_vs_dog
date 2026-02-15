# Setup Guide - Cats vs Dogs Classification Project

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Node.js (for optional docx generation)
- Git (for version control)

## Quick Start

### 1. Clone or Download the Project

```bash
git clone <your-repository-url>
cd cats-vs-dogs-classifier
```

Or download and extract the ZIP file.

### 2. Set Up Python Virtual Environment (Recommended)

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- TensorFlow
- Keras
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Flask
- Pillow

### 4. Download the Dataset

1. Go to Kaggle: https://www.kaggle.com/datasets/salader/dogs-vs-cats
2. Download the dataset (you may need to create a Kaggle account)
3. Extract the downloaded file
4. Organize the data in the following structure:

```
dataset/
├── train/
│   ├── cats/      # Put all cat training images here
│   └── dogs/      # Put all dog training images here
└── test/
    ├── cats/      # Put all cat test images here
    └── dogs/      # Put all dog test images here
```

**Note:** If the dataset comes pre-organized, you may just need to rename folders.

### 5. Train the Model

```bash
jupyter notebook train_model.ipynb
```

Then run all cells in order.

**Training Time:**
- CPU: 2-3 hours
- GPU: 30-60 minutes

**Expected Outputs:**
- `cats_dogs_final_model.h5` - Trained model
- `best_cats_dogs_model.h5` - Best checkpoint
- `training_history.png` - Training curves
- `confusion_matrix.png` - Confusion matrix
- `sample_predictions.png` - Sample predictions

### 6. Run the Web Application

#### Option A: Streamlit (Recommended for Demo)

```bash
python app.py
```

Then open your browser to: http://localhost:5000

## File Structure

```
CAT_VS_DOG/
│
├── train_model.ipynb                 # Jupyter notebook
├── app.py                            # Flask web app
├── requirements.txt                  # Python dependencies
├── SETUP_GUIDE.md                    # This file
├── Cats_vs_Dogs_Project_Report.docx  # Project report
│
├── templates/                        # Flask HTML templates
│   └── index.html
│
├── static/                          # users image stored here
│   └── uploads/
│   
├── dataset/                          # Dataset directory
│   ├── train/
│   │   ├── cats/
│   │   └── dogs/
│   └── test/
│       ├── cats/
│       └── dogs/
│
└── models/                           # Saved models (created after training)
    └── cat_vs_dogs_model.h5
```

## Common Issues and Solutions

### Issue 1: Module Not Found Error
**Solution:** Make sure you've activated your virtual environment and installed all requirements:
```bash
pip install -r requirements.txt
```

### Issue 2: CUDA/GPU Not Detected (Warning)
**Solution:** This is normal if you don't have a GPU. The model will train on CPU (slower but works fine).

### Issue 3: Out of Memory Error
**Solution:** Reduce the batch size in the configuration:
```python
BATCH_SIZE = 16  # or 8
```

### Issue 4: Dataset Not Found
**Solution:** Ensure your dataset is in the correct directory structure. Update paths in the script:
```python
TRAIN_DIR = 'path/to/your/dataset/train'
TEST_DIR = 'path/to/your/dataset/test'
```

### Issue 5: Streamlit/Flask App Can't Find Model
**Solution:** Make sure the model file exists and the path is correct:
```python
model_path = "cats_dogs_final_model.h5"  # Update if needed
```

## Testing the Installation

### Quick Test
```bash
python -c "import tensorflow as tf; print('TensorFlow version:', tf.__version__)"
```

### Full Test
```python
# test_setup.py
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import streamlit

print("✓ TensorFlow:", tf.__version__)
print("✓ NumPy:", np.__version__)
print("✓ Matplotlib:", plt.matplotlib.__version__)
print("✓ Streamlit:", streamlit.__version__)
print("\nAll dependencies installed successfully!")
```

## GPU Setup (Optional, for faster training)

### For NVIDIA GPUs:

1. Install CUDA Toolkit (11.2 or higher)
2. Install cuDNN (compatible with CUDA version)
3. Install TensorFlow GPU:
```bash
pip install tensorflow-gpu
```

4. Verify GPU:
```python
import tensorflow as tf
print("GPU Available:", tf.config.list_physical_devices('GPU'))
```

## Next Steps

1. **Train Your Model:** Follow step 5 above
2. **Evaluate Results:** Check the generated visualizations
3. **Deploy Web App:** Follow step 6 above
4. **Customize:** Modify hyperparameters, architecture, or add features

## Getting Help

- Check the README.md for detailed project information
- Review the Jupyter notebook for step-by-step explanations
- Read the Project Report for methodology and results
- Check TensorFlow documentation: https://www.tensorflow.org/
- Streamlit documentation: https://docs.streamlit.io/

## Resources

- **Dataset:** https://www.kaggle.com/datasets/salader/dogs-vs-cats
- **TensorFlow Tutorials:** https://www.tensorflow.org/tutorials
- **Keras Documentation:** https://keras.io/
- **CNN Architectures:** https://paperswithcode.com/methods/category/convolutional-neural-networks

---

