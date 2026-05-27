from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from database import get_db_connection, close_connection

# Create FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the data model for user registration
class UserRegistration(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: str
    gender: str

# Test route
@app.get("/")
def read_root():
    return {"message": "Backend is running!"}

# Registration endpoint
@app.post("/register")
def register_user(user: UserRegistration):
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        
        # Insert user into database
        query = """
            INSERT INTO users (name, email, password, phone, gender)
            VALUES (%s, %s, %s, %s, %s)
        """
        values = (user.name, user.email, user.password, user.phone, user.gender)
        
        cursor.execute(query, values)
        conn.commit()
        
        return {
            "message": "User registered successfully!",
            "user_id": cursor.lastrowid
        }
        
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=f"Registration failed: {str(e)}")
    
    finally:
        cursor.close()
        close_connection(conn)
# Login model
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Login endpoint
@app.post("/login")
def login_user(user: UserLogin):
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Find user by email and password
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        cursor.execute(query, (user.email, user.password))
        
        user_data = cursor.fetchone()
        
        if user_data:
            # Remove password from response for security
            user_data.pop('password', None)
            return {
                "message": "Login successful!",
                "user": user_data
            }
        else:
            raise HTTPException(status_code=401, detail="Invalid email or password")
    
    finally:
        cursor.close()
        close_connection(conn)

# Get user by ID endpoint
@app.get("/user/{user_id}")
def get_user(user_id: int):
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get user by ID
        query = "SELECT id, name, email, phone, gender, created_at FROM users WHERE id = %s"
        cursor.execute(query, (user_id,))
        
        user_data = cursor.fetchone()
        
        if user_data:
            return {
                "message": "User found!",
                "user": user_data
            }
        else:
            raise HTTPException(status_code=404, detail="User not found")
    
    finally:
        cursor.close()
        close_connection(conn)
