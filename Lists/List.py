task = ["Learn Python", "Commit on Github", "Revise Notes"]
task.append("Sleep Early")

for i , task in enumerate(task, start = 1 ):
    print(f"{i}. {task}")
    
print("Total Task :",len(task))
print("First task :", task[0])