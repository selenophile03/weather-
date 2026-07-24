# Weather Tracker Python

A simple Python application that fetches live weather data from OpenWeatherMap and logs it into a local CSV file for historical tracking.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd weather-tracker-python
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API Key:**
   Create a `.env` file in the root directory and add your OpenWeatherMap API key:
   ```env
   WEATHER_API_KEY=your_api_key_here
   ```

5. **Run the script:**
   ```bash
   python weather_tracker.py
   ```
