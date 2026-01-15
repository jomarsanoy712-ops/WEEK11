import os
import time
import csv

basepath = os.path.dirname(os.path.abspath(__file__))
csv_folder = os.path.join(basepath, "resources")
csv_path = os.path.join(csv_folder, "firstcsv.csv")

print(csv_path)

csv_data = [] #empty list

with open(csv_path, mode='r', newline='') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
        csv_data.append(row) #add list


print("------------------")
print(csv_data[2])

csv_new_data = []
for row in csv_data:
    csv_new_data.append([row[1], row[5]])

print(csv_new_data)
with open(os.path.join(csv_folder, "firstcsv.csv"), mode='w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(csv_new_data)