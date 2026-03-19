# Greeting Application

A simple Flask web application that takes a user's name via POST request and displays a personalized greeting via GET request.

## Features
- User enters their name on the welcome page
- Name is submitted using a POST request
- User is redirected to a greeting page (GET request)
- Displays personalized greeting message

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Steps to Run

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd greeting-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://localhost:5000
   ```

## File Structure
```
greeting-app/
├── app.py                 # Main Flask application
├── templates/
│   ├── index.html        # Welcome page with form
│   └── greeting.html     # Greeting page
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## How It Works
1. User visits the home page (`/`)
2. User enters their name and clicks "Get Greeting"
3. Form submits via POST to `/submit`
4. Name is stored in session
5. User is redirected to `/greeting` (GET request)
6. Greeting page displays "Hello, [Name]!"

## Technologies Used
- Python 3
- Flask (Web Framework)
- HTML (Templates)
- Flask Sessions (Data Storage)

## Author
NSBM Green University Student

## License
This project is for educational purposes.
