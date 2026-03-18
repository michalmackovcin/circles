# def average_value(values, round_to=2):
#     return round(sum(values) / len(values), round_to)
#
#
# print(average_value([1200, 980, 1430]))       # round_to=2
# print(average_value([1200, 980, 1430], 1))    # round_to=1
#
#
#
# def convert_coins(value, from_currency, to_currency):
#     if from_currency == "gold" and to_currency == "gems":
#         return value / 100
#     if from_currency == "gems" and to_currency == "gold":
#         return value * 100
#     return value
#
#
# print(convert_coins(2500, "gold", "gems"))


# def basic_stats(values):
#     return min(values), max(values), round(sum(values) / len(values), 2)
#
#
# min_v, max_v, avg_v = basic_stats([1200, 980, 1430, 1600, 890])
# print(min_v, max_v, avg_v)


def analyze_password(
    password,
    min_length=8,
    has_digit=True,
    has_upper=True,
    has_symbol=False,
    banned_words=None
):
    if banned_words is None:
        banned_words=["heslo", "password", "1,2,3,4"]
    rules_total=0
    rules_passed=0
    missing_rules=[]
    symbols=set("!@#$%^&*()-_=+[]{};:,.?")
    rules_total+=1
    if len(password)>=min_length:
        rules_passed+=1
    else:
        missing_rules.append("min_length")
    if has_digit:
        rules_total+=1
        if any(c.isdigit() for c in password):
            rules_passed += 1
        else:
            missing_rules.append("digit")
    if has_upper:
        rules_total+=1
        if any(c.isupper()for c in password):
            rules_passed+=1
        else:
            missing_rules.append("upper")
    if has_symbol:
        rules_total += 1
        if any(c in symbols for c in password):
            rules_passed += 1
        else:
            missing_rules.append("symbol")
    rules_total += 1
    lowered = password.lower()
    if any(word in lowered for word in banned_words):
        missing_rules.append("banned_word")
    else:
        rules_passed += 1
    is_strong = rules_passed == rules_total
    score_percent = int((rules_passed / rules_total) * 100)

    return is_strong, score_percent, missing_rules
print(analyze_password("Abc12345!"))
print("→ Méně čitelné – není jasné, co jednotlivé hodnoty znamenají bez znalosti pořadí parametrů.\n")

# 2. mix pozičních a pojmenovaných
print(analyze_password("Abc12345!"))
print("→ Lepší čitelnost – část je zkrácená pozičně, ale důležitý parametr je pojmenovaný.\n")

# 3. vypnutý symbol
print(analyze_password("Abc12345"))
print("→ Velmi čitelné – jasně vidíme, že symbol není vyžadován.\n")

# 4. vlastní banned_words
print(analyze_password("Admin123!"))
print("→ Přehledné – vlastní seznam je explicitně uveden, což zvyšuje kontrolu nad funkcí.\n")





