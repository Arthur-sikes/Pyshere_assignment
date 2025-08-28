def calculate_voltage(current,ressistance):
	volt = current * ressistance
	return volt
def main():
	print("\t\t\tVOLTAGE CALCULATOR")
	while True:
		current = int(input("Enter current :"))
		ressistance = int(input("Enter Ressistance :"))
		volt = calculate_voltage(current,ressistance)
		print("The voltage is : {}v".format(volt))
		cont = input("Continue? (y/n):")
		if cont == "n":
			print("Byeee")
			break
		else:
			continue
main()