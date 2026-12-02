# Diabetes Prediction API

A simple learning project created to understand **FastAPI and Docker** by building a basic API that uses a Machine Learning model.

## What I Learned

- Creating REST APIs using FastAPI.
- Handling GET and POST requests.
- Using Pydantic for data validation.
- Working with request bodies and response models.
- Connecting a Machine Learning model with an API.
- Running a FastAPI application using Uvicorn.
- Creating Docker images and containers.
- Using Docker to run the application in an isolated environment.
- Pushing project code to GitHub.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Scikit-learn
- Pandas
- Docker
- Uvicorn
- Git & GitHub

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Itsshraddha/Diabetes_Prediction_API.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app:app --reload
```

Open API documentation:

http://127.0.0.1:8000/docs

## Run Using Docker

Build the Docker image:

```bash
docker build -t diabetes-api .
```

Run the container:

```bash
docker run -d --name diabetes-container -p 8000:8000 diabetes-api
```

Access the API:

http://localhost:8000/docs

## Note

This project is created for learning and practice purposes. The ML predictions are not medically validated and should not be used for actual medical decisions.

## Author

**Shraddha Bajpai**

GitHub: [@Itsshraddha](https://github.com/Itsshraddha)
