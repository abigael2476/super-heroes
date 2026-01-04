from flask import make_response, jsonify, request
from app import app
from models import db, Hero, Power, HeroPower

@app.route('/heroes')
def get_heroes():
    # Query all heroes from the database
    heroes = Hero.query.all()
    # Convert each hero object to a dictionary using our custom to_dict method
    results = [hero.to_dict() for hero in heroes]
    # Return the list as a JSON response
    return jsonify(results)

@app.route('/heroes/<int:id>')
def get_hero_by_id(id):
    # Query for a hero by their ID
    hero = Hero.query.get(id)
    # If the hero doesn't exist, return a 404 error with a message
    if not hero:
        return make_response(jsonify({"error": "Hero not found"}), 404)
    
    # If found, return the hero data including their powers (include_powers=True)
    return jsonify(hero.to_dict(include_powers=True))

@app.route('/powers')
def get_powers():
    powers = Power.query.all()
    results = [power.to_dict() for power in powers]
    return jsonify(results)

@app.route('/powers/<int:id>')
def get_power_by_id(id):
    power = Power.query.get(id)
    if not power:
        return make_response(jsonify({"error": "Power not found"}), 404)
    
    return jsonify(power.to_dict())

@app.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    # Find the power by ID
    power = Power.query.get(id)
    if not power:
        return make_response(jsonify({"error": "Power not found"}), 404)
    
    # Get the data sent in the request body
    data = request.get_json()
    
    try:
        # Check if description is present in the request and update it
        if 'description' in data:
            power.description = data['description']
        
        # Save changes to the database
        # This will trigger the @validates('description') method in the Power model
        db.session.commit()
        return jsonify(power.to_dict())
        
    except ValueError as e:
        # If validation fails, return the error message with a 400 Bad Request status
        return make_response(jsonify({"errors": [str(e)]}), 400)

@app.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    
    try:
        # Create a new HeroPower instance with data from the request
        new_hero_power = HeroPower(
            strength=data.get('strength'),
            power_id=data.get('power_id'),
            hero_id=data.get('hero_id')
        )
        
        # Add to the session and commit to save to the database
        db.session.add(new_hero_power)
        db.session.commit()
        # Return the new record
        return make_response(jsonify(new_hero_power.to_dict()), 200)
        
    except ValueError as e:
        # Handles validation errors for strength, or if IDs are invalid
        return make_response(jsonify({"errors": [str(e)]}), 400)
