def rate(score):
    if score >= 9:
        return "CRITICAL"
    elif score >= 7:
        return "HIGH"
    elif score >= 4:
        return "MEDIUM"
    elif score > 0:
        return "LOW"
    return "NONE"


print(rate(9))
print(rate(8.9))
print(rate(5))
print(rate(2))
print(rate(0))
