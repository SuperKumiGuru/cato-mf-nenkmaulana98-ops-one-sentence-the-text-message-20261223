# Unsent text: watching someone almost reach out on a phone and then stop
import os

def main():
    message = (
        "You pulled your phone out on Saturday like you were gonna text me and then "
        "you just put it back in your pocket — I still wonder what you wrote and deleted"
    )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(message + "\n")

if __name__ == "__main__":
    main()
