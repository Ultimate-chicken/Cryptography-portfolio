from des_constants import *
from des_keygen import get_round_keys
from des_shared import permutate


def encrypt(plaintext: str, key: int) -> str:
    """
    this function will encrypt a plaintext message using the DES algorithm.
    :param plaintext: str, message to be encrypted. Any text, encoded as UTF-8.
    :param key: int, 64-bit. DES key
    :return: str, encrypted message. Hexadecimal.
    """

    # convert plaintext to bytes and add padding
    data = pad(plaintext.encode("utf-8"))

    # get blocks from plaintext
    blocks = get_blocks(data)

    # get round-keys from key
    round_keys = get_round_keys(key)

    cipher_text_blocks = []
    for block in blocks:
        encrypted_block = encrypt_block(block, round_keys)
        cipher_text_blocks.append(encrypted_block)

    # convert blocks to bytes, then to hex so the result can be safely stored in a text file
    ciphertext = get_bytes_from_blocks(cipher_text_blocks).hex()

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    """
    this function will decrypt a ciphertext message using the DES algorithm
    :param ciphertext: str, message to be decrypted. Hexadecimal.
    :param key: int, 64 bit. DES key
    :return: str, resulting plaintext.
    """

    # convert hex ciphertext back to bytes
    data = bytes.fromhex(ciphertext.strip())

    # ciphertext must be made of full 64-bit blocks
    if len(data) == 0 or len(data) % 8 != 0:
        raise ValueError("Ciphertext length must be a non-zero multiple of 8 bytes.")

    # get blocks from ciphertext
    blocks = get_blocks(data)

    # get round-keys from key, in reverse order for decryption
    round_keys = get_round_keys(key)[::-1]

    plaintext_blocks = []
    for block in blocks:
        # decryption uses the same process as encryption, only with the round keys reversed
        decrypted_block = encrypt_block(block, round_keys)
        plaintext_blocks.append(decrypted_block)

    # convert blocks to bytes and remove padding
    data = unpad(get_bytes_from_blocks(plaintext_blocks))

    plaintext = data.decode("utf-8")

    return plaintext


def encrypt_block(block: list[int], round_keys: list[list[int]]) -> list[int]:
    """
    performs the DES encrypt operation on the specified block using the passed round keys
    :param block: list[int], 64 bits
    :param round_keys: list[list[int]]. 16 round keys, each 48 bits
    :return: list[int], 64 bits
    """

    # perform the initial permutation
    block = permutate(block, INITIAL_PERMUTATION)

    # split block into left and right half
    left_half = block[:32]
    right_half = block[32:]

    # complete 16 rounds
    for round_num in range(16):
        tmp = right_half

        # expand right half
        expanded_right = expand(right_half)

        # xor right half with round key
        xor_result = xor(expanded_right, round_keys[round_num])

        # perform substitution on right half
        substituted = substitute(xor_result)

        # perform permutation on right half
        permuted = permutate(substituted, PERMUTATION)

        # xor with left half
        right_half = xor(permuted, left_half)

        # the original right half becomes the new left half
        left_half = tmp

    # after all 16 rounds, concatenate the right and left half
    block = right_half + left_half

    # perform final permutation
    block = permutate(block, FINAL_PERMUTATION)

    return block


def pad(data: bytes) -> bytes: # (Nov 2026 improvement)
    """
    adds PKCS#7 padding. N bytes are added, each with the value N (1 to 8). 
    if the data is already a multiple of 8 bytes, a full block of padding is added
    :param data: bytes, message
    :return: bytes, padded message. Length is a multiple of 8
    """

    # number of bytes needed to fill the last block
    pad_len = 8 - (len(data) % 8)

    return data + bytes([pad_len] * pad_len)


def unpad(data: bytes) -> bytes: # (Nov 2026 improvement)
    """
    removes PKCS#7 padding 
    :param data: bytes, padded message
    :return: bytes, message without padding
    """

    # the last byte tells us how many padding bytes there are
    pad_len = data[-1]

    # check that the padding is valid and ff not, the key is most likely wrong
    if pad_len < 1 or pad_len > 8 or data[-pad_len:] != bytes([pad_len] * pad_len):
        raise ValueError("Invalid padding. Wrong key or corrupted ciphertext.")

    return data[:-pad_len]


def get_blocks(data: bytes) -> list[list[int]]:
    """
    separates data into blocks of 64-bits
    :param data: bytes, message. Length must be a multiple of 8
    :return: list[list[int]], list of blocks
    """

    blocks = []
    current_block = []
    for byte in data:
        # convert each byte into an array of bits
        byte_bits = [int(x) for x in bin(byte)[2:]]

        # add the bits to the current block with 0-padding to ensure a full byte (8 bits) is added
        current_block += [0] * (8 - len(byte_bits))
        current_block += byte_bits

        # append and start next block once the block size is 64
        if len(current_block) == 64:
            blocks.append(current_block)
            current_block = []

    return blocks


def get_bytes_from_blocks(blocks: list[list[int]]) -> bytes:
    """
    converts list of blocks into bytes
    :param blocks: list[list[int]], list of 64-bit blocks
    :return: bytes
    """

    result = bytearray()
    # for each block
    for block in blocks:
        # 8 bytes in each block
        for byte_num in range(8):
            byte_val = 0
            # 8 bits in each byte
            for bit_num in range(8):
                byte_val += block[byte_num * 8 + bit_num] * (2 ** (7 - bit_num))

            result.append(byte_val)

    return bytes(result)


def expand(block: list[int]) -> list[int]:
    """
    expands block using the expansion function for DES
    :param block: list[int], 32 bits
    :return: list[int], 48 bits
    """
    return permutate(block, EXPANSION, size=48)


def xor(barray1: list[int], barray2: list[int]) -> list[int]:
    """
    performs bitwise xor between two bit arrays. Must have same size.
    :param barray1: list[int]
    :param barray2: list[int]
    :return: list[int]
    """
    result = [barray1[i] ^ barray2[i] for i in range(len(barray1))]
    return result


def substitute(block: list[int]) -> list[int]:
    """
    performs the DES substitution step
    :param block: list[int], 48 bits
    :return: list[int], 32bits
    """

    result = []

    # get 6-bit chunks of block
    chunks = [block[i * 6: i * 6 + 6] for i in range(8)]

    for idx, chunk in enumerate(chunks):

        # convert to s-box index
        row = chunk[0] * 2 + chunk[5]
        col = chunk[1] * 8 + chunk[2] * 4 + chunk[3] * 2 + chunk[4]
        s_box_idx = row * 16 + col

        val = S_BOXES[idx][s_box_idx]

        # convert the result to 4 bits with 0-padding
        val_bin = [int(x) for x in bin(val)[2:]]
        val_bin = [0] * (4 - len(val_bin)) + val_bin

        result += val_bin

    return result
