#stock portfolio tracker

prices = { "AAPL":120,
            "TSLA":340,
            "MCSFT":540,
            "GOOGL":590,
            "AMZON":342,
        }
print("== Stock portfolio tracker == ")
print("Stocks:",",".join(prices.keys()))
print()
total = 0

while True :

      symbol = input("Enter stocks or ('done'):").upper()
      
      if symbol == "DONE":
          break
      if symbol not in prices:
          print("Stock not found.Try Again.")
          continue

      qty = int(input (f"quantity of {symbol}: "))
      value = prices[symbol]*qty
      total += value
      print(f" {symbol}*{qty} = $ {value}\n" )

      
print(f"\ntoatl investment : ${total}\n")
        
 
 





     
