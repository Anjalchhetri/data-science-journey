with open("expenses.txt","r",encoding="utf-8") as f:
    valid=[]
    invalid=[]
    total=0
    processed=0
    for i in f:
        try:
            j=int(i)
            if j<=0:
                raise ValueError("non-positive number")
        except (ValueError,TypeError):
            invalid.append(i.strip()) 
        else:
            total+=j
            valid.append(j)
        finally:
            processed+=1
print(processed)
print(len(valid))
print(len(invalid))
print(total)
if len(valid)==0:
    average="N/A"
    highest="N/A"
    lowest="N/A"
else:
    average=total/len(valid)
    highest=max(valid)
    lowest=min(valid)


with open("expense_report.txt", "w",encoding="utf-8") as f:
    f.write("========== DAILY EXPENSE REPORT ==========\n")
    f.write(f"total record:{processed}\n")
    f.write(f"valid record:{len(valid)}\n")
    f.write(f"invalid record:{len(invalid)}\n")
    f.write(f"total expenses:{total}\n")
    f.write(f"average expensesd:{average}\n")
    f.write(f"highest expenses:{highest}\n")
    f.write(f"lowest expenses:{lowest}\n")
    f.write("==============================================")

