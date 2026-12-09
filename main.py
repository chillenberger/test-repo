
def test_func(): 
  x = 20
  if x == 1: 
    print("1")  
  if x == 2: 
    print("2")

  match x: 
    case 1: 
      print(1)
    case 3:
      print(2)

# new stuff 2

test_func()
