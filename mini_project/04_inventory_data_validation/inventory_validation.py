
valid=[]
invalid=[]
total=0
processed=0
quantities = ["25", "abc", "40", None, "-5", "0", "15", "10", "30"]
for i in (quantities):
        try:
            j=int(i)
            if j<=0:
                raise ValueError("rejected zero and negative value")
    
        except (ValueError,TypeError):
            invalid.append(i)
        else:
               total+=j
               valid.append(j)

        finally:
             processed+=1
print("========== INVENTORY VALIDATION REPORT ==========")
print("valid quantities: ",valid)
print("invalid quantities: ",invalid)   
print("Total processed records: ",processed)
print("total number of validate quantity: ",len(valid))
print("total number of invalid quantity: ",len(invalid))
print("Total inventory recieved: ",total)
if len(valid)==0:
     print("average quantity  recieved:N/A")
else:
    print("average quantity recieved: ",total/len(valid))
print("======================================================")
print("program finished")