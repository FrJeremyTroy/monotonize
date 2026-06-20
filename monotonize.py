def monotonize(orig_string):
	import unicodedata
	index = 0 # sets index to keep track of where we are when iterating through the string.
	new_string = "" # initializes the monotonized string that will be constructed and returned.
	
	# alpha:
	alpha = ["ἀ", "ἁ", "ᾱ", "ᾰ", "ᾳ", "ᾀ", "ᾁ"]
	alpha_cap = ["Ἀ", "Ἁ", "Ᾱ", "Ᾰ"]
	alpha_lower_accent = ["ά", "ὰ", "ᾶ", "ἄ", "ἂ", "ἆ", "ἅ", "ἃ", "ἇ", "ᾴ", "ᾲ", "ᾷ", "ᾄ", "ᾂ", "ᾆ", "ᾅ", "ᾃ", "ᾇ"]
	alpha_cap_accent = ["Ά", "Ὰ", "Ἄ", "Ἂ", "Ἆ", "Ἅ", "Ἃ", "Ἇ"]
	
	# epsilon:
	epsilon = ["ἐ", "ἑ", "ἐ"]
	epsilon_cap = ["Ἐ", "Ἑ"]
	epsilon_lower_accent = ["έ", "ὲ", "ἔ", "ἒ", "ἕ", "ἓ"]
	epsilon_cap_accent = ["Έ", "Ὲ", "Ἔ", "Ἒ", "Ἕ", "Ἓ"]

	# eta:
	eta = ["ἡ", "ἠ", "ἡ", "ῃ", "ᾐ", "ᾑ", "ἡ"]
	eta_cap = ["Ἠ", "Ἡ"]
	eta_lower_accent = ["ή", "ὴ", "ῆ", "ἤ", "ἢ", "ἦ", "ἥ", "ἣ", "ἧ", "ῄ", "ῂ", "ῇ", "ᾔ", "ᾒ", "ᾖ", "ᾕ", "ᾓ", "ᾗ"]
	eta_cap_accent = ["Ή", "Ὴ", "Ἤ", "Ἢ", "Ἦ", "Ἥ", "Ἣ", "Ἧ"]

	# iota:
	iota = ["ἰ", "ἱ", "ῑ", "ῐ"]
	iota_cap = ["Ἰ", "Ἱ", "Ῑ", "Ῐ"]
	iota_lower_accent = ["ί", "ὶ", "ῖ", "ἴ", "ἲ", "ἶ", "ἵ", "ἳ", "ἷ"]
	iota_cap_accent = ["Ί", "Ὶ", "Ἴ", "Ἲ", "Ἶ", "Ἵ", "Ἳ", "Ἷ"]
	iota_accent_diaresis = ["ΐ", "ῒ", "ῗ"]

	# omikron:
	omikron = ["ὀ", "ὁ", "ὁ"]
	omikron_cap = ["Ὀ", "Ὁ"]
	omikron_lower_accent = ["ό", "ὸ", "ὄ", "ὂ", "ὅ", "ὃ"]
	omikron_cap_accent = ["Ό", "Ὸ", "Ὄ", "Ὂ", "Ὅ", "Ὃ"]

	# ypsilon:
	ypsilon = ["ὐ", "ὑ", "ῡ", "ῠ"]
	ypsilon_cap = ["Ὑ", "Ῡ", "Ῠ"]
	ypsilon_lower_accent = ["ύ", "ὺ", "ῦ", "ὔ", "ὒ", "ὖ", "ὕ", "ὓ", "ὗ"]
	ypsilon_cap_accent = ["Ύ", "Ὺ", "Ὓ", "Ὗ", "Ὓ", "Ὕ"]
	ypsilon_accent_diaresis = ["ΰ", "ῢ", "ῧ"]

	# omega:
	omega = ["ὠ", "ὡ", "ῳ", "ᾠ", "ᾡ"]
	omega_cap = ["Ὠ", "Ὡ"]
	omega_lower_accent = ["ῶ", "ώ", "ὼ", "ῶ", "ὤ", "ὢ", "ὦ", "ὥ", "ὣ", "ὧ", "ῴ", "ῲ", "ῷ", "ᾤ", "ᾢ", "ᾦ", "ᾥ", "ᾣ", "ᾧ"]
	omega_cap_accent = ["Ώ", "Ὼ", "Ὤ", "Ὢ", "Ὦ", "Ὥ", "Ὣ", "Ὧ"]

	# rho:
	rho = ["ῤ", "ῥ"]
	rho_cap = ["Ῥ"]

	string = unicodedata.normalize("NFC", orig_string) # converts decomposed polytonic Greek (NFD) to precomposed (NFC)

	for letter in string:
		#alpha:
		if string[index] in alpha_cap_accent:
			new_string += "Ά"
		elif string[index] in alpha_lower_accent:
			new_string += "ά"
		elif string[index] in alpha_cap:
			new_string += "Α"
		elif string[index] in alpha:
			new_string += "α"

		#epsilon:
		elif string[index] in epsilon_cap_accent:
			new_string += "Έ"
		elif string[index] in epsilon_lower_accent:
			new_string += "έ"
		elif string[index] in epsilon_cap:
			new_string += "Ε"
		elif string[index] in epsilon:
			new_string += "ε"

		#eta:
		elif string[index] in eta_cap_accent:
			new_string += "Ή"
		elif string[index] in eta_lower_accent:
			new_string += "ή"
		elif string[index] in eta_cap:
			new_string += "Η"
		elif string[index] in eta:
			new_string += "η"

		#iota:
		elif string[index] in iota_cap_accent:
			new_string += "Ί"
		elif string[index] in iota_lower_accent:
			new_string += "ί"
		elif string[index] in iota_cap:
			new_string += "Ι"
		elif string[index] in iota:
			new_string += "ι"
		elif string[index] in iota_accent_diaresis:
			new_string += "ΐ"

		#omikron:
		elif string[index] in omikron_cap_accent:
			new_string += "Ό"
		elif string[index] in omikron_lower_accent:
			new_string += "ό"
		elif string[index] in omikron_cap:
			new_string += "Ο"
		elif string[index] in omikron:
			new_string += "ο"

		#ypsilon:
		elif string[index] in ypsilon_cap_accent:
			new_string += "Ύ"
		elif string[index] in ypsilon_lower_accent:
			new_string += "ύ"
		elif string[index] in ypsilon_cap:
			new_string += "Υ"
		elif string[index] in ypsilon:
			new_string += "υ"
		elif string[index] in ypsilon_accent_diaresis:
			new_string += "ΰ"

		#omega:
		elif string[index] in omega_cap_accent:
			new_string += "Ώ"
		elif string[index] in omega_lower_accent:
			new_string += "ώ"
		elif string[index] in omega_cap:
			new_string += "Ω"
		elif string[index] in omega:
			new_string += "ω"

		#rho:
		elif string[index] in rho_cap:
			new_string += "Ρ"
		elif string[index] in rho:
			new_string += "ρ"

		else:
			new_string += string[index]
		index += 1 # advances the index to the next letter in the string
	return new_string

# test run:
print(monotonize(input("Enter a polytonic Greek string: ")))