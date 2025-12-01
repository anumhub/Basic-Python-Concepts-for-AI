it = 4

while it > 1:
    print(it) # it will run to infinite
    it = it - 1

print("while loop execution is done")

kit=5

while kit>1:
    if kit !=3:
        print(kit)

    kit = kit - 1

print("break example --------------")
kat= 6
while kat>0:
    if kat == 3:
        break # halt the execution
    print(kat)

    kat=kat - 1

print("continue  example-------------")
# when we try to stop current iteration , start from next iteration

faa=10
while faa>1:
    if faa == 9:
        faa= faa -1
        continue
    print(faa)

    faa=faa - 1