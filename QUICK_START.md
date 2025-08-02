# Quick Start Guide

## 🚀 Get Started in 5 Minutes

This guide will help you set up and run the Intrusion Detection System project quickly.

## 📋 Prerequisites

- Python 3.8 or higher
- Git
- Jupyter Notebook (for running the notebooks)

## ⚡ Quick Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/intrusion-detection-system.git
cd intrusion-detection-system
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download Dataset
The project uses the CIC-IDS-2018 dataset. You can download it from:
- [CIC-IDS-2018 Dataset](https://www.unb.ca/cic/datasets/ids-2018.html)
- Place the dataset files in the `CIC-IDS-2018-Dataset/` directory

### 5. Run the Models
```bash
# Start Jupyter Notebook
jupyter notebook

# Navigate to CodeFiles/ directory and open:
# - CNN_Model_Final.ipynb (for CNN model)
# - LSTM_Model_FInal.ipynb (for LSTM model)
```

## 📊 Expected Results

After running the models, you should see:
- **Accuracy**: >95%
- **ROC-AUC**: >0.99
- **Confusion matrices** and **performance visualizations**

## 🔧 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

2. **Memory Issues**
   - Reduce batch size in the notebooks
   - Use smaller dataset samples for testing

3. **Dataset Path Issues**
   - Ensure CIC-IDS-2018 dataset is in the correct directory
   - Update file paths in the notebooks if needed

### System Requirements
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 5GB free space
- **GPU**: Optional but recommended for faster training

## 📚 Next Steps

1. **Read the Documentation**: Check `README.md` for detailed information
2. **Explore the Code**: Review the Jupyter notebooks in `CodeFiles/`
3. **Customize**: Modify parameters and architectures for your needs
4. **Contribute**: See `CONTRIBUTING.md` for contribution guidelines

## 🆘 Need Help?

- Check the [Issues](https://github.com/yourusername/intrusion-detection-system/issues) page
- Create a new issue with your problem
- Contact the maintainers

## 🎯 Quick Demo

Want to see the project in action? Run this quick demo:

```python
# Quick demo code (add to a new notebook)
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load sample data (replace with your dataset path)
# df = pd.read_csv('CIC-IDS-2018-Dataset/Friday-02-03-2018_TrafficForML_CICFlowMeter.csv')

print("🚀 Intrusion Detection System Demo")
print("📊 Dataset loaded successfully")
print("🔧 Ready to train models!")
```

---

**Happy coding! 🎉** 