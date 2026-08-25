from fastapi import FastAPI,Request
from mock_data import products
from pymongo import AsyncMongoClient
# from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
app = FastAPI()

# mongo connection
MONGO_URL = 'mongodb://localhost:27017'
client = AsyncMongoClient(MONGO_URL)
db = client["mydatabase"]
users_collection = db["users"]

@app.get("/")
def home():
    return "welcome to first api"

@app.get("/product")
def get_products():
    return {"id": "real Product data"}
# ##### path parameter
@app.get("/product/{product_id}")
def get_products_by_path(product_id:int):
    # if the product available return the product
    for oneProduct in products:
        if oneProduct.get("id") == product_id :
            return oneProduct
     
    return {
        "error": "product not found"
    }
    
@app.get("/product")
def get_products_by_params(product_id: int):
    return {"id": product_id}

@app.post("/greet")
def greet(request:Request):
    query_params = dict(request.query_params)
    print(query_params)
    
    return {
        "greet" : f"hello {query_params.get("name")}! your age is {query_params.get("age")}."
    }
# @app.get("/users")
# # async def users():
# #     all_users = users_collection.find
    
# #     return all_users

# async def get_users(req : Request):
#     r = dict(req.query_params)
#     users = []
#     async for user in users_collection.find_one(r.get("_id")):
#         user["_id"] = str(user["_id"])
#         users.append(user)

#     return users

@app.get("/users")
async def get_users(req: Request):
    query_params = dict(req.query_params)
    print(query_params)
    users = []

    # If _id is provided, convert to ObjectId
    if "username" in query_params:
        try:
            # obj_id = ObjectId(query_params["_id"])
            username = query_params["username"]
            
            user = await users_collection.find_one({"username": username})
            if user:
                user["_id"] = str(user["_id"])
                users.append(user)
        except Exception:
            return {"error": "Invalid ObjectId format"}
    else:
        # Return all users if no _id is provided
        async for user in users_collection.find({}):
            user["_id"] = str(user["_id"])
            users.append(user)

    return users