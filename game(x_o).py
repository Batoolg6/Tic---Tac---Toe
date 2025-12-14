r1 = [0,1,2]
r2 = [3,4,5]
r3 = [6,7,8]
bord = [r1,r2,r3]



def welcom():
    print("welcom in tic-tac-too")
    
    
def choose_letter () :
    global p1 , p2
    p1 = input("Enter x or o letter :").lower()   
    while p1 not in "xo" :
        p1 = input("plz Enter x or o letter Only :").lower()   
    
    if p1 == "x" :
        p2 = "o"
    else :
        p2 = "x"

def show_bord () :
    for row in bord :
       for seq in row :
            print(f"| {seq} |",end="")
       print("\n----------------")

    
def horizantal():
    for row in bord :
        if row.count(p1) == 3 :
            print(f"{p1} is winner")
            return True
        elif row.count(p2) == 3 :
            print(f"{p2} is winner")
            return True

def vertical() :
    for i in range(0,3) :
        if r1[i]==r2[i]==r3[i]==p1 :
            print(f"{p1} is winner")
            return True
        elif r1[i]==r2[i]==r3[i]==p2 :
            print(f"{p2} is winner")
            return True
        
def diagonal() :
    if r1[0]==r2[1]==r3[2]==p1:
        print(f"{p1} is winner")
        return True
    elif r1[2]==r2[1]==r3[0]==p1:
        print(f"{p1} is winner")
        return True
    elif r1[0]==r2[1]==r3[2]==p2:
        print(f"{p2} is winner")
        return True
    elif r1[2]==r2[1]==r3[0]==p2:
        print(f"{p2} is winner")
        return True
    
def check_winner():
    if horizantal() or vertical() or diagonal() :
        return True
 
choosen_num = []    
def input_seq (try_num):    
    num = input("enter number btween 0-8 : ")
    while num not in list('012345678'):
        num = input("PLZ enter number btween 0-8 only : ")
    
    while num in choosen_num :
        num = input("this num already choosen , enter number btween 0-8 : ")
    
    choosen_num.append(num)
    select_seq(int(num) , try_num)


    
def select_seq (num , try_num):    
        for r in bord :
            if num in r :
                idx = r.index(num)
                if try_num %2 == 1 :
                    r[idx] = p1
                else :
                    r[idx] = p2

welcom()
choose_letter()
show_bord()
for i in range(1,10): 
    if not check_winner() :
        input_seq(i)
        show_bord() 
    else :
        break


