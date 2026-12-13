"""Try: python3 190_argparse_greeter.py Asha --times 2 --shout"""
import argparse

parser = argparse.ArgumentParser(description="Greet someone")
parser.add_argument("name", nargs="?", default="world")
parser.add_argument("-t", "--times", type=int, default=1)
parser.add_argument("--shout", action="store_true")
args = parser.parse_args()

message = f"Hello, {args.name}!"
if args.shout:
    message = message.upper()
for _ in range(args.times):
    print(message)
