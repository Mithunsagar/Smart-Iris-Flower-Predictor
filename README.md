# 🌸 Smart Iris Flower Classification App

A Machine Learning web application that predicts the species of an iris flower based on its physical features.

---

## 🚀 Project Overview

This project uses a **Logistic Regression model** to classify iris flowers into three categories:

* 🌸 Setosa
* 🌼 Versicolor
* 🌺 Virginica

The model is trained on the famous Iris dataset and deployed using an interactive **Streamlit UI**.

---

## 🎯 Features

* ✅ Machine Learning model (Logistic Regression)
* ✅ Clean and interactive UI using Streamlit
* ✅ Real-time prediction
* ✅ User-friendly sliders for input
* ✅ Fast and lightweight

---

## 🧠 Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Joblib

---

## 📂 Project Structure

```
flower_ml/
│
├── data/
│   └── Iris.csv
│
├── model/
│   └── model.pkl
│
├── train.py
├── app.py
├── requirements.txt
├── README.md
```

---

## ⚙️ How It Works

1. Dataset is loaded and preprocessed
2. Model is trained using Logistic Regression
3. Trained model is saved using Joblib
4. Streamlit app loads the model
5. User inputs values using sliders
6. Model predicts the flower type

---

## ▶️ Run the Project

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

### Step 2: Train the model

```
python train.py
```

### Step 3: Run the app

```
streamlit run app.py
```

---

## 📊 Example Input

| Feature      | Value |
| ------------ | ----- |
| Sepal Length | 5.1   |
| Sepal Width  | 3.5   |
| Petal Length | 1.4   |
| Petal Width  | 0.2   |

👉 Output: **Setosa 🌸**

---

## 🌟 Future Improvements

* Add model comparison (KNN, SVM)
* Improve UI design (dark theme)
* Deploy online (Streamlit Cloud / Render)
* Add visualization graphs

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!
