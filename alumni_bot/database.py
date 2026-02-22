"""
MongoDB connection and operations handler for alumni database
"""
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import os
from typing import List, Dict, Any, Optional

class MongoDBHandler:
    def __init__(self, connection_string: str, db_name: str, collection_name: str):
        """Initialize MongoDB connection"""
        self.connection_string = connection_string
        self.db_name = db_name
        self.collection_name = collection_name
        self.client = None
        self.db = None
        self.collection = None
        self.connect()

    def connect(self):
        """Establish connection to MongoDB"""
        try:
            self.client = MongoClient(self.connection_string, serverSelectionTimeoutMS=5000)
            # Verify connection
            self.client.admin.command('ping')
            self.db = self.client[self.db_name]
            self.collection = self.db[self.collection_name]
            print(f"✓ Connected to MongoDB: {self.db_name}.{self.collection_name}")
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"✗ MongoDB connection failed: {e}")
            raise

    def search_by_query(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search alumni by custom query"""
        try:
            results = list(self.collection.find(query))
            return results
        except Exception as e:
            print(f"Query error: {e}")
            return []

    def search_by_department(self, department: str) -> List[Dict[str, Any]]:
        """Search alumni by department"""
        query = {"department": {"$regex": department, "$options": "i"}}
        return self.search_by_query(query)

    def search_by_batch(self, batch: str) -> List[Dict[str, Any]]:
        """Search alumni by batch year"""
        query = {"batch": batch}
        return self.search_by_query(query)

    def search_by_domain(self, domain: str) -> List[Dict[str, Any]]:
        """Search alumni by domain/expertise"""
        query = {"domain": {"$regex": domain, "$options": "i"}}
        return self.search_by_query(query)

    def search_by_email(self, email: str) -> List[Dict[str, Any]]:
        """Search alumni by email"""
        query = {"email": {"$regex": email, "$options": "i"}}
        return self.search_by_query(query)

    def search_by_company(self, company: str) -> List[Dict[str, Any]]:
        """Search alumni by company"""
        query = {"company": {"$regex": company, "$options": "i"}}
        return self.search_by_query(query)

    def search_by_name(self, name: str) -> List[Dict[str, Any]]:
        """Search alumni by name"""
        query = {"name": {"$regex": name, "$options": "i"}}
        return self.search_by_query(query)

    def get_all_alumni(self) -> List[Dict[str, Any]]:
        """Retrieve all alumni (use with caution)"""
        try:
            results = list(self.collection.find({}))
            return results
        except Exception as e:
            print(f"Error retrieving all alumni: {e}")
            return []

    def close(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
            print("MongoDB connection closed")
