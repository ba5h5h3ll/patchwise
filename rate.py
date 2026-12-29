def rate(score):
    if score >= 9:
        return "CRITICAL"
    return "not critical"

print(rate(9))
print(rate(8.9))
