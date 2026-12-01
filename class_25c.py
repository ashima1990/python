#create class
class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "X coordinate: {}, Y coordinate: {}".format(self.x, self.y)
    #create object
pt1 = Point()
print(pt1)