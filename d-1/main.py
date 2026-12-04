num = []

with open('input.txt', 'r') as file:
      for line in file:
            num.append(int(line))

print(num)


frequency = {}
for n in num:
      if n in frequency:
            frequency[n] += 1
      else:
            frequency[n] = 1

print(frequency)



sorting = sorted(
      frequency.items(),
      key=lambda x: x[1],
      reverse= False
)
print(sorting)


top_3 = sorting[:3]
print(top_3)


multiplication = 1
for n in top_3:
      multiplication *= n[0]
print(multiplication)


print("Final Answer:", multiplication)