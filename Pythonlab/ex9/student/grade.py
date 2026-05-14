def assign_grade(total_score, max_possible):
    percentage=(total_score/max_possible)*100

    if percentage>=90:
        return "A"
    elif percentage>=80:
        return "B"
    elif percentage>=70:
        return "C"
    elif percentage>=60:
        return "D"
    else:
        return "FAIL"