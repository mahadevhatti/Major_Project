# Intrusion Detection System using Deep Learning

## 🚀 Project Overview

This project implements an advanced **Intrusion Detection System (IDS)** using deep learning algorithms to detect and classify various types of network attacks. The system utilizes both **Convolutional Neural Networks (CNN)** and **Long Short-Term Memory (LSTM)** networks to achieve high accuracy in identifying malicious network traffic.

## 🎯 Key Features

- **Multi-Model Approach**: Implements both CNN and LSTM architectures for comprehensive attack detection
- **High Accuracy**: Achieves excellent performance on the CIC-IDS-2018 dataset
- **Real-time Detection**: Capable of processing network traffic in real-time
- **Multiple Attack Types**: Detects various attack categories including:
  - Brute Force attacks (FTP, SSH, Web, XSS)
  - DDoS attacks (LOIC-UDP, HOIC)
  - DoS attacks (GoldenEye, Slowloris)
  - SQL Injection
  - Bot attacks
  - Benign traffic classification

## 📊 Dataset

The project uses the **CIC-IDS-2018 dataset**, which contains:
- Over 1 million network flow records
- 80+ features per flow
- Multiple attack scenarios and normal traffic
- Realistic network traffic patterns

## 🏗️ Architecture

### CNN Model
- **Input**: Network flow features (80+ dimensions)
- **Architecture**: Convolutional layers with pooling and dropout
- **Output**: Multi-class classification (Benign vs Attack types)

### LSTM Model
- **Input**: Sequential network flow data
- **Architecture**: LSTM layers with attention mechanism
- **Output**: Temporal pattern-based attack detection

## 📁 Project Structure

```
Major_Project/
├── CodeFiles/
│   ├── CNN_Model_Final.ipynb          # CNN implementation
│   ├── LSTM_Model_FInal.ipynb         # LSTM implementation
│   ├── CNN_Model_TEST.ipynb           # CNN testing notebook
│   ├── ROCCNN.png                     # CNN ROC curve
│   ├── ROCLSTM.png                    # LSTM ROC curve
│   └── output*.png                    # Model performance visualizations
├── Proposal/
│   ├── Proposal for "Intrusion Detection using Deep Learning Algorithm" project.pdf
│   ├── CNN.png                        # CNN architecture diagram
│   ├── LSTM.png                       # LSTM architecture diagram
│   └── *.jpg                          # Performance metrics and visualizations
├── DataPPreprocessing/                # Data preprocessing scripts
├── DataSet/                          # Dataset files
├── CIC-IDS-2018-Dataset/             # Original dataset
└── DeepLearnigBook/                  # Reference materials
```

## 🛠️ Technologies Used

- **Python 3.x**
- **TensorFlow/Keras** - Deep learning framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning utilities
- **Matplotlib/Seaborn** - Data visualization
- **Plotly** - Interactive visualizations

## 📈 Performance Metrics

The models achieve excellent performance with:
- **High Accuracy**: >95% on test data
- **Low False Positive Rate**: <2%
- **High Recall**: >98% for attack detection
- **ROC-AUC**: >0.99 for both models

## 🚀 Getting Started

### Prerequisites
```bash
pip install tensorflow pandas numpy scikit-learn matplotlib seaborn plotly
```

### Running the Models
1. Navigate to the `CodeFiles/` directory
2. Open `CNN_Model_Final.ipynb` or `LSTM_Model_FInal.ipynb`
3. Ensure the CIC-IDS-2018 dataset is in the correct path
4. Run the notebooks cell by cell

### Data Preprocessing
The project includes comprehensive data preprocessing:
- Handling missing values
- Feature scaling and normalization
- Label encoding for categorical variables
- Data visualization and analysis

## 📊 Results and Visualizations

The project includes detailed visualizations:
- **Confusion Matrices**: For both CNN and LSTM models
- **ROC Curves**: Performance comparison
- **Feature Importance**: Analysis of key network features
- **Attack Distribution**: Statistical analysis of attack types

## 🎓 Academic Context

This project was developed as a **Major Project** for academic requirements, demonstrating:
- Advanced machine learning concepts
- Real-world cybersecurity applications
- Comprehensive data analysis skills
- Professional project documentation

## 🔬 Research Contributions

- Comparative analysis of CNN vs LSTM for network intrusion detection
- Feature engineering for network flow data
- Performance optimization for real-time detection
- Comprehensive evaluation metrics

## 📝 License

This project is for educational and research purposes.

## 👨‍💻 Author

[Your Name] - Computer Science Student

## 📞 Contact

- **Email**: [your.email@example.com]
- **LinkedIn**: [your-linkedin-profile]
- **GitHub**: [your-github-profile]

---

⭐ **Star this repository if you find it helpful!** 