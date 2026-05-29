# COVID-19 Analytics Dashboard

A professional full-stack COVID-19 analytics dashboard with AI-powered predictions, real-time monitoring, and comprehensive data visualization.

## Features

- **Real-time Dashboard**: Track total cases, recoveries, deaths, and active cases with animated metrics
- **Interactive Analytics**: Visualize data with charts (Gender Distribution, Age Distribution, Region-wise Cases, Recovery Timeline, Infection Source)
- **AI Predictions**: Linear Regression model to predict recovery days and chances
- **Data Management**: CSV upload/export functionality with advanced filtering
- **Modern UI**: Glassmorphism design with dark theme, smooth animations, and responsive layout
- **Patient Tracking**: Searchable data table with region, gender, and date filters

## Tech Stack

### Frontend
- **React.js** - Modern UI library
- **Tailwind CSS** - Utility-first CSS framework
- **Recharts** - Data visualization library
- **Framer Motion** - Animation library
- **Lucide React** - Icon library
- **Axios** - HTTP client

### Backend
- **Python Flask** - Web framework
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning library
- **Flask-CORS** - Cross-origin resource sharing

## Project Structure

```
covid-19-analytics-dashboard/
├── backend/
│   ├── app.py                 # Flask application with API endpoints
│   ├── requirements.txt       # Python dependencies
│   ├── data/
│   │   └── covid_data.csv    # Sample COVID-19 dataset
│   └── models/
│       └── prediction_model.pkl # Trained ML model
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── Layout.jsx
│   │   │   ├── DataTable.jsx
│   │   │   └── CSVUpload.jsx
│   │   ├── pages/            # Page components
│   │   │   ├── Landing.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Analytics.jsx
│   │   │   ├── Prediction.jsx
│   │   │   └── About.jsx
│   │   ├── contexts/         # React contexts
│   │   │   └── SidebarContext.jsx
│   │   ├── hooks/            # Custom hooks
│   │   │   └── useApi.js
│   │   ├── services/         # API services
│   │   │   └── api.js
│   │   ├── utils/            # Utility functions
│   │   ├── App.jsx           # Main App component
│   │   ├── main.jsx          # Entry point
│   │   └── index.css         # Global styles
│   ├── public/               # Static assets
│   ├── index.html            # HTML template
│   ├── package.json          # Node dependencies
│   ├── vite.config.js        # Vite configuration
│   ├── tailwind.config.js    # Tailwind configuration
│   └── postcss.config.js     # PostCSS configuration
└── README.md                 # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- macOS/Linux:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the Flask application:
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will start on `http://localhost:3000`

## Usage

### Accessing the Application

1. Open your browser and navigate to `http://localhost:3000`
2. You'll see the Landing Page with an overview of the dashboard
3. Click "Get Started" to access the Dashboard

### Dashboard Features

**Landing Page**
- Animated hero section with feature highlights
- Statistics overview
- Call-to-action buttons

**Dashboard**
- Real-time metrics (Total Cases, Recovered, Deceased, Active)
- Recovery Rate and Mortality Rate
- Key insights cards
- Recent activity feed
- Patient data table with search and filters

**Analytics**
- Gender Distribution Pie Chart
- Age Distribution Bar Graph
- Region-wise Cases Chart
- Recovery Timeline Line Chart
- Infection Source Analysis

**Prediction**
- AI-powered recovery prediction form
- Input patient details (gender, birth year, infection reason, contact number)
- Get predicted recovery days and recovery chance
- Risk assessment based on prediction

**About**
- Project information
- Technology stack details
- Feature descriptions

### CSV Upload

1. Navigate to the Dashboard
2. Click the "Upload CSV" button in the sidebar
3. Select a CSV file with the required columns
4. Click "Upload CSV" to import the data

**Required CSV Columns:**
- sex
- birth_year
- country
- region
- infection_reason
- infection_order
- infected_by
- contact_number
- confirmed_date
- released_date
- deceased_date
- state

### Data Export

1. Apply any desired filters in the data table
2. Click the "Export" button
3. The filtered data will be downloaded as a CSV file

## API Endpoints

### Summary Statistics
- `GET /api/summary` - Get overall statistics

### Charts Data
- `GET /api/charts/gender-distribution` - Gender distribution data
- `GET /api/charts/age-distribution` - Age distribution data
- `GET /api/charts/region-cases` - Region-wise cases
- `GET /api/charts/recovery-timeline` - Recovery timeline
- `GET /api/charts/infection-source` - Infection source analysis

### Prediction
- `POST /api/predict` - Predict recovery days and chances

### Data Management
- `GET /api/data` - Get filtered patient data with pagination
- `GET /api/filters` - Get available filter options
- `POST /api/upload` - Upload CSV file
- `GET /api/export` - Export data as CSV

### Health Check
- `GET /api/health` - Check API health status

## Configuration

### Backend Configuration

The Flask app runs on port 5000 by default. To change the port, modify the last line in `backend/app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Frontend Configuration

The frontend uses Vite and runs on port 3000 by default. To change the port, modify `frontend/vite.config.js`:

```javascript
server: {
  port: 3000,
  proxy: {
    '/api': {
      target: 'http://localhost:5000',
      changeOrigin: true
    }
  }
}
```

## Development

### Adding New Features

1. **Backend**: Add new endpoints in `backend/app.py`
2. **Frontend**: Create new components in `frontend/src/components/` or pages in `frontend/src/pages/`
3. **API Integration**: Add new API functions in `frontend/src/services/api.js`
4. **Hooks**: Create custom hooks in `frontend/src/hooks/` for reusable logic

### Styling

The project uses Tailwind CSS with custom configurations defined in `frontend/tailwind.config.js`. Custom utility classes are defined in `frontend/src/index.css`.

## Troubleshooting

### Backend Issues

**Module not found error:**
```bash
pip install -r requirements.txt
```

**CORS errors:**
- Ensure Flask-CORS is installed and properly configured in `app.py`

### Frontend Issues

**Dependencies not installing:**
```bash
npm cache clean --force
npm install
```

**Tailwind CSS not working:**
- Ensure PostCSS is properly configured
- Check that `tailwind.config.js` is in the correct location

**API connection errors:**
- Ensure the backend is running on port 5000
- Check the proxy configuration in `vite.config.js`

## Performance Optimization

- The dashboard uses lazy loading for charts
- Data is paginated to improve performance
- Images and assets are optimized
- API responses are cached where appropriate

## Security Considerations

- Input validation on all API endpoints
- File upload validation (CSV only, size limits)
- CORS configuration for cross-origin requests
- Error handling without exposing sensitive information

## License

This project is for educational and demonstration purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the project repository.

---

Built with ❤️ using React, Flask, and modern web technologies.

# HeealthGuard COVID Analytics

## Live Demo
https://health-portal-secure--hellowxrld01.replit.app/login