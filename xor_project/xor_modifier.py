import argparse

def xor_mutation(input_file, output_file, mask, start=None, end=None):
    with open(input_file, "rb") as f:
        data = bytearray(f.read())
    
    start = start if start is not None else 0
    end = end if end is not None else len(data)
    
    for i in range(start, min(end, len(data))):
        data[i] ^= mask

    with open(output_file, "wb") as f:
        f.write(data)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="XOR Payload Mutator")
    parser.add_argument("--input", required=True, help="Fichier d'entrée")
    parser.add_argument("--output", required=True, help="Fichier de sortie")
    parser.add_argument("--mask", type=lambda x: int(x, 0), required=True, help="Masque XOR (ex: 0x04)")
    parser.add_argument("--start", type=int, help="Octet de départ")
    parser.add_argument("--end", type=int, help="Octet de fin")
    
    args = parser.parse_args()
    xor_mutation(args.input, args.output, args.mask, args.start, args.end)
    print(f"Fichier modifié enregistré : {args.output}")
