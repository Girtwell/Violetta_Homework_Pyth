def month_to_season(num):
    if (1 <= num <= 2) or (num == 12):
        print("Зима")
    elif (3 <= num <=5):
        print("Весна")
    elif (6 <= num <=8):
        print("Лето")
    elif (9 <= num <=11):
        print("Осень")
    else:
        print("Месяца с таким номером не существует")

num = int(input("Введите номер месяца:"))
month_to_season(num)
