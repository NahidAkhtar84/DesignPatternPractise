import copy

class Item:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def clone(self):
        return copy.deepcopy(self)
    

# Example usage
original_item = Item("Sword", 100)
cloned_item = original_item.clone()

print(f"Original Item: {original_item.name}, Value: {original_item.value}")
print(f"Cloned Item: {cloned_item.name}, Value: {cloned_item.value}")

# Modifying the cloned item to show they are independent
cloned_item.name = "Shield"
print(f"After modification:")
print(f"Original Item: {original_item.name}, Value: {original_item.value}")
print(f"Cloned Item: {cloned_item.name}, Value: {cloned_item.value}")