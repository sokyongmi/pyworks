import pickle

data1 ={
"이름":"소경미",
"점수":[100,95,80,77]
}

with open("output\data1.pk1","wb") as f1:
    pickle.dump(data1, f1)

with open("output\data1.pk1","rb") as f2:
    loaded=pickle.load(f2)

print(loaded)
print(type(loaded))