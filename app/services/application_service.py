from app.repositories import application_repository
def apply_job_service(db,application):
    return application_repository.apply(db,application)
