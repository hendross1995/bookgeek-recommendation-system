#!/usr/bin/env bash
# Exit on error
set -o errexit

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Populate books
python populate_books.py

# Create demo users
python create_demo_users.py

# Calculate similarities
python manage.py shell << EOF
from books.recommender import BookRecommender
recommender = BookRecommender()
recommender.calculate_similarities()
EOF

# Collect static files
python manage.py collectstatic --no-input
