master = {
    "salary":100
}

replica1 = master.copy()
replica2 = master.copy()

print("Before update")
print(master)
print(replica1)
print(replica2)

master["salary"] = 500

print("\nAfter update")

print(master)
print(replica1)
print(replica2)

