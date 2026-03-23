from flask import Flask, request, jsonify
from models.meal import Meal
app = Flask(__name__)

meals = []
meals_id_controle = 1

@app.route("/register", methods=["POST"])
def register_meal():
  global meals_id_controle

  data = request.get_json()
  new_meal = Meal(
    id=meals_id_controle,
    name=data.get("name"),
    description=data.get("description"),
    date_time=data.get("date_time"),
    is_diet=data.get("is_diet")
  )
  meals.append(new_meal)
  meals_id_controle += 1
  print(meals)
  return jsonify({"message": "Refeição adicionada com sucesso"})

@app.route("/update/<int:id>", methods=["PUT"])
def update_meal(id):
  meal = None
  for m in meals:
    if m.id == id:
      meal = m
      break
  
  if meal == None:
    return jsonify({"message": "Não foi possível encontrar a refeição"}), 404
  
  data = request.get_json()
  meal.name = data["name"]
  meal.description = data["description"]
  meal.date_time = data["date_time"]
  meal.is_diet = data["is_diet"]
  return jsonify({"message": "Refeição atualizada com sucesso"})

@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_meal(id):
  meal = None
  for m in meals:
    if m.id == id:
      meal = m
      break
  
  if meal == None:
    return jsonify({"message": "Não foi possivel encontrar refeição desejada"}), 404
  
  meals.remove(meal)
  print(meals)
  return jsonify({"message": "Refeição deletada com sucesso"})

@app.route("/view", methods=["GET"])
def view_meals():
  # meals_list = [meal.to_dict() for meal in meals]
  meals_list = []
  
  for meal in meals:
    meals_list.append(meal.to_dict())
  
  if len(meals_list) == 0:
    return jsonify({"message": "Ainda não há registro de refeição"})
  else:
    output = {
      "meals": meals_list,
      "total_meals": len(meals_list)
    }

    return jsonify(output)
    
@app.route("/view/<int:id>", methods=["GET"])
def view_one_meal(id):
  for m in meals:
    if m.id == id:
      return jsonify(m.to_dict())
    
  return jsonify({"message": "Refeição não encontrada"}), 404

if __name__ == "__main__":
  app.run(debug=True)