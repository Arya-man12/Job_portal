from app.repositories import job_repository

def create_job_service(db,job):
    return job_repository.create_job(db,job)
def get_job_service(db,job):
    return job_repository.get_jobs(job)
