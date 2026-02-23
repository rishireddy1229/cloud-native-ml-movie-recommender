# 🎬 Movie Recommender System

## Overview
A content-based movie recommendation system built using Machine Learning and deployed with Streamlit. The system recommends similar movies based on cosine similarity.

## Architecture
- Content-based filtering
- Cosine similarity matrix
- TMDB API for poster fetching
- Streamlit for UI rendering

## Tech Stack
- Python
- Pandas
- Scikit-learn
- Streamlit
- TMDB API

## Key Features
- Movie selection via dropdown
- Top 5 similar movie recommendations
- Live movie posters from TMDB
- Dark Netflix-style UI

## Results
- Generates top 5 recommendations instantly
- Precomputed similarity matrix for fast lookup

## How to Run Locally

1. Clone repository
2. Create virtual environment:

   python -m venv venv
   venv\Scripts\activate

3. Install dependencies:

   pip install -r requirements.txt

4. Run:

  python -m streamlit run app/app.py
  
5. output:

![alt text](image.png)

## Deployment
Ready for deployment on:
- Streamlit Cloud
- Docker
- AWS EC2
- Heroku