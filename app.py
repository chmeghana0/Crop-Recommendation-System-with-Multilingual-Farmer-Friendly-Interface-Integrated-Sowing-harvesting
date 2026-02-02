from flask import Flask, render_template, request, session, redirect, url_for
import numpy as np
import pickle

from language_handler import get_current_language, set_language
from languages import translations
from crop_names import crop_translations

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Load the model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('minmaxscaler.pkl', 'rb'))

# Crop calendar
crop_calendar = {
    "rice": {"sow": "June", "harvest": "October"},
    "wheat": {"sow": "November", "harvest": "April"},
    "maize": {"sow": "July", "harvest": "November"},
    "apple": {"sow": "January", "harvest": "September"},
    "banana": {"sow": "March", "harvest": "December"},
    "cotton": {"sow": "June", "harvest": "December"},
    "grapes": {"sow": "December", "harvest": "March"},
    "jute": {"sow": "March", "harvest": "July"},
    "mango": {"sow": "February", "harvest": "June"},
    "orange": {"sow": "July", "harvest": "December"},
    "pomegranate": {"sow": "February", "harvest": "August"},
    "papaya": {"sow": "March", "harvest": "October"},
    "muskmelon": {"sow": "January", "harvest": "April"},
    "watermelon": {"sow": "January", "harvest": "March"},
    "mungbean": {"sow": "June", "harvest": "October"},
    "blackgram": {"sow": "July", "harvest": "October"},
    "chickpea": {"sow": "October", "harvest": "March"},
    "kidneybeans": {"sow": "June", "harvest": "September"},
    "lentil": {"sow": "October", "harvest": "February"},
    "pigeonpeas": {"sow": "June", "harvest": "December"},
    "mothbeans": {"sow": "June", "harvest": "October"},
    "coffee": {"sow": "June", "harvest": "December"}
}

@app.route('/')
def home():
    lang = get_current_language()
    texts = {k: v[lang] for k, v in translations.items() if k != 'recommendation'}
    return render_template('index.html', texts=texts, lang=lang)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Inputs
        N = float(request.form['N'])
        P = float(request.form['P'])
        K = float(request.form['K'])
        temperature = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        ph = float(request.form['ph'])
        rainfall = float(request.form['rainfall'])

        # Scale and predict
        features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
        scaled = scaler.transform(features)
        prediction = model.predict(scaled)
        crop = prediction[0]

        lang = get_current_language()
        crop_name = crop_translations.get(crop, {}).get(lang, crop)

        # Calendar lookup
        calendar_info = crop_calendar.get(crop.lower(), {"sow": "N/A", "harvest": "N/A"})
        sow_en = calendar_info["sow"]
        harvest_en = calendar_info["harvest"]

        def translate_month(month, lang):
            months_en = translations["months"]["en"]
            if month in months_en:
                index = months_en.index(month)
                return translations["months"][lang][index]
            return month

        sow_month = translate_month(sow_en, lang)
        harvest_month = translate_month(harvest_en, lang)

        output_text = f"{translations['recommendation_text'][lang]} {crop_name}"
        texts = {k: v[lang] for k, v in translations.items() if k != 'recommendation'}

        return render_template('index.html',
                               output_text=output_text,
                               texts=texts,
                               lang=lang,
                               sow_month=sow_month,
                               harvest_month=harvest_month,
                               sow_label=translations["sowing_month"][lang],
                               harvest_label=translations["harvest_month"][lang],
                               crop=crop)

    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return f"Prediction Error: {str(e)}"

@app.route('/set_language', methods=['POST'])
def set_language_route():
    lang = request.form.get('language')
    set_language(lang)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
