# Machine Learning Portfolio

Classification and regression projects built with Python and scikit-learn.

| Project | Type | Notebook | Data file needed |
|---|---|---|---|
| Insurance premium prediction | Regression | [Insurance.ipynb](Insurance.ipynb) | `insurance.csv` |
| Loan approval prediction | Classification | [Loan_prediction.ipynb](Loan_prediction.ipynb) | `Loan Data.csv` |
| Kidney disease prediction | Classification | [Kidney_disease.ipynb](Kidney_disease.ipynb) | `kidney_disease.csv` |
| Used car price estimation | Regression | [car_ML.ipynb](car_ML.ipynb) | `quikr_car.csv` |
| Laptop price prediction | Regression | [laptop_ML.ipynb](laptop_ML.ipynb) | `laptop_data.csv` |
| Purchase prediction ([app](purchase_app.py)) | Classification | [Purchase_prediction.ipynb](Purchase_prediction.ipynb) | the CSV named in the notebook |

## Run locally
```bash
git clone https://github.com/Smit0510/machine-learning-portfolio.git
cd machine-learning-portfolio
pip install -r requirements.txt
jupyter notebook
```

The datasets are not included. Place each CSV file in the project folder before running its notebook.

Notebook outputs are cleared. Saved models are included only for the purchase app: `streamlit run purchase_app.py` (needs `pip install streamlit`).

The kidney disease model is a learning project and must not be used for medical decisions.
