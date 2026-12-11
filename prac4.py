def xor(a, b):
    # XOR of two bit strings (of equal length, ignoring the leading bit)
    result = []

    for i in range(1, len(b)):
        result.append('0' if a[i] == b[i] else '1')

    return ''.join(result)


def mod2div(dividend, divisor):
    pick = len(divisor)
    tmp = dividend[0:pick]

    while pick < len(dividend):
        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0' * pick, tmp) + dividend[pick]

        pick += 1

    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0' * pick, tmp)

    return tmp  # This is the remainder


def encode_data(data, generator):
    l_gen = len(generator)

    appended_data = data + '0' * (l_gen - 1)
    remainder = mod2div(appended_data, generator)

    codeword = data + remainder

    return codeword, remainder


def check_data(codeword, generator):
    remainder = mod2div(codeword, generator)

    return remainder


if __name__ == '__main__':

    data = input('Enter data bits: ').strip()
    generator = input('Enter generator (divisor) bits: ').strip()

    # ---- Sender side ----
    codeword, crc = encode_data(data, generator)

    print(f'\nAugmented data (data + zeros): {data + "0" * (len(generator) - 1)}')
    print(f'CRC (remainder) = {crc}')
    print(f'Data to be transmitted (data + CRC) = {codeword}')

    # ---- Receiver side ----
    remainder = check_data(codeword, generator)

    print(f'\nReceiver-side remainder = {remainder}')

    if int(remainder, 2) == 0:
        print('Result: No error detected. Data is correct.')
    else:
        print('Result: Error detected in received data!')