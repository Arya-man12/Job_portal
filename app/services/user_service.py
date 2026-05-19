from app.repositories import user_repository

def create_user_service(db,user):
    return user_repository.create_user(db,user)
def get_users_service(db):
    return user_repository.get_users(db)
def get_user_by_id_service(fb,user_id):
    return user_repository.get_user_by_id(db,user_id)