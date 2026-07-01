from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Megaphone Global API", version="0.1.0")

# Origines autorisées (ton front en dev)
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- ICI : "base de données" en mémoire pour les messages ----
messages_db: List[dict] = []


class UserCreate(BaseModel):
  pseudo: str
  email: str


class UserLogin(BaseModel):
  pseudo: str
  password: str


class MessageCreate(BaseModel):
  text: str
  neon: bool
  blinking: bool
  extra_amount: float


class VoteCreate(BaseModel):
  message_id: str
  vote_type: str  # "like" ou "dislike"


class GroupContribution(BaseModel):
  group_id: str
  amount: float


@app.get("/health")
def health():
  """
  Endpoint de santé très simple pour vérifier que l'API tourne.
  """
  return {"status": "ok"}


@app.post("/users", summary="Créer un utilisateur")
def create_user(user: UserCreate):
  """
  TODO: implémenter la persistance de l'utilisateur.
  """
  return {"id": "stub-id", "pseudo": user.pseudo, "email": user.email}


@app.post("/auth/login", summary="Connexion utilisateur")
def login(user: UserLogin):
  """
  TODO: vérifier les identifiants de l'utilisateur.
  """
  return {"token": "stub-token", "pseudo": user.pseudo}


@app.post("/messages", summary="Créer un message")
def create_message(message: MessageCreate):
    """
    Crée un message et le stocke en mémoire (simple pour le prototype).
    """
    new_message = {
        "id": str(len(messages_db) + 1),  # IDs "1", "2", "3", ...
        "text": message.text,
        "neon": message.neon,
        "blinking": message.blinking,
        "extra_amount": message.extra_amount,
    }
    messages_db.append(new_message)
    return new_message

@app.get("/messages", summary="Lister les messages")
def list_messages():
    """
    Renvoie tous les messages actuellement stockés en mémoire.
    """
    return messages_db


@app.post("/messages/vote", summary="Voter pour un message")
def vote_message(vote: VoteCreate):
  """
  TODO: enregistrer le vote (like/dislike) en base avec un rate limit.
  """
  return {"ok": True}


@app.post("/groups/contribute", summary="Contribuer à une cagnotte de groupe")
def contribute_group(contribution: GroupContribution):
  """
  TODO: créditer la cagnotte d'un groupe et débiter la bankroll utilisateur.
  """
  return {"ok": True}