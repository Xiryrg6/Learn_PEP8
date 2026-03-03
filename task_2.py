class UserData:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def print_info(self):
        print(f"User:{self.name}, Age:{self.age}")


def process_data(data_list):
    result = []
    for i in data_list:
        if i.age > 18:
            result.append(i.name.upper())
    return result