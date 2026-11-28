import argparse

parser = argparse.ArgumentParser(
    description="Programa para somar dois números"
)

parser.add_argument("num1", type=int)
parser.add_argument("num2", type=int)

args = parser.parse_args()

resultado = args.num1 + args.num2

print(resultado)