from django.shortcuts import get_object_or_404, render,redirect
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error
from scipy import stats
from django.contrib import messages
from vehicle.models import UserRegistrationModel
from vehicle.forms import UserRegistrationForm
import os
from django.conf import settings

def adminlogin(request):
    if request.method == 'POST':
        loginid = request.POST['loginid']
        password = request.POST['pswd']
        
        if loginid=='admin' and password == 'admin':
            return render(request, 'admins/adminbase.html')
        else:
            return render(request, 'AdminLogin.html')
    return render(request, 'AdminLogin.html') 
          

def index(request):
    return render(request, 'index.html')

def adminhome(request):
    return render(request,'admins/AdminHome.html')

def userhome(request):
    return render(request,'userhome.html')

from django.shortcuts import render
from django.contrib import messages
from .forms import UserRegistrationForm

def userregistration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()  # Reinitialize form after successful save
        else:
            messages.error(request, 'Invalid form submission. Please check the details.')
            print("Invalid form")
    else:
        form = UserRegistrationForm()

    return render(request, 'UserRegistrations.html', {'form': form})

def viewregisterusers(request):
    data=UserRegistrationModel.objects.all()
    return render(request, 'admins/viewregisterusers.html', {'data':data})

def datasetview(request):
    import pandas as pd 
    df=pd.read_csv(r'media\co2_Emissions.csv',nrows=100)
    df = df.dropna()
    df = df.to_html()
    return render(request, 'datasetview.html', {'df':df})

def active(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        status = 'activated'
        print("PID = ", id, status)
        UserRegistrationModel.objects.filter(id=id).update(status=status)
        data = UserRegistrationModel.objects.all()
        return render(request,'admins/viewregisterusers.html',{'data':data})



def userlogin(request):
    return render(request, 'UserLogin.html')


# Global variable for the model
model_l = None
file_path= os.path.join(settings.MEDIA_ROOT, 'co2_emission.csv')
def load_and_preprocess_data(file_path):
    """Load the dataset and perform initial preprocessing."""
    df = pd.read_csv(file_path)
    df.drop_duplicates(inplace=True)
    df.reset_index(drop=True, inplace=True)
    df = df[['Engine Size(L)', 'Cylinders', 'Fuel Consumption Comb (L/100 km)', 'CO2 Emissions(g/km)']]
    return df

def remove_outliers(df, threshold=1.9):
    """Remove outliers using Z-score method."""
    z = np.abs(stats.zscore(df))
    return df[(z < threshold).all(axis=1)]

def normalize_features(X):
    """Normalize feature data."""
    return (X - np.min(X)) / (np.max(X) - np.min(X))

def train_model():
    file_path = r'D:\Chrome Downloads\83. Prediction of Vehicle Carbon Emission using m.l\Prediction of Vehicle Carbon Emission using m.l\CODE\media\co2_Emissions.csv'
    print(file_path)
    df = load_and_preprocess_data(file_path)
    
    # Remove outliers
    df_new = remove_outliers(df)

    # Splitting the data into features and target
    X = df_new[['Engine Size(L)', 'Cylinders', 'Fuel Consumption Comb (L/100 km)']].astype(np.float32)
    y = df_new["CO2 Emissions(g/km)"].astype(np.float32)

    # Normalize
    X = normalize_features(X)
    print(X)

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(X_train)
    print(X_test)

    # Train the model
    model_l = LinearRegression().fit(X_train, y_train)

    # Evaluate the model
    train_rmse = np.sqrt(mean_squared_error(y_train, model_l.predict(X_train)))
    test_rmse = np.sqrt(mean_squared_error(y_test, model_l.predict(X_test)))
    r2_train = model_l.score(X_train, y_train)
    lin_r2_score = cross_val_score(model_l, X_train, y_train, cv=10, scoring="r2").mean()

    return {
        'train_rmse': train_rmse,
        'test_rmse': test_rmse,
        'r2_train': r2_train,
        'lin_r2_score': lin_r2_score,
    }

def training_view(request):
    """View to handle training model."""
    training_metrics = None
    error_message = None

    if request.method == 'POST':
        try:
            training_metrics = train_model()
        except Exception as e:
            error_message = str(e)

    return render(request, 'training.html', {
        'training_metrics': training_metrics,
        'error_message': error_message,
    })

def predict(request):
    """View to handle predictions based on user input."""
    output = None  # Initialize output at the beginning
    
    if request.method == 'POST':
        # Retrieve form data
        EngineSize = request.POST.get('engine_size')
        Cylinders = request.POST.get('cylinders')
        # FuelConsumptionCity = request.POST.get('city_consumption')
        # FuelConsumptionHWY = request.POST.get('hwy_consumption')
        FuelConsumptionComb = request.POST.get('comb_consumption')

        # Prepare the input data list
        input_data = [EngineSize, Cylinders, FuelConsumptionComb]
        print(input_data)

        # Check if any required fields are missing
        if not all(input_data):  # If any field is missing
            messages.error(request, 'Please check the required fields.')
        else:
            # Convert the input data to a DataFrame with the correct feature names
            dfid = pd.DataFrame([input_data], columns=['Engine Size(L)', 'Cylinders','Fuel Consumption Comb (L/100 km)'])

            file_path = r'D:\Chrome Downloads\83. Prediction of Vehicle Carbon Emission using m.l\Prediction of Vehicle Carbon Emission using m.l\CODE\media\co2_Emissions.csv'
            print(file_path)
            df = load_and_preprocess_data(file_path)
            
            # Remove outliers
            df_new = remove_outliers(df)

            # Splitting the data into features and target
            X = df_new[['Engine Size(L)', 'Cylinders', 'Fuel Consumption Comb (L/100 km)']].astype(np.float32)
            y = df_new["CO2 Emissions(g/km)"].astype(np.float32)

            # Normalize
            X = normalize_features(X)
            print(X)

            # Train-test split
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            print(X_train)
            print(X_test)

            # Train the model
            model_l = LinearRegression().fit(X_train, y_train)
            # Perform model prediction
            try:
                output = model_l.predict(dfid)
                print(output)
            except Exception as e:
                messages.error(request, f'Error during prediction: {str(e)}')

    return render(request, 'prediction.html', {'op': output})


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def user_login(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        
        # Check if the user exists using Django's `authenticate` method
        user = authenticate(request, username=loginid, password=pswd)
        
        if user is not None:
            # If the user is valid, log them in and redirect to another page
            login(request, user)
            return redirect('dashboard')  # Redirect to the next page (change 'dashboard' to the actual URL name)
        else:
            # If login fails, send an error message
            messages.error(request, "Invalid login ID or password.")
    
    return render(request, 'login.html')

def dashboard_view(request):
    return render(request, 'dashboard.html')  # Make sure to create 'dashboard.html'


# def basehome(request):
#     return render(request, 'basehome.html')