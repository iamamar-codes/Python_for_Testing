emp_id=[101,102,103,104]
names=["Rani","Sita","gita","Maya"]

res= dict(zip(emp_id,names))
print(res)

sal=[800,200,500,100]
add=["BTM","KORMANGLA","HSR","JP NAGAR"]

# res1= dict(zip(emp_id,names,sal,add))
# print(res1)

info=list(zip(names,sal,add))
res2=dict(zip(emp_id,info))
print(res2)