from django.shortcuts import render
from pathlib import Path
import joblib
from .forms import InputForm

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / 'heart_app' / 'saved_models'

DecisionTree_model = joblib.load(MODEL_DIR / 'model_3.pkl')

def preprocess_input(data):
    mapping = {
        'Sex': {'M':1, 'F':0},
        'ChestPainType': {'ATA':1, 'NAP':2, 'ASY':3},
        'FastingBS': {'0':0, '1':1},
        'RestingECG': {'Normal':0, 'ST':1},
        'ExerciseAngina': {'N':0, 'Y':1},
        'ST_Slope': {'Up':1, 'Flat':2, 'Down':3}
    }
    data[1] = mapping['Sex'][data[1]]
    data[2] = mapping['ChestPainType'][data[2]]
    data[5] = mapping['FastingBS'][data[5]]
    data[6] = mapping['RestingECG'][data[6]]
    data[8] = mapping['ExerciseAngina'][data[8]]
    data[10] = mapping['ST_Slope'][data[10]]
    data = [float(x) for x in data]
    return data

def predict(request):
    result = None
    if request.method == 'POST':
        form = InputForm(request.POST)
        if form.is_valid():
            data = [
                form.cleaned_data['Age'],
                form.cleaned_data['Sex'],
                form.cleaned_data['ChestPainType'],
                form.cleaned_data['RestingBP'],
                form.cleaned_data['Cholesterol'],
                form.cleaned_data['FastingBS'],
                form.cleaned_data['RestingECG'],
                form.cleaned_data['MaxHR'],
                form.cleaned_data['ExerciseAngina'],
                form.cleaned_data['Oldpeak'],
                form.cleaned_data['ST_Slope']
            ]
            data = preprocess_input(data)
            model_name = form.cleaned_data['ModelChoice']

            if model_name == 'Decision Tree':
                prediction = DecisionTree_model.predict([data])[0]


            result = "Likely to have heart disease" if prediction == 1 else "Unlikely to have heart disease"

            form = InputForm()
    else:
        form = InputForm()

    return render(request, 'heart_app/home.html', {'form': form, 'result': result})
