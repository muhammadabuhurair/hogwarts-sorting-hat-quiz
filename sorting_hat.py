gryffindor_score = 0
ravenclaw_score = 0
hufflepuff_score = 0
slytherin_score = 0
print("Q1,Do you like Dawn or Dusk?")
answerof1=int(input("Answer for Question1:"))
print("Enter 1 for Dawn")
print("Enter 2 for Dusk")
if answerof1==1:
  gryffindor_score += 1
  ravenclaw_score += 1
elif answerof1==2:
  hufflepuff_score +=1
  slytherin_score +=1 
else:
  print("Wrong input") 
print("Q2) When I’m dead, I want people to remember me as:")
print(" 1) The Good")
print("2) The Great")
print("3) The Wise")
print(" 4) The Bold")
answerof2=int(input("Enter 1to4:"))
if answerof2==1:
  hufflepuff_score +=2 
elif answerof2==2:
  slytherin_score +=2   
elif answerof2==3:
  ravenclaw_score +=2
elif answerof2==4:
  gryffindor_score +=2 
else:
  print("Wrong input.")
print("Q3) Which kind of instrument most pleases your ear?")
print("1) The violin")
print("2) The trumpet")
print("3) The piano")
print("4) The drum")

answerof3=int(input("Enter option 1 to 4:"))
if answerof3 ==1:
  slytherin_score +=4
elif answerof3 ==2:
  hufflepuff_score +=4
elif answerof3==3:
  ravenclaw_score +=4
elif answerof3==4:
  gryffindor_score +=4
else:
  print("Wrong input.")

max_score = max(gryffindor_score, ravenclaw_score, hufflepuff_score, slytherin_score)

# Check which house has the max score
if max_score == gryffindor_score:
    print("Gryffindor!")
elif max_score == ravenclaw_score:
    print("Ravenclaw!")
elif max_score == hufflepuff_score:
    print("Hufflepuff!")
elif max_score == slytherin_score:
    print("Slytherin!")
print("Gryffindor:", gryffindor_score)
print("Ravenclaw:", ravenclaw_score)
print("Hufflepuff:", hufflepuff_score)
print("Slytherin:", slytherin_score)             




             




