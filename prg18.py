from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["college"]
students = db["students"] 
# Insert
students.insert_many([{"name": "Ravi", "marks": 85}, {"name": "Sita", "marks": 92}, {"name": "Kumar", "marks": 78}])
# Search 
print("SEARCH:", list(students.find({"marks": {"$gte": 85}}, {"_id": 0})))
# Update 
students.update_one({"name": "Ravi"}, {"$set": {"marks": 90} })
print("UPDATED:", students.find_one({"name": "Ravi"}, {"_id" : 0}))
# Replace
students.replace_one({"name": "Kumar"}, {"name": "Kumar", "marks": 80})  
# Aggregate 
pipeline = [{"$group": {"_id": None, "average": {"$avg": "$marks"}}}] 
print("AVERAGE:", list(students.aggregate(pipeline)))
# Index
print("INDEX:", students.create_index("name"))  
# Remove
students.delete_one({"name": "Sita"}) 
print("REMAINING:", list(students.find({}, {"_id": 0})))