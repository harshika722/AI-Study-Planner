# AI Study Planner

AI Study Planner is a smart study scheduling application built using Streamlit.  
It generates a personalized study plan based on subject difficulty, past performance, and available study time.

## Features

- AI-based weight calculation
- Difficulty and past score analysis
- Smart hour distribution per subject
- Daily study hour control
- Automatic schedule generation
- Clean tabular schedule output

## Tech Stack

- Python
- Streamlit
- Pandas
- Matplotlib

## How It Works

Weight Formula:

Weight = Difficulty × (100 − PastScore)

Subjects with higher difficulty and lower past scores get more study hours.

## How to Run Locally

1. Install dependencies:
   pip install -r requirements.txt

2. Run the app:
   streamlit run app.py

## Project Structure

AIstudyplanner/
│── app.py  
│── requirements.txt  
│── README.md  
│── .gitignore  

## Author

Harshika tyagi