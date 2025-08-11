from smartphone import Smartphone

catalog = [
    Smartphone(marka = "Apple", model = "11", number = "+79111111111"),
    Smartphone(marka = "Samsung" , model = "15c", number = "+79222222222"),
    Smartphone(marka = "Xiaomi", model = "Redmi Note 14", number = "+79333333333"),
    Smartphone(marka = "Huawei", model = "ultra", number = "+79444444444"),
    Smartphone(marka = "Oppo", model = "A55", number = "+79555555555")
    ]

for phone in catalog:
    print(f"{phone.marka} - {phone.model}. {phone.number}")

