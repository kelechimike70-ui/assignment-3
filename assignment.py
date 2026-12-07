
# ==========================================
# PYTHON ASSIGNMENT: QUESTIONS 1 - 5
# ==========================================


# QUESTION 1: PRODUCT CODES AND STRING LENGTH

print("\n========== QUESTION 1 ==========")

# First inventory feed
productCode1 = "ABA-LEATHER-" + "SHOES-2026"

# Second inventory feed
prefix = "RAD5"
suffix = " TECH-HUB"

productCode2 = prefix + suffix

# Calculate character lengths
length1 = len(productCode1)
length2 = len(productCode2)

print(f"""
First Product Code: {productCode1}
Length: {length1} characters

Second Product Code: {productCode2}
Length: {length2} characters
""")


# QUESTION 2: NEGATIVE INDEXING AND STRING SLICING

print("\n========== QUESTION 2 ==========")

workspaceCode = "AbaTechWorkspace2026"

# Extract string sections
firstThree = workspaceCode[:3]
lastFour = workspaceCode[-4:]
middleSegment = workspaceCode[3:-4]

# Calculate lengths
length1 = len(firstThree)
length2 = len(lastFour)
length3 = len(middleSegment)

# Verify combined length
totalLength = length1 + length2 + length3
originalLength = len(workspaceCode)

print(f"""
Workspace Code: {workspaceCode}

First Three Characters: {firstThree}
Last Four Characters: {lastFour}
Middle Segment: {middleSegment}

First Three Length: {length1}
Last Four Length: {length2}
Middle Segment Length: {length3}

Combined Length: {totalLength}
Original Length: {originalLength}
Verification: {totalLength == originalLength}
""")


# QUESTION 3: EXTRACTING INSTRUCTOR NAME

print("\n========== QUESTION 3 ==========")

banner = "Welcome to the Aba Tech Workshop\nSession: Python Engineering\nInstructor: Chinedu"

# Extract instructor name using negative slicing
instructorName = banner[-7:]

# Calculate banner length
totalBannerLength = len(banner)

print(f"""
Instructor Name: {instructorName}
Total Banner Length: {totalBannerLength} characters
""")


# QUESTION 4: USERNAME AND SECURITY TOKEN

print("\n========== QUESTION 4 ==========")

username = "ChineduAbaHub"

# Extract first and last characters
firstCharacter = username[0]
lastCharacter = username[-1]

# Create security token
securityToken = firstCharacter + lastCharacter

# Extract middle section
middleSlice = username[1:-1]

# Verify middle slice length
verification = len(middleSlice) == len(username) - 2

print(f"""
Username: {username}
First Character: {firstCharacter}
Last Character: {lastCharacter}
Security Token: {securityToken}

Middle Slice: {middleSlice}
Middle Slice Length: {len(middleSlice)}
Username Length: {len(username)}

Verification: {verification}
""")


# QUESTION 5: STRING IMMUTABILITY AND ERROR HANDLING

print("\n========== QUESTION 5 ==========")

profileTag = "Aba-Leather-Hub"

print("Original Profile Tag:", profileTag)

try:
    # Attempt to modify a string directly
    profileTag[0] = "X"

except TypeError as error:
    print("Error Occurred:", error)

# Correct the string using slicing and concatenation
correctedTag = "X" + profileTag[1:]

print("Corrected Profile Tag:", correctedTag)


# ==========================================
# END OF ASSIGNMENT
# ==========================================

print("\n========== ALL QUESTIONS COMPLETED ==========")
