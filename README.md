# Game Library Comparison API

## Overview
A REST API built with FastAPI and SQLAlchemy that allows users to track game ownership and compare libraries.
The system models a many-to-many relationship between users and games and includes endpoints for retrieving shared games and players.

This project demonstrates backend API design, relational database modeling, and implementing custom query logic using FastAPI.

## Tech Stack
- Python 3.11+
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite

## Requirements
Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Run API

```bash
uvicorn comp_api:app --reload
```

## API Documentation

Once running, access interactive docs at:
http://127.0.0.1:8000/docs


## Features
- Create and manage users
- Create and manage games
- Assign games to users (many-to-many relationship)
- Retrieve user game libraries
- Find common games between users
- Find users who own a specific game

## API Endpoints
| Method | Endpoint | Description |
|--------|--------|------------|
| GET | `/users/{id}` | Retrieve user by ID |
| POST | `/users` | Create a new user |
| DELETE | `/users/{user_id}` | Delete a user |
| GET | `/games/{id}` | Retrieve game by ID |
| POST | `/games` | Create a new game |
| GET | `/ownerships/{user_id}` | Get games owned by user |
| POST | `/ownerships/{user_id}` | Assign games to user |
| DELETE | `/ownerships/{user_id}` | Remove games from user |
| GET | `/common-games/{user_id1}/{user_id2}` | Get shared games |
| GET | `/common-users/{game_id}` | Get users who own a game |


## Example Payloads


### Assign Games to User
```json
POST /ownerships/1
{
    "game_ids":[
        1,2,5
    ]
}
```
### Return All Owners of a Single Game

```json
GET /common-users/5

[
  "BruceWayne",
  "PeterParker"
]
```

### Return Games Common Between two Users
```json
GET /common-games/1/3

[
  "Helldivers",
  "Valheim"
]
```

## Screenshot Example

![Endpoints](images/endpoints.png)

![Schemas](images/schemas.png)

All Endpoints and Schemas
## Example API Usage
![Create User](images/create_user.png)

Creating user "BruceWayne"

![Create Game](images/create_game.png)

Creating game "Space Engineers"

![Create_ownership](images/create_ownership.png)

Assigning ownership of games [1,2,5] to user 1

![List Owned Games](images/list_ownership.png)

Returns a list of games owned by user ID 3 [2,4,5]

![Find Common Owners](images/common_users.png)

Returns users who own game ID 5 [BruceWayne, PeterParker]

![Find Common Game](images/common_game.png)

Returns games that user ID 1 and 2 have in common
