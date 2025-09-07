#put and delete HTTP

from flask import Flask,jsonify,request

app=Flask(__name__)
items = [
    {"id": 1, "name": "Laptop", "description": "14-inch, Intel i5, 8GB RAM"},
    {"id": 2, "name": "Smartphone", "description": "6.5-inch display, 128GB storage"},
    {"id": 3, "name": "Headphones", "description": "Wireless over-ear noise-cancelling"},
    {"id": 4, "name": "Backpack", "description": "Water-resistant, fits 15-inch laptop"},
    {"id": 5, "name": "Notebook", "description": "200 pages, ruled, spiral bound"},
    {"id": 6, "name": "Monitor", "description": "24-inch, Full HD, IPS panel"},
    {"id": 7, "name": "Keyboard", "description": "Mechanical RGB gaming keyboard"},
    {"id": 8, "name": "Mouse", "description": "Wireless ergonomic mouse with USB receiver"},
    {"id": 9, "name": "Pen Drive", "description": "64GB USB 3.0 flash drive"},
    {"id": 10, "name": "Charger", "description": "Fast charger, 30W USB-C output"}
]
@app.route('/')
def home():
    return "<html><h2>Welcome to the sample to do list app</h2></html>"

@app.route('/items',methods=['GET'])
def get_items():
    return jsonify(items)

@app.route('/items/<int:item_id>',methods=['GET'])
def get_item(item_id):
    item=next((item for item in items if item['id']==item_id),None)
    
    if item is None:
        return jsonify({"error":"item not found"})
    return jsonify(item)

@app.route('/items',methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"error":"item not found"})
    new_item={
        "id":items[-1]["id"]+1 if items else 1,
        "name":request.json['name'],
        "description":request.json['description']
    }
    items.append(new_item)
    return jsonify(new_item)


@app.route('/items/<int:item_id>',methods=['PUT'])
def update_item(item_id):
    item=next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"item not found"})
    item['name']=request.json.get('name',item['name'])
    item["description"]=request.json.get("description",item["description"])
    return jsonify(item)


@app.route('/items/<int:item_id>',methods=['DELETE'])
def delete_item(item_id):
    global items
    items=[item for item in items if item['id']!=item_id]
    return jsonify({"result":"Item deleted"})
        
if __name__=='__main__':
    app.run(debug=True)