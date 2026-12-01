def add_item(items, item):
items.append(item)
return items

def remove_item(items, item):
if item in items:
items.remove(item)
return items

def get_stats(items):
return f"Кількість елементів: {len(items)}, список: {items}"

if __name__ == "__main__":
tasks = []
add_item(tasks, "Вивчити Git")
add_item(tasks, "Зробити практичну")
print(get_stats(tasks))
remove_item(tasks, "Вивчити Git")
print(get_stats(tasks))
