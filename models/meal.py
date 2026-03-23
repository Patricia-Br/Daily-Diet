#nome, descrição, data/hora, e indicador se esta dentro a dieta

class Meal:
  def __init__(self, id, name, description, date_time, is_diet=False):
    self.id = id
    self.name = name
    self.description = description
    self.date_time = date_time
    self.is_diet = is_diet
  
  def to_dict(self):
    return {
      "id": self.id,
      "name": self.name,
      "description": self.description,
      "date_time": self.date_time,
      "is_diet": self.is_diet
    }