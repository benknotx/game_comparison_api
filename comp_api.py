from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, Session, declarative_base

app = FastAPI(title="Game Comparison", description="Compare games and return common usernames who play both games")

DATABASE_URL = "sqlite:///./test.db"  # Using SQLite for simplicity
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
#tables for users, games, and user_games (many-to-many relationship)
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    
    games = relationship("Game", secondary="user_games", back_populates="users")

class Game(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key=True, index=True)
    game_name = Column(String, unique=True, index=True)  

    users = relationship("User", secondary="user_games", back_populates="games")

class UserGame(Base):
    __tablename__ = 'user_games'
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    game_id = Column(Integer, ForeignKey('games.id'), primary_key=True)

Base.metadata.create_all(bind=engine)

class UserCreate(BaseModel):
    username: str

class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True

class GameCreate(BaseModel):
    game_name: str

class GameResponse(BaseModel):
    id: int
    game_name: str

    class Config:
        from_attributes = True

class OwnershipCreate(BaseModel):
    game_ids: List[int]

    class Config:
        from_attributes = True

class OwnershipDelete(BaseModel):
    game_ids: List[int]

    class Config:
        from_attributes = True


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#simple landing, and welcome message
@app.get("/")
def root():
    return {"message": "Welcome to the Game Comparison!"}

#get user
@app.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    searched = db.query(User).filter(User.id == user_id).first()
    if searched is None:
        raise HTTPException(status_code=404, detail="User not found")
    return searched

#post user
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    new_user = User(username=user.username)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

#get game
@app.get("/games/{game_id}", response_model=GameResponse)
def read_game(game_id: int, db:Session = Depends(get_db)):
    db_game = db.query(Game).filter(Game.id == game_id).first()
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return db_game

#post game
@app.post("/games/", response_model=GameResponse)
def create_game(game: GameCreate, db: Session = Depends(get_db)):
    db_game = db.query(Game).filter(Game.game_name == game.game_name).first()
    if db_game:
        raise HTTPException(status_code=400, detail="Game already registered")
    new_game = Game(game_name=game.game_name)
    db.add(new_game)
    db.commit()
    db.refresh(new_game)
    return new_game

#get ownership
@app.get("/ownerships/{user_id}", response_model=List[GameResponse])
def read_ownership(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    if not db_user.games:
        raise HTTPException(status_code=404, detail="No games found for this user")
    return db_user.games

#post ownership
#create a relationship between a user and a game 
@app.post("/ownerships/{user_id}", response_model=List[GameResponse])
def add_games_to_user(user_id: int, payload :OwnershipCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    games = db.query(Game).filter(Game.id.in_(payload.game_ids)).all()
    if len(games) != len(payload.game_ids):
        raise HTTPException(status_code=404, detail="One or more games not found")
    for game in games:
        if game not in user.games:
            user.games.append(game)
    db.commit()
    return user.games

#delete user
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": "User deleted successfully"}

#delete ownership
@app.delete("/ownerships/{user_id}")
def delete_ownership(user_id: int,payload: OwnershipDelete, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    games = db.query(Game).filter(Game.id.in_(payload.game_ids)).all()
    if len(games) != len(payload.game_ids):
        raise HTTPException(status_code=404, detail="One or more games not found")
    for game in games:
        if game in user.games:
            user.games.remove(game)
    db.commit()
    return {"detail": "Player ownership deleted successfully"}

#return common usernames who play a game 
#search for anyone to play with 
@app.get("/common-users/{game_id1}", response_model=List[str])
def common_users(game_id1: int, db: Session = Depends(get_db)):
    game1 = db.query(Game).filter(Game.id == game_id1).first()
    if not game1:
        raise HTTPException(status_code=404, detail="Game 1 not found")
    common_users = list(user.username for user in game1.users)
    if not common_users:
        raise HTTPException(status_code=404, detail="No users found for this game")
    return common_users

#return games that are in common with 2 users
#want to play with specific user and see what games they have in common
@app.get("/common-games/{user_id1}/{user_id2}", response_model=List[str])
def common_games(user_id1: int, user_id2: int, db: Session = Depends(get_db)):
    user1 = db.query(User).filter(User.id == user_id1).first()
    user2 = db.query(User).filter(User.id == user_id2).first()
    if not user1 or not user2:
        raise HTTPException(status_code=404, detail="One or both users not found")
    common_games = list(game.game_name for game in user1.games if game in user2.games)
    if not common_games:
        raise HTTPException(status_code=404, detail="No common games found for these users")
    return common_games