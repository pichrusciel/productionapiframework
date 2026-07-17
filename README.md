# Production API Framework

A production ready **FastAPI** framework for building and deploying AI-powered APIs using **LangChain**, **LangGraph**, and modern Python tooling.

The project provides a clean foundation for developing secure, observable, and scalable AI services that can be deployed locally with Docker or to cloud platforms such as Render.

---

## Features

* 🚀 FastAPI-based REST API
* 🤖 AI agent orchestration with LangChain and LangGraph
* 🔒 Security middleware and request validation
* ⚡ Response caching
* 📊 Monitoring and health checks
* ⚙️ Environment-based configuration
* 🧪 Automated tests with Pytest
* 📦 Dependency management with `uv`
* 🐳 Docker and Docker Compose support
* ☁️ Ready for deployment on Render

---

## Project Structure

```text
.
├── Dockerfile
├── docker-compose.yml
├── render.yml
├── pyproject.toml
├── uv.lock
└── src/
    └── productionapiframework/
        ├── app/
        │   ├── agent.py
        │   ├── cache.py
        │   ├── config.py
        │   ├── main.py
        │   ├── models.py
        │   ├── monitoring.py
        │   └── security.py
        └── tests/
```

---

## Requirements

* Python 3.13+
* uv
* Docker (optional)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/pichrusciel/productionapiframework.git
cd productionapiframework
```

Install dependencies:

```bash
uv sync
```

---

## Configuration

Create a `.env` file and configure the required environment variables.

Example:

```env
OPENAI_API_KEY=your_openai_api_key
LANGCHAIN_API_KEY=your_langchain_api_key
LANGCHAIN_TRACING_V2=true
```

Add any additional provider-specific settings required by your application.

---

## Running locally

Using uv:

```bash
uv run uvicorn productionapiframework.app.main:app --reload
```

The API will be available at:

```
http://localhost:8000
```

Interactive documentation:

```
http://localhost:8000/docs
```

Alternative OpenAPI documentation:

```
http://localhost:8000/redoc
```

---

## Running with Docker

Build the image:

```bash
docker build -t production-api-framework .
```

Run the container:

```bash
docker run -p 8000:8000 production-api-framework
```

or

```bash
docker compose up --build
```

---

## Testing

Run all tests:

```bash
pytest
```

or

```bash
uv run pytest
```

---

## Technologies

* Python
* FastAPI
* Uvicorn
* LangChain
* LangGraph
* LangSmith
* OpenAI
* Pydantic
* uv
* Docker

---

## Deployment

The project includes configuration for deployment on Render.

Deployments require the appropriate API keys to be configured as environment variables in the hosting platform.

---

## Roadmap

* Authentication and authorization
* Rate limiting improvements
* Streaming responses
* Multi-provider LLM support
* Vector database integration
* CI/CD pipeline
* Kubernetes deployment