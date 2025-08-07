questions = [ 
   [ "Who was the first Prime Minister of India ?", "A. Sardar Vallabhbhai Patel","B. Jawaharlal Nehru", "C. Mahatma Gandhi" ,"D. Rajendra Prasad", "B"],
   [ "Which river is known as the ""Ganga of the South"" ?", "A. Krishna", "B. Yamuna", "C. Godavari", "D. Kaveri", "C"],
   [ "Who wrote the Indian national anthem, ""Jana Gana Mana"" ?", "A. Bankim Chandra Chatterjee", "B. Rabindranath Tagore", "C. Subhash Chandra Bose", "D. Sarojini Naidu", "B"],
   [ "Which Indian city is known as the ""Pink City"" ?", "A. Jaipur", "B. Jodhpur", "C. Udaipur", "D. Bikaner", "A"],
   [ "In which year did India become a republic ?","A. 1947","B. 1948","C. 1950","D. 1952", "C"],
   [ "Which is the highest civilian award in India ?", "A. Padma Shri", "B. Padma Bhushan", "C. Bharat Ratna", "D. Param Vir Chakra", "C"],
   [ "Which state is the largest in India by area ?", "A. Maharashtra", "B. Rajasthan", "C. Uttar Pradesh", "D. Madhya Pradesh", "B"],
   [ "Who was known as the ""Missile Man of India""?", "A. Rakesh Sharma", "B. Vikram Sarabhai", "C. A.P.J. Abdul Kalam", "D. Homi Bhabha", "C"],
   [ "Which Indian festival is known as the ""Festival of Lights"" ?", "A. Holi", "B. Diwali", "C. Dussehra", "D. Eid", "B"],
   [ "What is the name of the currency used in India ?", "A. Dollar", "B. Rupee", "C. Taka", "D. Peso", "B"],
   [ "Which Indian cricketer is known as the ""Master Blaster"" ?", "A. Virat Kohli", "B. Kapil Dev", "C. Rahul Dravid", "D. Sachin Tendulkar", "D"],
   [ "Which place is called the ""Silicon Valley of India"" ?" ,  "A. Mumbai", "B. Hyderabad", "C. Chennai", "D. Bengaluru", "D"],
   [ "Who was the first woman Prime Minister of India ?", "A. Pratibha Patil", "B. Sonia Gandhi", "C. Indira Gandhi", "D. Sarojini Naidu", "C"],
   [ "Where is the headquarters of ISRO located ?", "A. Hyderabad", "B. Bengaluru", "C. Chennai", "D. Thiruvananthapuram", "B"],
   [ "Which monument is a UNESCO World Heritage Site and one of the New 7 Wonders of the World ?", "A. India Gate", "B. Red Fort", "C. Taj Mahal", "D. Qutub Minar", "C"],
   [ "Who gave the slogan Give me blood, and I will give you freedom ?", "A. Mahatma Gandhi", "B. Jawaharlal Nehru", "C. Bhagat Singh", "D. Subhash Chandra Bose", "D"]
]
flag=True
level = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000, 70000000]

while(flag):
    print("!!! Welcome to KBC !!!\n")
    amt =0    
    user = input("Enter your name : ")
    for i in range(len(questions)):
        q = questions[i]
        print("\nThe amount you have now is Rs.",amt)
        print()
        print(f"{user} your question: \n{i+1}. {q[0]}\n")
        print(q[1],q[2], sep="          ")
        print(q[3],q[4], sep="          ")
        print()
        ans = input("Enter your answer (A, B, C, D) : ")
        ans =ans.upper()
        if (ans == q[5]):
            print("\nCorrect answer")
            amt = level[i]
            if (level[i]==70000000):
                print("\n!!! You win this game !!!")
                amt= 70000000
                break
        else:
            print("!!! Incorrect answer !!!")
            if (320000>level[i]>10000):
                amt=10000
                break
            elif (level[i]>320000):
                amt=320000
                break
            else:
                amt=0
                break
        print()
    print(f"\n{user} money you will take it to your home is Rs.{amt}")
    choice = input("\nDo you want to play again (Y/N) : ")
    if (choice.upper() == "Y"):
        flag = True
    else:
        flag=False
        print("\nThanks For Playing\n")
