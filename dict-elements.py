1#
words = {
    "boolean": "mantiqiy qiymat",
    "float": "o'nlik son",
    "for":"biror amalni qayta-qayta bajarish tsikli",
    "if":"shartlarni tekshirish operatori",
    "integer": "butun son."
    
}

print("Python izohli lug'ati (Alifbo tartibida)\n")

for key in sorted(words.keys()):
    print(f"{key.title()}: {words[key]}") 

2#
countries_capitals = {
    "USA": "Washington D.C.",
    "UK": "London",
    "France": "Paris",
    "Germany": "Berlin",
    "Japan": "Tokyo",
    "South Korea": "Seoul",
    "Uzbekistan": "Tashkent",
    "Turkey": "Ankara",
    "Canada": "Ottawa",
    "Italy": "Rome"
}

print("World Countries and Capitals")

for country in sorted(countries_capitals.keys()):
    capital = countries_capitals[country]
    print(f"{country}: {capital}")

    
