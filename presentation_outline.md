# Week 4 Capstone Presentation — House Price Prediction
## Slide 1: Title
House Price Prediction: End-to-End Machine Learning Deployment

## Slide 2: Problem Statement
Estimate a property's approximate price from basic property characteristics to demonstrate a complete ML application.

## Slide 3: Inputs and Dataset
Area (sq. ft.), bedrooms, bathrooms, age, location; target is price in lakh. Dataset is generated for learning and demonstration.

## Slide 4: Data Preprocessing
- Separate features and target
- Fill missing numeric/categorical values
- Standardize numeric fields
- One-hot encode location
- Use a train/test split

## Slide 5: Model
Random Forest Regressor; ensemble of decision trees for a numeric price prediction.

## Slide 6: Testing and Evaluation
Report MAE, RMSE, and R² printed by `train_model.py`. Explain that test data is held out from training.

## Slide 7: Deployment
Joblib stores the fitted preprocessing + model pipeline. Flask exposes `/predict` and `/health` endpoints and a web form.

## Slide 8: Demo
Train model, run `python app.py`, open `http://127.0.0.1:5000`, enter property details, and show predicted price.

## Slide 9: Limitations and Future Scope
Synthetic dataset; prediction is not a real valuation. Future: larger verified dataset, more features, model comparison, authentication, cloud deployment, monitoring.

## Slide 10: Conclusion
Demonstrates an end-to-end path from data preparation and training to model serialization and a usable prediction web app.
