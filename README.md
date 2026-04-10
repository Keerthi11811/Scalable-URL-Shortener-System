# 🚀 Scalable URL Shortener System

A high-performance, production-ready URL shortener built with **Python**, **FastAPI**, and **SQLAlchemy**. This system transforms long, cumbersome URLs into compact, shareable links using a custom Base62 encoding algorithm.

## 🌟 Key Features
* **Base62 Encoding:** Generates unique short codes based on database IDs, supporting over 56 billion unique URLs.
* **Database Persistence:** Uses SQLAlchemy ORM with SQLite (dev) / PostgreSQL (prod) for reliable data storage.
* **Containerized Architecture:** Fully Dockerized for seamless deployment across any environment.
* **Automated API Docs:** Interactive Swagger UI available at `/docs`.
* **High Performance:** Built on FastAPI (ASGI) for asynchronous, non-blocking request handling.

## 🛠️ Tech Stack
* **Backend:** Python 3.10+, FastAPI
* **ORM:** SQLAlchemy
* **Server:** Uvicorn (ASGI)
* **DevOps:** Docker, WSL 2
* **Database:** SQLite (Relational)

## 🚀 Getting Started

### Prerequisites
* Python 3.10+
* Docker Desktop (with WSL 2 enabled)

### Local Installation (Manual)
1. Clone the repository:
   ```bash
   git clone [git remote add origin https://github.com/Keerthi11811/Scalable-URL-Shortener-System.git]
   cd url-shortener
   ```