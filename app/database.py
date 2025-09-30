import sqlite3
from typing import Any
from schema import ShipmentCreate, ShipmentUpdate


class Database:
    def __init__(self):
        # make connection with db
        self.connection = sqlite3.connect("sqllite.db",check_same_thread=False)

        # get the cursor to execute queries and fetch from db
        self.cursor = self.connection.cursor()
        # create a db table if not shipments table
        self.Create_table()

    # create a Table
    def Create_table(self):
        self.cursor.execute(
            """
        CREATE TABLE IF NOT EXISTS shipments (
               id INTEGER PRIMARY KEY,
               content TEXT,
               weight REAL,
               status TEXT
               )
        """
        )

    def create(self, req_bod: ShipmentCreate):
        self.cursor.execute("SELECT MAX(ID) FROM shipments")
        result = self.cursor.fetchone()
        new_id = (result[0] or 0) + 1 

        self.cursor.execute(
            """
                INSERT INTO shipments
                VALUES(:id, :content, :weight, :status)
                """,
            {
                "id": new_id,
                **req_bod.model_dump(),
            },
        )
        self.connection.commit()
        return new_id
        

    def get(self,id: int)-> dict[str,Any]:
        # Fetch data from db
        print(f"Fetching shipment with id: {id}")  # Add logging
        self.cursor.execute("""
                SELECT * FROM shipments
                WHERE id = ?        
        """, (id,))
        result = self.cursor.fetchone()
        print(f"Query result: {result}")  # Add logging
        if result:
                return {
                    "id": result[0],
                    "content": result[1],
                    "weight": result[2],
                    "status": result[3]
                }
        return None

    def update(self,id: int, req_body: ShipmentUpdate):
        self.cursor.execute(
            """
        UPDATE shipments SET status = :status
        WHERE id = :id
        """,
            ({  
                'id': id,
                **req_body.model_dump()
                }),
        )
        self.connection.commit()
        return self.get(id)
    
    def remove(self, id:int):
        self.cursor.execute("""
        DELETE FROM shipments 
        WHERE id = ?
        """,
        (id,)
        )
        self.connection.commit()
        return { "status": f"Removed {id}"}
    
    def close(self):
        self.connection.close()
         


# close connection table
