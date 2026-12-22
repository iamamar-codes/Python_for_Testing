from itertools import zip_longest
names=["virat","rohit","dhoni","ABD"]
jersy_no=[18,45,7,17]
country=["London","IND","IND","SA"]
IPL_team=["RCB","MI","CSK","RCB"]
country=["London","IND","IND","SA"]
IPL_team=["RCB","MI","CSK","RCB"]

res=list(zip(names,jersy_no,country,IPL_team))
print(res)


names=["virat","rohit","dhoni","ABD"]
jersy_no=[18,45,7,17]
country=["London","IND","IND","SA"]
country=["London","IND","IND"]
IPL_team=["RCB","MI"]

res=list(zip(names,jersy_no,country,IPL_team))
print(res)


names=["virat","rohit","dhoni","ABD"]
jersy_no=[18,45,7,17]
country=["London","IND","IND","SA"]
country=["London","IND","IND"]
IPL_team=["RCB","MI"]

res=list(zip_longest(names,jersy_no,country,IPL_team,fillvalue="#"))
print(res)