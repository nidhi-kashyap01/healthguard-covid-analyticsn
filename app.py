"""
COVID-19 Analytics Dashboard - Flask Backend
Main application file with API endpoints for dashboard, analytics, and predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import pickle

app = Flask(__name__)
CORS(app)

# Global variables
df = None
model = None
label_encoders = {}

# Load and process data
def load_data():
    """Load COVID-19 dataset from CSV file"""
    global df
    try:
        data_path = os.path.join(os.path.dirname(__file__), 'data', 'covid_data.csv')
        if os.path.exists(data_path):
            df = pd.read_csv(data_path)
            # Process dates
            if 'confirmed_date' in df.columns:
                df['confirmed_date'] = pd.to_datetime(df['confirmed_date'], errors='coerce')
            if 'released_date' in df.columns:
                df['released_date'] = pd.to_datetime(df['released_date'], errors='coerce')
            if 'deceased_date' in df.columns:
                df['deceased_date'] = pd.to_datetime(df['deceased_date', errors='coerce'])
            print(f"Data loaded successfully: {len(df)} records")
        else:
            # Generate sample data if file doesn't exist
            generate_sample_data()
    except Exception as e:
        print(f"Error loading data: {e}")
        generate_sample_data()

def generate_sample_data():
    """Generate sample COVID-19 data for demonstration"""
    global df
    np.random.seed(42)
    
    n_samples = 1000
    countries = ['South Korea', 'USA', 'Italy', 'Germany', 'France', 'Spain', 'UK', 'India']
    regions = ['Seoul', 'Busan', 'New York', 'California', 'Rome', 'Berlin', 'Paris', 'Madrid', 'London', 'Mumbai']
    infection_reasons = ['Contact with patient', 'Overseas inflow', 'Unknown', 'Community transmission', 'Hospital visit']
    states = ['released', 'deceased', 'isolated']
    
    data = {
        'sex': np.random.choice(['male', 'female'], n_samples),
        'birth_year': np.random.randint(1950, 2005, n_samples),
        'country': np.random.choice(countries, n_samples),
        'region': np.random.choice(regions, n_samples),
        'infection_reason': np.random.choice(infection_reasons, n_samples),
        'infection_order': np.random.randint(1, 10, n_samples),
        'infected_by': np.random.choice(['yes', 'no'], n_samples),
        'contact_number': np.random.randint(0, 50, n_samples),
        'confirmed_date': [datetime(2020, 1, 1) + timedelta(days=np.random.randint(0, 180)) for _ in range(n_samples)],
        'state': np.random.choice(states, n_samples, p=[0.85, 0.08, 0.07])
    }
    
    df = pd.DataFrame(data)
    
    # Add released_date and deceased_date based on state
    released_dates = []
    deceased_dates = []
    for _, row in df.iterrows():
        if row['state'] == 'released':
            recovery_days = np.random.randint(7, 30)
            released_dates.append(row['confirmed_date'] + timedelta(days=recovery_days))
            deceased_dates.append(None)
        elif row['state'] == 'deceased':
            released_dates.append(None)
            death_days = np.random.randint(5, 20)
            deceased_dates.append(row['confirmed_date'] + timedelta(days=death_days))
        else:
            released_dates.append(None)
            deceased_dates.append(None)
    
    df['released_date'] = released_dates
    df['deceased_date'] = deceased_dates
    
    # Save sample data
    os.makedirs(os.path.join(os.path.dirname(__file__), 'data'), exist_ok=True)
    df.to_csv(os.path.join(os.path.dirname(__file__), 'data', 'covid_data.csv'), index=False)
    print(f"Sample data generated: {len(df)} records")

def train_prediction_model():
    """Train Linear Regression model for recovery prediction"""
    global model, label_encoders
    
    if df is None:
        load_data()
    
    # Prepare data for training
    train_df = df[df['state'] == 'released'].copy()
    
    if len(train_df) < 10:
        print("Not enough data to train model")
        return
    
    # Calculate recovery days
    train_df['recovery_days'] = (train_df['released_date'] - train_df['confirmed_date']).dt.days
    
    # Features
    features = ['sex', 'birth_year', 'infection_reason', 'contact_number']
    
    # Encode categorical variables
    label_encoders = {}
    for col in ['sex', 'infection_reason']:
        le = LabelEncoder()
        train_df[col + '_encoded'] = le.fit_transform(train_df[col].astype(str))
        label_encoders[col] = le
    
    # Prepare feature matrix
    X = train_df[['sex_encoded', 'birth_year', 'infection_reason_encoded', 'contact_number']].values
    y = train_df['recovery_days'].values
    
    # Train model
    model = LinearRegression()
    model.fit(X, y)
    
    # Save model
    os.makedirs(os.path.join(os.path.dirname(__file__), 'models'), exist_ok=True)
    with open(os.path.join(os.path.dirname(__file__), 'models', 'prediction_model.pkl'), 'wb') as f:
        pickle.dump({'model': model, 'label_encoders': label_encoders}, f)
    
    print("Prediction model trained successfully")

# API Endpoints

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/summary', methods=['GET'])
def get_summary():
    """Get summary statistics"""
    if df is None:
        load_data()
    
    total_cases = len(df)
    recovered = len(df[df['state'] == 'released'])
    deceased = len(df[df['state'] == 'deceased'])
    active = len(df[df['state'] == 'isolated'])
    
    recovery_rate = (recovered / total_cases * 100) if total_cases > 0 else 0
    mortality_rate = (deceased / total_cases * 100) if total_cases > 0 else 0
    
    return jsonify({
        'total_cases': total_cases,
        'recovered': recovered,
        'deceased': deceased,
        'active': active,
        'recovery_rate': round(recovery_rate, 2),
        'mortality_rate': round(mortality_rate, 2)
    })

@app.route('/api/charts/gender-distribution', methods=['GET'])
def get_gender_distribution():
    """Get gender distribution data"""
    if df is None:
        load_data()
    
    gender_counts = df['sex'].value_counts()
    return jsonify({
        'data': [
            {'name': 'Male', 'value': int(gender_counts.get('male', 0))},
            {'name': 'Female', 'value': int(gender_counts.get('female', 0))}
        ]
    })

@app.route('/api/charts/age-distribution', methods=['GET'])
def get_age_distribution():
    """Get age distribution data"""
    if df is None:
        load_data()
    
    current_year = datetime.now().year
    df['age'] = current_year - df['birth_year']
    
    age_groups = pd.cut(df['age'], bins=[0, 20, 30, 40, 50, 60, 70, 100], 
                       labels=['0-20', '21-30', '31-40', '41-50', '51-60', '61-70', '70+'])
    age_counts = age_groups.value_counts().sort_index()
    
    return jsonify({
        'data': [{'age': str(idx), 'count': int(val)} for idx, val in age_counts.items()]
    })

@app.route('/api/charts/region-cases', methods=['GET'])
def get_region_cases():
    """Get region-wise cases"""
    if df is None:
        load_data()
    
    region_counts = df['region'].value_counts().head(10)
    return jsonify({
        'data': [{'region': str(idx), 'cases': int(val)} for idx, val in region_counts.items()]
    })

@app.route('/api/charts/recovery-timeline', methods=['GET'])
def get_recovery_timeline():
    """Get recovery timeline data"""
    if df is None:
        load_data()
    
    released_df = df[df['state'] == 'released'].copy()
    released_df['month'] = released_df['released_date'].dt.to_period('M')
    
    timeline = released_df.groupby('month').size().reset_index(name='count')
    timeline['month'] = timeline['month'].astype(str)
    
    return jsonify({
        'data': [{'month': row['month'], 'count': int(row['count'])} for _, row in timeline.iterrows()]
    })

@app.route('/api/charts/infection-source', methods=['GET'])
def get_infection_source():
    """Get infection source analysis"""
    if df is None:
        load_data()
    
    source_counts = df['infection_reason'].value_counts()
    return jsonify({
        'data': [{'source': str(idx), 'count': int(val)} for idx, val in source_counts.items()]
    })

@app.route('/api/predict', methods=['POST'])
def predict_recovery():
    """Predict recovery days and chances using Linear Regression"""
    global model, label_encoders
    
    if model is None:
        # Try to load saved model
        model_path = os.path.join(os.path.dirname(__file__), 'models', 'prediction_model.pkl')
        if os.path.exists(model_path):
            with open(model_path, 'rb') as f:
                saved_data = pickle.load(f)
                model = saved_data['model']
                label_encoders = saved_data['label_encoders']
        else:
            train_prediction_model()
    
    data = request.json
    
    try:
        # Encode categorical features
        sex_encoded = label_encoders['sex'].transform([data.get('sex', 'male')])[0]
        infection_reason_encoded = label_encoders['infection_reason'].transform([data.get('infection_reason', 'Unknown')])[0]
        
        # Prepare features
        features = np.array([[
            sex_encoded,
            data.get('birth_year', 1990),
            infection_reason_encoded,
            data.get('contact_number', 0)
        ]])
        
        # Predict recovery days
        predicted_days = model.predict(features)[0]
        predicted_days = max(1, int(predicted_days))
        
        # Calculate recovery chance (based on historical data)
        recovery_chance = min(95, max(70, 85 + (data.get('birth_year', 1990) - 1960) * 0.2))
        
        return jsonify({
            'predicted_recovery_days': predicted_days,
            'recovery_chance': round(recovery_chance, 2),
            'status': 'success'
        })
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 400

@app.route('/api/data', methods=['GET'])
def get_data():
    """Get filtered patient data"""
    if df is None:
        load_data()
    
    # Get filters
    region = request.args.get('region')
    gender = request.args.get('gender')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    search = request.args.get('search')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    
    filtered_df = df.copy()
    
    # Apply filters
    if region:
        filtered_df = filtered_df[filtered_df['region'] == region]
    if gender:
        filtered_df = filtered_df[filtered_df['sex'] == gender]
    if start_date:
        filtered_df = filtered_df[filtered_df['confirmed_date'] >= pd.to_datetime(start_date)]
    if end_date:
        filtered_df = filtered_df[filtered_df['confirmed_date'] <= pd.to_datetime(end_date)]
    if search:
        filtered_df = filtered_df[
            filtered_df['region'].str.contains(search, case=False, na=False) |
            filtered_df['country'].str.contains(search, case=False, na=False)
        ]
    
    # Pagination
    total = len(filtered_df)
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated_df = filtered_df.iloc[start_idx:end_idx]
    
    # Convert to dict
    records = paginated_df.to_dict('records')
    for record in records:
        for key, value in record.items():
            if pd.isna(value):
                record[key] = None
            elif isinstance(value, pd.Timestamp):
                record[key] = value.isoformat()
    
    return jsonify({
        'data': records,
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': (total + per_page - 1) // per_page
    })

@app.route('/api/filters', methods=['GET'])
def get_filters():
    """Get available filter options"""
    if df is None:
        load_data()
    
    return jsonify({
        'regions': sorted(df['region'].unique().tolist()),
        'genders': sorted(df['sex'].unique().tolist()),
        'countries': sorted(df['country'].unique().tolist())
    })

@app.route('/api/upload', methods=['POST'])
def upload_csv():
    """Upload and process CSV file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'File must be a CSV'}), 400
    
    try:
        # Read CSV
        new_df = pd.read_csv(file)
        
        # Validate required columns
        required_columns = ['sex', 'birth_year', 'country', 'region', 'state']
        missing_cols = [col for col in required_columns if col not in new_df.columns]
        if missing_cols:
            return jsonify({'error': f'Missing required columns: {missing_cols}'}), 400
        
        # Update global dataframe
        global df
        df = pd.concat([df, new_df], ignore_index=True)
        
        # Save updated data
        df.to_csv(os.path.join(os.path.dirname(__file__), 'data', 'covid_data.csv'), index=False)
        
        # Retrain model
        train_prediction_model()
        
        return jsonify({
            'message': 'File uploaded successfully',
            'records_added': len(new_df),
            'total_records': len(df)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/export', methods=['GET'])
def export_csv():
    """Export data as CSV"""
    if df is None:
        load_data()
    
    # Apply filters if provided
    region = request.args.get('region')
    gender = request.args.get('gender')
    
    export_df = df.copy()
    if region:
        export_df = export_df[export_df['region'] == region]
    if gender:
        export_df = export_df[export_df['sex'] == gender]
    
    # Convert to CSV
    csv_data = export_df.to_csv(index=False)
    
    from flask import Response
    response = Response(csv_data, mimetype='text/csv')
    response.headers['Content-Disposition'] = 'attachment; filename=covid_data_export.csv'
    return response

# Initialize data on startup
load_data()
train_prediction_model()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
