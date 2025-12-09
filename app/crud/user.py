from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from passlib.context import CryptContext

# Gerenciador de senhas (bcrypt)
pwd_context = CryptContext(schemas=["bcrypt"], deprecated="auto")

# CREATE USER
class CRUDUser:
    def create(self, db: Session, data: UserCreate) -> User:
        """
        Cria um novo usuário no banco.
        
        Passos:
        - Recebe o schema UserCreate
        - Hash da senha (por segurança)
        - Cria objeto User (ORM)
        - Adiciona na session
        - Dá commit (grava no banco)
        - Refresh para buscar o ID gerado
        """
    
        hashed_password = pwd_context.hash(data.password)

        new_user = User(
            email     = data.email,
            password  = hashed_password,
            full_name = data.full_name
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

# GET USER BY ID
def get(self, db: Session, user_id: int)-> User|None:
    """
    Busca um usuário pelo ID.
    """
    return db.query(User).filter(User.id == user_id).first()

# LIST USERS
def list(self, db: Session, skip=0, limit=20):
    """
    Retorna lista de usuários com paginação.
    """
    return db.query(User).offset(skip).limit(limit).all()

#UPDATE USER
def update(self, db: Session, user_id: int, data: UserUpdate)  -> User | None:
    """
        Atualiza dados de um usuário.

        Lógica:
        - Buscar o usuário
        - Atualizar apenas campos enviados (parcial update)
        - Se senha vier, fazer novo hash
    """
    user = self.get(db, user_id)
    if not user:
        return None
    
    if data.fullname:
        user.full_name= data.full_name

    if data.email:
        user.email= data.email
    
    if data.password:
        user.password= data.pwd_context.hash(data.paassword)
    
    db.commit()
    db.refresh(user)

    return user

#DELETE USER
def delete(self, db: Session, user_id: int) -> bool:
    """
        Deleta usuário se existir.
    """
    user = self.get(db, user_id)
    if not user:
        return False
    
    db.delete(user)
    db.commit()
    return True

# Instância padrão para importar nos routers
user_crud = CRUDUser()