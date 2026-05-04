import gradio as gr
import pickle
import pandas as pd

# Load model and columns
model = pickle.load(open("interior_cost_model.pkl", "rb"))
columns = pickle.load(open("model_columns.pkl", "rb"))

# Prediction function
def predict_cost(area, rooms, material, city, design):
    input_data = {}

    # Initialize all columns to 0
    for col in columns:
        input_data[col] = 0

    # Fill basic inputs
    input_data['area_sqft'] = area
    input_data['rooms'] = rooms

    # One-hot encoding manually
    input_data[f'material_quality_{material}'] = 1
    input_data[f'city_{city}'] = 1
    input_data[f'design_type_{design}'] = 1

    # Convert to DataFrame
    df = pd.DataFrame([input_data])
    df = df[columns]

    # Prediction
    prediction = model.predict(df)[0]

    return f"Estimated Interior Cost: ₹{int(prediction):,}"


# Gradio UI
interface = gr.Interface(
    fn=predict_cost,
    inputs=[
        gr.Number(label="Area (sqft)"),
        gr.Number(label="Number of Rooms"),
        gr.Dropdown(["low", "medium", "high"], label="Material Quality"),
        gr.Dropdown(["Chennai", "Bangalore", "Hyderabad"], label="City"),
        gr.Dropdown(["modern", "classic", "minimalist"], label="Design Type")
    ],
    outputs="text",
    title="🏠 Interior Cost Predictor",
    description="""
---
Made by Godwin Samraj 😎
---
Enter details to estimate interior design cost using Machine Learning.

"""
)

# Launch app
if __name__ == "__main__":
    interface.launch()