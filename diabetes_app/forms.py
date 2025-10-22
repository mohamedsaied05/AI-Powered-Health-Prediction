from django import forms

class InputForm(forms.Form):
    Pregnancies = forms.FloatField(label="Number of Pregnancies", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    Glucose = forms.FloatField(label="Glucose Level", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    BloodPressure = forms.FloatField(label="Blood Pressure", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    SkinThickness = forms.FloatField(label="Skin Thickness", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    Insulin = forms.FloatField(label="Insulin Level", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    BMI = forms.FloatField(label="BMI", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    DiabetesPedigreeFunction = forms.FloatField(label="Diabetes Pedigree Function", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    Age = forms.FloatField(label="Age", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    ModelChoice = forms.ChoiceField(
        choices=[
            ('model_1', 'Random Forest'),
            ('model_2', 'Gradient Boosting'),
            ('model_3', 'SVC'),
        ],
        label="Select Model",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
