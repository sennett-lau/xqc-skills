"""Night Market, a three-turn game. Run with python3 market.py."""

STALLS = {"tea": 2, "noodles": 3}


def play():
    coins = 0
    for bell in range(1, 4):
        print(f"Bell {bell}/3 | {coins} coins")
        choice = input("tea or noodles? ").strip().lower()
        while choice not in STALLS:
            choice = input("Try tea or noodles: ").strip().lower()
        coins += STALLS[choice]
    print(f"Market closed. {coins} coins.")


if __name__ == "__main__":
    play()
