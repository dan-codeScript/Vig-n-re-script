def vigenere_decrypt(ciphertext, key):
    plaintext = []
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            # Position de la lettre chiffrée (0–25)
            c = ord(char.upper()) - ord('A')
            # Position de la lettre de la clé
            k = ord(key[key_index % len(key)]) - ord('A')

            # Déchiffrement
            p = (c - k) % 26
            decrypted_char = chr(p + ord('A'))

            # Respect de la casse
            if char.islower():
                decrypted_char = decrypted_char.lower()

            plaintext.append(decrypted_char)
            key_index += 1
        else:
            # Espaces, ponctuation, retours à la ligne
            plaintext.append(char)

    return ''.join(plaintext)


ciphertext = """Gqfltwj emgj clgfv ! Aqltj rjqhjsksg ekxuaqs, ua xtwk
n'feuguvwb gkwp xwj, ujts f'npxkqvjgw nw tjuwcz
ugwygjtfkf qz uw efezg sqk gspwonu. Jgsfwb-aqmu f
Pspygk nj 29 cntnn hqzt dg igtwy fw xtvjg rkkunqf."""

key = "FCSC"

plaintext = vigenere_decrypt(ciphertext, key)
print(plaintext)

