import random

print("           *** Welcome to my game 'Lion or Twenty' ***")

# Ask from user to choose one of the mode
print("""There is two mode for playing :
1)-random.randint()
2)-random.random()""")

              



# Choice the user for play mode
choose1=int(input("-Choose one of the mode '1 or 2' :"))


# Work the loop
while True:

  mode1=random.randint(1,10)
  mode2=random.random()


  # Work the conditions
  if choose1==1:
    if mode1<=5:
      computer='Twenty'
    else:
      computer='Lion'

  elif choose1==2:
    if mode2<0.5:
      computer='Twenty'
    else:
      computer='Lion'

  else:
    print("\n              << Please ,respect the game rules >>")
    exit()  





  # Choice the user between 'lion' or 'twenty'
  choose2=input("-You choose 'Lion' or 'Twenty':\n--> ").capitalize()
  if choose2==computer:
    print("                 -<< Great ,you win >>-")
    # If the user win ,stop the loop
    break

  elif choose2 not in ["Twenty" , "Lion"]:
    print(" Your choice is false.")
    input("Enter press for playing again...\n")

  else :
    print(f"\n You lost.\n The computer choice :'{computer}'\n")





