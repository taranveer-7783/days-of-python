bidders = {}

while True:
    name = input("Enter your name: ")
    bid = int(input("Enter your bid: "))

    bidders[name] = bid

    more = input("Are there more bidders? (yes/no): ").lower()

    if more == "no":
        break

    print("\n" * 100)   # Clears the previous bidder's screen

highest_name = max(bidders, key=bidders.get)
highest_bid = bidders[highest_name]

print(f"The winner is {highest_name} with a bid of ${highest_bid}.")