import re

file_name = 'chat_log.txt'
try:
    fhandle = open(file_name)
except:
    print("Unable to find file")
    quit()

names_count = dict()
hours_count = dict()

for line in fhandle:
    line = line.rstrip()
    hour_list =  re.findall(r'^\[([0-9]+):', line)
    if len(hour_list) > 0:
        hour_string = hour_list[0]
        hour_number = int(hour_string)
        hours_count[hour_number] = hours_count.get(hour_number, 0) + 1

    name_list = re.findall(r'<(\S+)>', line)
    if len(name_list) > 0:
        name = name_list[0]
        names_count[name] = names_count.get(name, 0) + 1 

sorted_names = list()

for name, count in names_count.items():
    name_tup = count, name
    sorted_names.append(name_tup)
sorted_names.sort(reverse=True)
top_count, top_name = sorted_names[0]
print("Most Active User:", top_name, "with", top_count, "messages")

sorted_hours = list()
    
for hour, count in hours_count.items():
    hour_tup = count, hour
    sorted_hours.append(hour_tup)
sorted_hours.sort(reverse=True)
top_count, top_hour = sorted_hours[0]
print("Busiest Hour:", top_hour, "o'clock with", top_count, "messages.")
