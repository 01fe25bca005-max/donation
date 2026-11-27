def donor_eligible(age, weight):
    return 18 <= age <= 65 and weight >= 50


if __name__ == "__main__":
    age = int(input("Enter age: "))
    weight = float(input("Enter weight in kg: "))
    print("Eligible for blood donation:", "Yes"
           if donor_eligible(age, weight) else "No")