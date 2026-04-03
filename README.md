# Game Library Comparison API

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A REST API for managing game ownership and comparing user libraries.

Supports user creation, game tracking, and identifying shared games between users.

## Quick Example
Find common games between two users:
```bash 
Get /common-games/1/3
```
```json
[
  "Helldivers",
  "Valhiem"
]
```



## 🚀 Features

- **User Management**: Create, retrieve, and delete users
- **Game Management**: Add and query games in the database
- **Ownership Tracking**: Assign and remove games from users via many-to-many relationships
- **Library Comparison**: Find common games between users or users who own specific games
- **Interactive Documentation**: Auto-generated API docs via FastAPI

## 🛠 Tech Stack

- **Backend**: FastAPI
- **Database**: SQLAlchemy with SQLite
- **Language**: Python 3.11+
- **Server**: Uvicorn
- **ORM**: SQLAlchemy

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/benknotx/game_comparison_api.git
   cd game_comparison_api
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃‍♂️ Usage

1. **Start the server**:
   ```bash
   uvicorn comp_api:app --reload
   ```

2. **Access the API**:
   - API Base URL: `http://127.0.0.1:8000`
   - Interactive Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/users/{user_id}` | Retrieve user by ID |
| POST | `/users/` | Create a new user |
| DELETE | `/users/{user_id}` | Delete a user |
| GET | `/games/{game_id}` | Retrieve game by ID |
| POST | `/games/` | Create a new game |
| GET | `/ownerships/{user_id}` | Get games owned by user |
| POST | `/ownerships/{user_id}` | Assign games to user |
| DELETE | `/ownerships/{user_id}` | Remove games from user |
| GET | `/common-games/{user_id1}/{user_id2}` | Get shared games between two users |
| GET | `/common-users/{game_id}` | Get users who own a specific game |

## 📖 Example API Usage

### Create a User
```bash
curl -X POST "http://127.0.0.1:8000/users/" \
     -H "Content-Type: application/json" \
     -d '{"username": "BruceWayne"}'
```
Response:
```json
{
  "id": 1,
  "username": "BruceWayne"
}
```

### Assign Games to a User
```bash
curl -X POST "http://127.0.0.1:8000/ownerships/1" \
     -H "Content-Type: application/json" \
     -d '{"game_ids": [1, 2, 5]}'
```
Response:
```json
[
  {
    "id": 1,
    "game_name": "Space Engineers"
  },
  {
    "id": 2,
    "game_name": "Helldivers"
  },
  {
    "id": 5,
    "game_name": "Valheim"
  }
]
```

### Find Common Games Between Two Users
```bash
curl -X GET "http://127.0.0.1:8000/common-games/1/3"
```
Response:
```json
[
  "Helldivers",
  "Valheim"
]
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Contact

- **Author**: Benjamin Williams
- **Email**: Benknotx@gmail.com
- **GitHub**: [Benknotx](https://github.com/Benknotx)

Built as part of a backend portfolio project to demonstrate API design, relational data modeling, and query logic using FastAPI and SQLAlchemy.