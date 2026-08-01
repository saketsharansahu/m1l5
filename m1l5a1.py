#weather outfit picker

temperature = int(input("enter temperature"))
if temperature > 20:
    outfit = "t-shirt"
else:
    outfit = "jacket"

rain = input("is it raining? (yes/no)")
if rain == "yes":
    print("wear a raincoat")

wind = int(input("enter wind speed"))
if wind >20:
    wind_breaker = "yes"
else:
    wind_breaker = "no"

puddles = input("are there puddles? (yes/no)")
if puddles == "yes":
    shoes = "boots"
else:
    shoes = "sneakers"

print("you should wear a " + outfit + "and" + " " + shoes)
