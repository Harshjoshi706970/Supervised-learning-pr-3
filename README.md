Risk Alert Classifier – Machine Learning Project


1. Project Overview
The Risk Alert Classifier is a Machine Learning classification project designed to identify high-risk customers based on their financial and behavioural information.
The project focuses on developing a classification model for a digital banking platform to help identify customers who may default on payments or exhibit potentially fraudulent behaviour.
The main objective is to build an accurate classification model that can identify high-risk customers while minimizing false negatives.


2. Business Problem
Digital banking platforms face challenges in identifying customers who may pose financial risks.
Traditional methods may fail to identify high-risk customers at an early stage.
This project uses Machine Learning classification algorithms to predict customer risk status and support better business decisions.
Business Objective:
•	Identify high-risk customers.
•	Minimize false negative predictions.
•	Improve risk detection.
•	Compare different classification algorithms.
•	Select the best-performing model based on business requirements.


3. Dataset Description
•	Dataset Name: Risk Alert Classifier Dataset
•	Total Records: 4,600
•	Total Columns: 19
•	Target Variable: risk_status
•	Problem Type: Binary Classification
Target variable:
•	1 – Risk
•	0 – Non-Risk
The dataset contains customer-related financial and behavioural information.


4. Technologies Used
•	Python
•	Jupyter Notebook
•	Pandas
•	NumPy
•	Matplotlib
•	Seaborn
•	Scikit-learn
•	Imbalanced-learn
•	SciPy
•	Streamlit


5. Project Workflow
Step 1: Data Understanding
•	Load the dataset.
•	Understand dataset structure.
•	Check data types.
•	Analyze statistical summaries.
•	Identify missing values.
Step 2: Data Preprocessing
•	Handle missing values using KNN Imputation.
•	Separate independent and dependent variables.
•	Perform train-test splitting.
•	Apply feature scaling where required.
Step 3: Exploratory Data Analysis
•	Analyze target variable distribution.
•	Identify class imbalance.
•	Visualize important patterns in the dataset.
Step 4: Model Building
The following classification algorithms and techniques are explored:
1.	Logistic Regression
2.	Decision Tree Classifier
3.	Random Forest Classifier
Step 5: Handling Imbalanced Data
Different sampling techniques are applied:
•	Random Under-Sampling
•	Random Over-Sampling
•	SMOTE
•	ADASYN
These techniques help address class imbalance and improve minority-class detection.
Step 6: Model Optimization
Hyperparameter optimization techniques:
•	Randomized Search CV
•	Grid Search CV
Decision Tree and Random Forest models are optimized to improve classification performance.
Step 7: Model Evaluation
The following evaluation metrics are used:
•	Accuracy
•	Precision
•	Recall
•	F1-Score
•	Confusion Matrix
•	ROC Curve
•	AUC-ROC Score
Special attention is given to minority-class recall and false negatives.


6. Model Evaluation
Models are compared using different evaluation metrics.
Metric	Purpose
Accuracy	Measures overall prediction correctness
Precision	Measures how many predicted risk customers are actually risky
Recall	Measures how many actual risk customers are correctly identified
F1-Score	Balances precision and recall
AUC-ROC	Measures the model's ability to distinguish between classes
Confusion Matrix	Shows correct and incorrect predictions
Important Business Metric:
False negatives are particularly important because they represent actual high-risk customers incorrectly classified as non-risk.
Therefore, the final model selection prioritizes strong minority-class recall and a lower false-negative count.


7. Hyperparameter Tuning
Randomized Search CV is applied to optimize:
•	Decision Tree hyperparameters
•	Random Forest hyperparameters
Grid Search CV is then used for further fine-tuning of the best-performing candidate model.
Cross-validation F1-scores are used to compare model performance during tuning.


8. ROC Curve and AUC-ROC
ROC curves are plotted to compare the classification models.
AUC-ROC scores are calculated to evaluate how effectively each model distinguishes between risk and non-risk customers.
The final model is selected by considering both classification performance and business requirements.


9. Final Conclusion
This project demonstrates how Machine Learning classification techniques can be used for customer risk identification in digital banking.
Different classification algorithms, sampling techniques, and hyperparameter optimization methods are explored.
The final model should be selected based on its ability to identify high-risk customers, minimize false negatives, and maintain a reasonable precision level.
The project provides a foundation for developing an automated risk alert system that supports better financial risk management.


10. Installation and Execution
Clone the repository:
git clone https://github.com/your-username/risk-alert-classifier.git
Navigate to the project directory:
cd risk-alert-classifier
Install the required libraries:
pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn scipy jupyter streamlit
Open Jupyter Notebook:
jupyter notebook
Open the project notebook and execute the cells sequentially.
Note: Place the dataset CSV file in the project directory and update the dataset path in the notebook before execution.


11. Streamlit Application
The project submission can include a Streamlit application for interactive customer risk prediction.
To run the application after creating app.py:
streamlit run app.py


12. Future Improvements
•	Develop an interactive Streamlit dashboard.
•	Improve model performance through advanced feature engineering.
•	Implement automated model deployment.
•	Monitor model performance over time.
•	Optimize classification thresholds to reduce false negatives.
•	Implement real-time customer risk prediction.




