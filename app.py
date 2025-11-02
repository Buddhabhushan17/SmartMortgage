from flask import Flask, render_template, request, jsonify, session
import joblib
import numpy as np
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')

model = joblib.load('loan_model.pkl')
employment_encoder = joblib.load('employment_encoder.pkl')

@app.route('/')
def index():
    session.clear()
    return render_template('page1.html')

@app.route('/page1')
def page1():
    return render_template('page1.html')

@app.route('/page2')
def page2():
    return render_template('page2.html')

@app.route('/page3')
def page3():
    return render_template('page3.html')

@app.route('/api/save-page1', methods=['POST'])
def save_page1():
    try:
        data = request.get_json(force=False, silent=True)
        if data is None:
            return jsonify({'success': False, 'message': 'Invalid JSON data'}), 400
        
        applicant_income = float(data.get('applicant_income', 0))
        employment_type = data.get('employment_type', '')
        
        if applicant_income < 100000 or applicant_income > 20000000:
            return jsonify({'success': False, 'message': 'Income must be between ₹1,00,000 and ₹2,00,00,000'}), 400
        
        valid_employment_types = ['Salaried', 'Self-Employed', 'Business', 'Freelancer']
        if employment_type not in valid_employment_types:
            return jsonify({'success': False, 'message': 'Invalid employment type'}), 400
        
        session['applicant_income'] = applicant_income
        session['employment_type'] = employment_type
        return jsonify({'success': True, 'message': 'Data saved successfully'})
    except (ValueError, TypeError) as e:
        return jsonify({'success': False, 'message': 'Invalid data format'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/save-page2', methods=['POST'])
def save_page2():
    try:
        data = request.get_json(force=False, silent=True)
        if data is None:
            return jsonify({'success': False, 'message': 'Invalid JSON data'}), 400
        
        loan_amount = float(data.get('loan_amount', 0))
        property_value = float(data.get('property_value', 0))
        credit_score = int(data.get('credit_score', 0))
        
        if loan_amount < 500000 or loan_amount > 100000000:
            return jsonify({'success': False, 'message': 'Loan amount must be between ₹5,00,000 and ₹10,00,00,000'}), 400
        
        if property_value < 1000000 or property_value > 500000000:
            return jsonify({'success': False, 'message': 'Property value must be between ₹10,00,000 and ₹50,00,00,000'}), 400
        
        if credit_score < 300 or credit_score > 850:
            return jsonify({'success': False, 'message': 'Credit score must be between 300 and 850'}), 400
        
        session['loan_amount'] = loan_amount
        session['property_value'] = property_value
        session['credit_score'] = credit_score
        return jsonify({'success': True, 'message': 'Data saved successfully'})
    except (ValueError, TypeError) as e:
        return jsonify({'success': False, 'message': 'Invalid data format'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/get-session-data', methods=['GET'])
def get_session_data():
    data = {
        'applicant_income': session.get('applicant_income'),
        'employment_type': session.get('employment_type'),
        'loan_amount': session.get('loan_amount'),
        'property_value': session.get('property_value'),
        'credit_score': session.get('credit_score')
    }
    return jsonify(data)

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        applicant_income = session.get('applicant_income')
        employment_type = session.get('employment_type')
        loan_amount = session.get('loan_amount')
        property_value = session.get('property_value')
        credit_score = session.get('credit_score')
        
        if not all([applicant_income, employment_type, loan_amount, property_value, credit_score]):
            return jsonify({'success': False, 'message': 'Missing required data'}), 400
        
        employment_type_encoded = employment_encoder.transform([employment_type])[0]
        
        features = np.array([[
            applicant_income,
            loan_amount,
            property_value,
            employment_type_encoded,
            credit_score
        ]])
        
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        confidence = probability[prediction] * 100
        
        result = {
            'success': True,
            'eligible': bool(prediction),
            'confidence': round(confidence, 2),
            'applicant_income': applicant_income,
            'employment_type': employment_type,
            'loan_amount': loan_amount,
            'property_value': property_value,
            'credit_score': credit_score
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/results')
def results():
    return render_template('results.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
