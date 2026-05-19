from fastapi.middleware.cors import CORSMiddleware

def add_cors(app):
    app.add_middleware
    allow_origins=["*"]
    allow_methods=["*"]
    allow_headers=["*"]
    