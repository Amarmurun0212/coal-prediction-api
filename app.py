from fastapi import FastAPI
import joblib
import pandas as pd

# FastAPI програм эхлүүлнэ
app = FastAPI()

# Colab дээр сургаж хадгалсан моделио уншина
model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "Coal Prediction API ажиллаж байна."}

@app.post("/predict")
def predict(data: dict):

    # Ирсэн JSON-ийг DataFrame болгоно
    input_df = pd.DataFrame([{
        "Үйлдвэрлэсэн эрчим хүч (MWh)": data["Үйлдвэрлэсэн эрчим хүч (MWh)"],
        "Хэрэглэсэн ус (тонн)": data["Хэрэглэсэн ус (тонн)"],
        "Мазут хэрэглээ (тонн)": data["Мазут хэрэглээ (тонн)"],
        "Зуух залгасан тоо": data["Зуух залгасан тоо"],
        "Ажилд залгасан турбины тоо": data["Ажилд залгасан турбины тоо"],
        "Ажилд залгасан зуухны тоо": data["Ажилд залгасан зуухны тоо"],
        "Аваар саатлын тоо": data["Аваар саатлын тоо"],
        "Дулааны эрчим хүч (Gcal)": data["Дулааны эрчим хүч (Gcal)"],
        "Хүйтний улирал": data["Хүйтний улирал"]
    }])

    prediction = model.predict(input_df)

    return {
        "predicted_coal_tons": float(prediction[0])
    }