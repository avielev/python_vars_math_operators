#2
agent_name = "yoni"
mission_code = 1234
distance_to_target = 12.412
mission_active_status = True
#3
print(f" name :{agent_name}, active : {mission_active_status}, code : {mission_code}, distance :{distance_to_target} KM ")
#4
print(type(agent_name))
print(type(mission_active_status))
print(type(mission_code))
print(type(distance_to_target))
#5
full_distance = distance_to_target * 2
print(f"{full_distance} full distance")
#6
fuel_usage_per_km = 3
fuel_used = fuel_usage_per_km * full_distance
print(f"{fuel_used} liters for full distance" )
#7
total_fuel = 150
print(f"{total_fuel - fuel_used} liters remaining in the tank")
#8
countdown = int(input("how much seconds until mission starts? "))
hours = countdown // 3600
minutes_remain = countdown % 3600
minutes = minutes_remain //60
seconds_remain = minutes_remain % 60
print(f"countdown :  {hours}:{minutes}:{seconds_remain} hours.")
#9
convert_km_miles = float(input("how much km ? "))
miles = (convert_km_miles * 0.627271)
print(f"the amount of miles are {miles}")
#10
print(agent_name)
agent_name= input("what is the agent new name ")
print(agent_name)