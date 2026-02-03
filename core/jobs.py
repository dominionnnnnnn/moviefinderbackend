import uuid

JOB_STORE = {}

def create_job():
    job_id = str(uuid.uuid4())
    JOB_STORE[job_id] = {"status": "processing", "result": None}
    return job_id
