#CLASS 1 
class INDIA:
    def capital(self):
        print("New Delhi is the capital of INDIA")

    def language(self):
        print("Hindi is the most widely spoken language of INDIA")

    def type(self):
        print("INDIA is a developing country")

#class 2
class USA:
    def capital(self):
        print("Washington, D.C. is the capital of USA")

    def language(self):
        print("English is the most widely spoken language of USA")

    def type(self):
        print("USA is a developed country")

#object creation 
obj_ind = INDIA()
obj_usa = USA()

#common interface
for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()
    