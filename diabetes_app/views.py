from pathlib import Path
from django.shortcuts import render
import joblib
from .forms import InputForm

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / 'diabetes_app' / 'saved_models'

logistic_model = joblib.load(MODEL_DIR / 'model_1.pkl')
svc_model = joblib.load(MODEL_DIR / 'model_2.pkl')
rf_model = joblib.load(MODEL_DIR / 'model_3.pkl')
gb_model = joblib.load(MODEL_DIR / 'model_4.pkl')


def predict(request):
    result = None
    if request.method == 'POST':
        form = InputForm(request.POST)
        if form.is_valid():
            data = [
                form.cleaned_data['Pregnancies'],
                form.cleaned_data['Glucose'],
                form.cleaned_data['BloodPressure'],
                form.cleaned_data['SkinThickness'],
                form.cleaned_data['Insulin'],
                form.cleaned_data['BMI'],
                form.cleaned_data['DiabetesPedigreeFunction'],
                form.cleaned_data['Age']
            ]
            model_name = form.cleaned_data['ModelChoice']
            if model_name == 'model_1':
                prediction = rf_model.predict([data])[0]
            elif model_name == 'model_2':
                prediction = gb_model.predict([data])[0]
            else:
                prediction = svc_model.predict([data])[0]

            result = "Diabetic" if prediction == 1 else "Not-Diabetic"

            form = InputForm()

    else:
        form = InputForm()

    return render(request, 'diabetes_app/home.html', {'form': form, 'result': result})
