# GSTIN validation spec
A GSTIN is 15 chars: `NN AAAAA NNNN A N Z C`
- chars 1-2: state code, digits 01-37
- chars 3-12: PAN (5 letters, 4 digits, 1 letter)
- char 13: entity digit (1-9 or A-Z), not validated here beyond alnum
- char 14: always literal 'Z'
- char 15: checksum char (validate it is alphanumeric; full checksum optional)
Return True/False. Input may have surrounding whitespace; uppercase before check.
Non-string or wrong length -> False (never raise).
