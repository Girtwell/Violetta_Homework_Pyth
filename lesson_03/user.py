class User:
    def __init__(self, first_name, last_name):
        self.username = first_name
        self.username2 = last_name
        print("Привет!")

    def sayName(self):
        print ("Имя: ", self.username)

    def sayName2(self):
        print ("Фамилия: ", self.username2)

    def sayName12(self):
        print ("Имя и фамилия: ", self.username, self.username2)


