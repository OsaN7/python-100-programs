import re

def camel_to_snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()

def snake_to_camel(name):
    first, *rest = name.split("_")
    return first + "".join(word.capitalize() for word in rest)

print(camel_to_snake("myVariableName"))
print(snake_to_camel("my_variable_name"))
