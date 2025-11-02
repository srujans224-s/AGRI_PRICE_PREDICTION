from django.shortcuts import render
import joblib
import pandas as pd

def predict_price(request):
    if request.method == 'POST':
        try:
            # Get months ahead from form
            months = int(request.POST.get('months_ahead'))

            # Load model
            model = joblib.load('myapp/model.pkl')

            # Create future dataframe
            future = model.make_future_dataframe(periods=months, freq='M')

            # Generate forecast
            forecast = model.predict(future)

            # Get predicted value
            predicted_value = round(forecast['yhat'].iloc[-1], 2)

            # Render result to template
            return render(request, 'myapp/predict.html', {
                'prediction': predicted_value,
                'months': months
            })

        except Exception as e:
            return render(request, 'myapp/predict.html', {
                'error': str(e)
            })

    return render(request, 'myapp/predict.html')
