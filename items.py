import db

def get_all_classes():
    sql = "SELECT title, value FROM classes ORDER BY id"
    result = db.query(sql)
    
    classes = {}
    
    for title, value in result:
        classes[title] = []
    for title ,value in result:
        classes[title].append(value)
    
    return classes        
        
    
def add_item(title, description, price, user_id, classes):
    sql = "INSERT INTO items (title, price, description, user_id) VALUES (?, ?, ?, ?)"
    db.execute(sql, [title, price, description, user_id])
    
    
    item_id = db.last_insert_id()
    sql = "INSERT INTO item_classes (item_id, title, value) VALUES (?, ?, ?)"
    for title, value in classes:
        db.execute(sql ,[item_id ,title ,value])
        
    return item_id  


def add_bid(item_id, user_id, price):
    
    sql = "INSERT INTO bids (item_id, user_id, price) VALUES (?, ?, ?)"
    db.execute(sql ,[item_id ,user_id, price])
           
def get_bids(item_id):
    
    sql ="""SELECT bids.price, users.id user_id, users.username
            FROM bids, users
            WHERE bids.item_id = ? AND bids.user_id = users.id
            ORDER BY bids.id DESC"""
    return db.query(sql, [item_id])

def get_minimum_bid(item_id):
    
    sql = "SELECT price FROM items WHERE id = ?"
    minimum_bid = int(db.query(sql, [item_id])[0][0])
    sql = "SELECT MAX(price) fROM bids WHERE item_id = ?"
    max_price = db.query(sql, [item_id])[0][0]
    if max_price:
        minimum_bid = max_price + 1
        
    return minimum_bid        
                     
def get_images(item_id):
    sql = "SELECT id FROM images WHERE item_id = ?"
    return db.query(sql, [item_id])

def add_image(item_id, image):
    sql = "INSERT INTO images (item_id, image) VALUES (?, ?)"
    db.execute(sql, [item_id, image])

def get_image(image_id):
    sql = "SELECT image FROM images where id = ?"
    result = db.query(sql, [image_id])
    return result[0][0] if result else None

def remove_image(item_id, image_id):
    sql = "DELETE FROM images WHERE id = ? AND item_id = ?"
    db.execute(sql, [image_id, item_id])

def get_items():
    sql = """SELECT items.id, items.title, users.id user_id, users.username,
             COUNT(bids.id) bid_count,
             MAX(bids.price) as max_bid
             FROM items
             JOIN users ON items.user_id = users.id
             LEFT JOIN bids on items.id = bids.item_id
             GROUP BY items.id, items.title, users.id, users.username
             ORDER BY items.id DESC"""
             
    return db.query(sql)

def get_item(item_id):
    sql ="""SELECT items.id,
                   items.title,
                   items.description,
                   items.price,
                   users.id user_id,
                   users.username
            FROM items, users
            WHERE items.user_id = users.id AND
                  items.id = ?  
         """
    result = db.query(sql, [item_id])
    return result[0] if result else None

def update_item(item_id, title, description, price, classes):
    sql = """UPDATE items SET title = ?,
                              description = ?,
                              price = ?
                          WHERE id = ?"""     
    db.execute(sql, [title, description, price, item_id])
    
    sql = "DELETE FROM item_classes WHERE item_id = ?"
    db.execute(sql, [item_id])
    
    sql = "INSERT INTO item_classes (item_id, title, value) VALUES (?, ?, ?)"
    
    for title, value in classes:
        db.execute(sql ,[item_id ,title ,value])
    
def remove_item(item_id):
    sql = "DELETE FROM item_classes WHERE item_id = ?"
    db.execute(sql, [item_id])
    sql = "DELETE FROM images WHERE item_id = ?"
    db.execute(sql, [item_id])
    sql = "DELETE FROM bids WHERE item_id = ?"
    db.execute(sql, [item_id])
    sql = "DELETE FROM items WHERE id = ?"     
    db.execute(sql, [item_id]) 
 

def find_items(query):

    #Find items query that has sql injection vulnerability
    #User input is directly inserted into the SQL query.
    sql = f"""SELECT id,title
              FROM items
              WHERE title LIKE '%{query}%'
                OR description LIKE '%{query}%'
              ORDER BY id DESC"""

    return db.query(sql)

#This version is safe and doesnt insert input directly as query
#def find_items(query):
#    sql = """SELECT id,title
#             FROM items
#             WHERE title LIKE ? OR description LIKE ?
#             ORDER BY id DESC"""  
#    like = "%" + query + "%"
#    return db.query(sql, [like,like])

def get_classes(item_id):
    sql = "SELECT title, value FROM item_classes WHERE item_id = ?"
    return db.query(sql, [item_id])
                              
def get_specific_class(item_id, specific_class):
    
    classes = get_classes(item_id)
    
    for class_item in classes:
        if class_item['title'] == specific_class:
            return class_item['value']
    return "Not defined"    

                             
    
         
                      