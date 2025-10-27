from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory user storage
users = {}

# 1. GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# 2. GET a specific user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({'error': 'User not found'}), 404

# 3. POST a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    user_id = len(users) + 1
    users[user_id] = {
        'name': data.get('name'),
        'email': data.get('email')
    }
    return jsonify({'id': user_id, 'user': users[user_id]}), 201

# 4. PUT to update a user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    data = request.get_json()
    users[user_id].update({
        'name': data.get('name', users[user_id]['name']),
        'email': data.get('email', users[user_id]['email'])
    })
    return jsonify({'id': user_id, 'user': users[user_id]}), 200

# 5. DELETE a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        deleted = users.pop(user_id)
        return jsonify({'message': 'User deleted', 'user': deleted}), 200
    return jsonify({'error': 'User not found'}), 404

# Homepage route to avoid 404 on "/"
@app.route('/')
def home():
    return '''
    <h2>Welcome to the User API </h2>
    <p>Use <code>/users</code> to GET or POST users.</p>
    <p>Try it with Postman or cURL!</p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
