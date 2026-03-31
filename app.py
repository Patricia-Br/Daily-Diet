from flask import Flask, request, jsonify
from models.meal import Meal
from database import db
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = "your_secret_key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

# REGISTRO DE REFEIÇÃO
@app.route("/register", methods=["POST"])
def register_meal(): 
  data = request.get_json()

  name = data.get("name")
  description = data.get("description")
  date_time = data.get("date_time")
  is_diet = data.get("is_diet")

  if name and description and date_time and is_diet:
    datetime_formated = datetime.fromisoformat(date_time)

    meal = Meal(
      name=name,
      description=description,
      date_time=datetime_formated,
      is_diet=is_diet
    )

    db.session.add(meal)
    db.session.commit()
    return jsonify({"message": "Refeição adicionada com sucesso"})
  
  return jsonify({"message": "Dados invalidos"}), 400

# ATUALIZAÇÃO DE REFEIÇÃO
@app.route("/update/<int:id>", methods=["PUT"])
def update_meal(id):
  data = request.get_json()
  meal = Meal.query.get(id)

  name = data.get("name")
  description = data.get("description")
  date_time = data.get("date_time")
  is_diet = data.get("is_diet")
  
  if meal and name and description and date_time and is_diet:
    datetime_formated = datetime.fromisoformat(date_time)

    meal.name = name
    meal.description = description
    meal.date_time = datetime_formated
    meal.is_diet = is_diet

    db.session.commit()

    return jsonify({"message": f"Refeição {meal.id} atualizada com sucesso"})

  return jsonify({"message": "Refeição não encontrada"}), 404

# DELETAR REFEIÇÃO
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_meal(id):
  meal = Meal.query.get(id)
  
  if meal:
    db.session.delete(meal)
    db.session.commit()
    return jsonify({"message": "Refeição deletada com sucesso"})
  
  return jsonify({"message": "Não foi possivel encontrar refeição desejada"}), 404

# VIZUALIZAÇÃO DE TODAS AS REFEIÇÕES
@app.route("/view", methods=["GET"])
def view_meals():
  meals = Meal.query.all()
  meals_list = []

  for meal in meals:
    meals_list.append({
      "name": meal.name,
      "description": meal.description,
      "date_time": meal.date_time.strftime("%Y-%m-%d %H:%M"),
      "is_diet": meal.is_diet
    })
  
  
  return jsonify({
    "Refeições": meals_list,
    "Total": len(meals_list)
  })

# VIZUALIZAÇÃO DE UMA REFEIÇÃO
@app.route("/view/<int:id>", methods=["GET"])
def view_one_meal(id):
  meal = Meal.query.get(id)

  if meal:
    return {
      "name": meal.name,
      "description": meal.description,
      "date_time": meal.date_time.strftime("%Y-%m-%d %H:%M"),
      "is_diet": meal.is_diet
    }
    
  return jsonify({"message": "Refeição não encontrada"}), 404

if __name__ == "__main__":
  app.run(debug=True)