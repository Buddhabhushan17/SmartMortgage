# SmartMortgage - AI-Driven Loan Eligibility Prediction

## Overview
SmartMortgage is a professional FinTech web application that predicts loan eligibility using Flask and machine learning. The application features a polished 3-page form workflow inspired by LendingClub and Credit Karma, with a trained ML model (Random Forest) that analyzes financial inputs to predict loan approval likelihood with 96% accuracy. All currency values are displayed in Indian Rupees (₹).



## Project Architecture

### Technology Stack
- **Backend**: Flask (Python 3.11)
- **ML Model**: Scikit-learn Random Forest Classifier
- **Data Processing**: Pandas, NumPy
- **Model Persistence**: Joblib
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Inter font family, responsive card-based layout

### Directory Structure
```
.
├── app.py                      # Flask application with API endpoints
├── train_model.py              # ML model training script
├── loan_model.pkl              # Trained Random Forest model
├── employment_encoder.pkl      # Label encoder for employment types
├── templates/
│   ├── page1.html             # Personal Information (income, employment)
│   ├── page2.html             # Financial Details (loan, property, credit)
│   ├── page3.html             # Review & Submit
│   └── results.html           # Prediction results display
└── static/
    ├── style.css              # Professional FinTech styling
    └── script.js              # Client-side form handling
```

### Key Features
1. **Three-Page Interactive Form**
   - Page 1: Personal Info (annual income, employment type)
   - Page 2: Financial Details (loan amount, property value, credit score)
   - Page 3: Review & Submit (data verification)

2. **Machine Learning Model**
   - Random Forest Classifier trained on 5,000 loan applications
   - 96% prediction accuracy
   - Features: income, loan amount, property value, employment type, credit score
   - Considers loan-to-income and loan-to-value ratios

3. **Professional Results Page**
   - Clear "Eligible" or "Not Eligible" status
   - Confidence score percentage
   - Application summary with all submitted details
   - Personalized next steps and recommendations

4. **Design System**
   - Primary: #1E3A8A (trust blue)
   - Success: #10B981 (approval green)
   - Rejection: #EF4444 (warning red)
   - Background: #F8FAFC (clean white)
   - Professional card-based layout with subtle shadows
   - Mobile-responsive design

### API Endpoints
- `GET /` - Landing page (redirects to page 1)
- `GET /page1` - Personal information form
- `GET /page2` - Financial details form
- `GET /page3` - Review and submit page
- `GET /results` - Prediction results display
- `POST /api/save-page1` - Save personal info to session
- `POST /api/save-page2` - Save financial details to session
- `GET /api/get-session-data` - Retrieve all session data
- `POST /api/predict` - Generate loan eligibility prediction

### Model Details
- **Algorithm**: Random Forest Classifier
- **Training Data**: 5,000 synthetic loan applications
- **Approval Rate**: 42.2% approved, 57.8% rejected
- **Accuracy**: 96% on test set
- **Input Features**:
  - Applicant Income (₹2,00,000 - ₹2,00,00,000)
  - Loan Amount (₹5,00,000 - ₹5,00,00,000)
  - Property Value (₹10,00,000 - ₹10,00,00,000)
  - Employment Type (Salaried, Self-Employed, Business, Freelancer)
  - Credit Score (300-850 FICO range)

## User Preferences
- Professional, trustworthy FinTech design aesthetic
- Clean, card-based UI with clear progress indicators
- Mobile-responsive layout
- Emphasis on data security messaging

## Running the Application
The Flask application runs on port 5000 and is configured in the workflow. Access the application through the Replit webview to start the loan eligibility assessment process.

## Security
- **Session Management**: Session-based data storage using Flask sessions
- **Environment Variables**: Configure SESSION_SECRET environment variable for production deployment
  - Current setup uses a development secret key
  - **IMPORTANT**: Set SESSION_SECRET in Replit Secrets before external deployment
- **Input Validation**: 
  - Client-side HTML5 form validation
  - Server-side validation with range checks for all numeric inputs
  - Employment type whitelist validation
  - Proper JSON parsing with error handling
- **Data Privacy**: No persistent storage of user data (demo purposes only)
- **Error Handling**: Structured error responses with appropriate HTTP status codes
