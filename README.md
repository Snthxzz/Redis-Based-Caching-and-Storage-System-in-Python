# Redis-Based Caching and Storage System in Python

A lightweight Python project that provides an abstraction layer for interacting with **Redis**, supporting key-value storage, Redis Hashes, and automatic key expiration using TTL.

The project separates the Redis connection logic from data access operations through a repository class, making the code easier to organize and reuse.

## Features

* Redis connection management
* Key-value storage with `SET` and `GET`
* Hash storage with `HSET` and `HGET`
* Key expiration using TTL
* Hash expiration using TTL
* Repository-based data access
* Configurable Redis host, port, and database

## Project Structure

```text
junin_redis/
├── models/
│   ├── connections/
│   │   ├── connection_options.py
│   │   └── redis_connection.py
│   └── redis_repository.py
│
└── run.py
```

### Main Components

**`connection_options.py`**

Contains the Redis connection configuration:

```python
connection_options = {
    "HOST": "localhost",
    "PORT": 6379,
    "DB": 0
}
```

**`redis_connection.py`**

Responsible for establishing and managing the connection with the Redis server.

**`redis_repository.py`**

Provides methods for interacting with Redis:

* `insert()` — stores a key-value pair
* `get()` — retrieves a value
* `insert_hash()` — stores a field inside a Redis Hash
* `get_hash()` — retrieves a field from a Hash
* `insert_ex()` — stores a key with an expiration time
* `insert_hash_ex()` — stores a Hash with an expiration time

**`run.py`**

Demonstrates how to establish the Redis connection and use the repository methods.

## Requirements

* Python 3.x
* Redis Server
* Python Redis client

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd junin_redis
```

Install the Redis Python client:

```bash
pip install redis
```

Make sure the Redis server is running on:

```text
localhost:6379
```

## Usage

Create a Redis connection and repository:

```python
from models.connections.redis_connection import RedisConnectionHandle
from models.redis_repository import RedisRepository

redis_conn = RedisConnectionHandle().connect()
redis_repository = RedisRepository(redis_conn)
```

### Store and retrieve a value

```python
redis_repository.insert("name", "John")

value = redis_repository.get("name")

print(value)
```

### Work with Redis Hashes

```python
redis_repository.insert_hash(
    "products",
    "banana",
    3.12
)

value = redis_repository.get_hash(
    "products",
    "banana"
)

print(value)
```

### Store data with expiration

```python
redis_repository.insert_ex(
    "temporary_key",
    "temporary_value",
    30
)
```

The key will automatically expire after **30 seconds**.

### Hash with expiration

```python
redis_repository.insert_hash_ex(
    "products",
    "banana",
    3.12,
    40
)
```

The Redis Hash will expire after **40 seconds**.

## Running the Project

From inside the project directory:

```bash
python run.py
```

The example application creates a Redis Hash using the current date as its key and stores product prices with an expiration time.

## Technologies

* **Python**
* **Redis**
* **redis-py**

## Architecture

The project uses a simple separation of responsibilities:

```text
Application
    │
    ▼
RedisRepository
    │
    ▼
RedisConnectionHandle
    │
    ▼
Redis Server
```

`RedisConnectionHandle` is responsible for establishing the connection, while `RedisRepository` encapsulates Redis data operations.

## Purpose

This project was developed to practice integrating **Python with Redis** and implementing common caching and data-storage operations, including **key-value storage, hashes, and TTL-based expiration**.

## License

This project is available for educational and personal use.
