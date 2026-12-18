from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

password = "password123"

# Generate hash
hashed_password = password_hash.hash(password)

print("Original:", password)
print("Hashed:", hashed_password)

# Verify password
result = password_hash.verify(password, hashed_password)

print("Password matched:", result)