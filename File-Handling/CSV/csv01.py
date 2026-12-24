import csv
with open("text-file.csv", "w") as ptr:
    var = csv.writer(ptr)
    var.writerow(["eid","ename","esal"])
    var.writerows([[101,"peter",1000],[102,"Priya",800]])
