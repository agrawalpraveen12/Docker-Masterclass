# YT-MLOPS-Docker-Masterclass

A modernized Flask application demonstrating Docker containerization best practices.

## Features
- **Modern UI**: Clean, responsive design with a premium feel.
- **Optimized Dockerfile**: Multi-stage style builds (focused on layer caching) and modern Python base image.
- **Clean Project Structure**: Separated HTML templates and source code.
- **Best Practices**: Included `.dockerignore` and environment variable management.

## Prerequisites
- Docker installed on your machine.
- Python 3.11+ (if running locally).

## How to Build and Run with Docker

1. **Build the Docker Image**:
   ```bash
   docker build -t flask-masterclass .
   ```

2. **Run the Container**:
   ```bash
   docker run -p 5000:5000 flask-masterclass
   ```

3. **Access the App**:
   Open your browser and go to `http://localhost:5000`.

## How to Push to Docker Hub

To push your image to Docker Hub (replace `praveenaggrawal12` with your actual username if different):

1. **Login to Docker Hub**:
   ```bash
   docker login
   ```

2. **Tag the Image**:
   ```bash
   docker tag flask-masterclass praveenaggrawal12/flask-masterclass:latest
   ```

3. **Push the Image**:
   ```bash
   docker push praveenaggrawal12/flask-masterclass:latest
   ```

## Local Development

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the App**:
   ```bash
   python app.py
   ```

## Project Structure
- `app.py`: Main Flask application entry point.
- `templates/`: HTML templates for the UI.
- `dockerfile`: Optimized Docker configuration.
- `.dockerignore`: Files excluded from the Docker build context.
- `requirements.txt`: Python dependencies.
f a project demo.
