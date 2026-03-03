time = "1h 45m,360s,25m,30m 120s,2h 60s"
lst_time = time.split(",")
sum = 0

for i in lst_time:
    lst_time1 = (
        i.replace("h", "*60").replace("s", "/60").replace("m", "").replace(" ", "+")
    )
    sum += eval(lst_time1)
print(int(sum))
