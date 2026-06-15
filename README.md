💳 Credit Card Fraud Detection System with Live ML Dashboard

🚀 Live Demo
Experience the live interactive machine learning dashboard here: 
🔗 [Live Web App on PythonAnywhere](https://palaktonke.pythonanywhere.com/static/ml_dashboard.html)

📌 Project Overview & Why I Built This
Financial fraud is a multi-billion dollar problem globally. Traditional rule-based systems often fail to catch sophisticated and evolving fraud patterns. 

I built this project to bridge the gap between complex Machine Learning models and end-users. This system allows anyone to input specific transactional metadata and instantly get an accurate prediction of whether a transaction is genuine or fraudulent, backed by real-time visual analytics.

🌎 Real-World Utility & Impact
* Instant Fraud Mitigation: Helps financial institutions and e-commerce platforms flag high-risk transactions before they are processed.
* Data-Driven Decisions: Instead of just a "Yes/No" output, it provides statistical percentages, helping risk analysts audit transactions effectively.
* User-Friendly Interface: Financial managers don't need to know how to write Python code; they can interact with the ML model directly through a clean browser UI.

🛠️ Architecture & Tech Stack (How it was Built)
1. Front-End (Interactive Dashboard)
* HTML5 & CSS3: Used to build a clean, modern, and responsive user interface (`ml1-dashboard.html`) that captures user data seamlessly.
* Chart.js / Data Visualization: Integrated interactive **Donut Charts** and **Line Graphs** to represent the exact breakdown of Fraud vs. Genuine percentages and risk distribution curves.

2. Back-End & Deployment
* Python: The core language used for the entire machine learning pipeline and backend routing.
* Flask (`app.py`): Acts as the bridge/API that takes the 30 inputs from the HTML form, passes them to the trained ML model, and sends the prediction back to the dashboard.
* PythonAnywhere: Used to host and deploy the web application live on the cloud.

### 3. Machine Learning & Data Processing
* Pandas & NumPy: Used to clean the highly dimensional dataset, handle structural balancing, and transform numeric features.
* Random Forest Classifier (Scikit-Learn): The core ML algorithm chosen for training. It handles non-linear relationships and high-dimensional data perfectly, ensuring high precision and recall scores while minimizing false positives.
* 30 Feature Inputs: The model analyzes 30 precise numerical transaction variables (anonymized PCA components + Transaction Amount) to determine fraud probability.

🌟 Key Advantages of This System
* High Accuracy with Random Forest: Uses an ensemble learning method, making it highly robust against overfitting compared to simple decision trees.
* Real-Time Visual Insights: The inclusion of donut and line charts gives immediate clarity on the severity of risk.
* Lightweight and Scalable: Built with Flask, making it incredibly fast to process requests and easy to scale into microservices.

⚙️ Setup & Installation
To run this project locally on your machine:

Clone the repository
   ```bash
  git clone (https://github.com/palaktonke06-a11y/Credit-Card-Fraud-Detection.git)
   cd Credit-Card-Fraud-Detection
