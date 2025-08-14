import file


def main():
    cars = [
        {"Brand": "Toyota", "Model": "Corolla", "Year": 2020},
        {"Brand": "Honda", "Model": "Civic", "Year": 2019},
        {"Brand": "Ford", "Model": "Focus", "Year": 2018},
    ]

    file.write_expenses(cars)


if __name__ == "__main__":
    main()
