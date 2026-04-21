raw_guests = ["  adam  ", "  beTH ", " charlie", "DEBORAH  "]
cleanedGuestList = list()

for name in raw_guests:
    clean_name = name.strip().capitalize()
    cleanedGuestList.append(clean_name)

finalString = ", ".join(cleanedGuestList)
print(finalString)
