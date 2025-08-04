class parent :
  def __init__(self):
   pass
  def has(self):
      print("Lot of property")

class child(parent):
    def __init__(self):
     pass

obj_parent = parent ()
obj_child = child()
obj_parent.has()
obj_child.has()